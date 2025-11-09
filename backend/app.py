# backend/app.py
from flask import Flask, render_template, request, redirect, url_for, session, flash
import os
from dotenv import load_dotenv
import firebase_admin
from firebase_admin import credentials, firestore

load_dotenv()
cred_path = os.getenv("FIREBASE_CREDENTIALS_PATH")
if not firebase_admin._apps:
    cred = credentials.Certificate(cred_path)
    firebase_admin.initialize_app(cred)
db = firestore.client()

app = Flask(__name__, template_folder='templates', static_folder='static')
app.secret_key = os.getenv("SECRET_KEY", "dev-key")

def get_pending():
    docs = db.collection("help_requests").where("status","==","pending").stream()
    return [d.to_dict() for d in docs]

def get_resolved():
    docs = db.collection("help_requests").where("status","==","resolved").stream()
    out = []
    for d in docs:
        dct = d.to_dict()
        out.append(dct)
    return out

def get_kb():
    docs = db.collection("knowledge").stream()
    return {d.id: d.to_dict().get("answer") for d in docs}

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        # simple password check (change to production auth later)
        if request.form.get('password') == os.getenv("ADMIN_PASSWORD", "admin123"):
            session['logged_in'] = True
            return redirect(url_for('index'))
        flash("Invalid password")
    return render_template('login.html')

@app.before_request
def require_login():
    # allow static and login endpoints
    allowed = ['login', 'static']
    if request.endpoint in allowed:
        return
    if not session.get('logged_in'):
        return redirect(url_for('login'))

@app.route('/')
def index():
    pending = get_pending()
    resolved = get_resolved()
    kb = get_kb()
    return render_template('supervisor.html', pending=pending, resolved=resolved, kb=kb)

@app.route('/answer', methods=['POST'])
def answer():
    req_id = request.form['req_id']
    answer = request.form['answer'].strip()
    doc_ref = db.collection("help_requests").document(req_id)
    doc = doc_ref.get()
    if doc.exists:
        doc_ref.update({
            "status": "resolved",
            "answer": answer,
            "resolved_at": firestore.SERVER_TIMESTAMP
        })
        # update knowledge base
        question = doc.to_dict().get("question")
        db.collection("knowledge").document(question.lower()).set({"answer": answer})
        # simulate texting caller
        print(f"[Simulated SMS to Caller] We got an answer to your question: {answer}")
    return redirect(url_for('index'))

@app.route('/learned')
def learned():
    kb = get_kb()
    return render_template('learned.html', kb=kb)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
