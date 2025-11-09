import firebase_admin
from firebase_admin import credentials, firestore
import os
from dotenv import load_dotenv

load_dotenv()

def init_firebase():
    cred_path = os.getenv("FIREBASE_CREDENTIALS_PATH")
    if not cred_path or not os.path.exists(cred_path):
        raise FileNotFoundError(f"Firebase credentials not found at {cred_path}")

    cred = credentials.Certificate(cred_path)
    firebase_admin.initialize_app(cred)
    print("✅ Firebase initialized")
    return firestore.client()

db = init_firebase()

# 🟢 1️⃣ Create pending help request
def create_help_request(question, caller):
    doc_ref = db.collection("help_requests").document()
    doc_ref.set({
        "question": question,
        "caller": caller,
        "status": "pending",
        "answer": None
    })
    print(f"📩 [AI] Let me check with my supervisor and get back to you.")
    print(f"📱 [Simulated Text] Hey, I need help answering: '{question}' from {caller}")
    return doc_ref.id

# 🟢 2️⃣ Supervisor resolves help request
def resolve_help_request(request_id, answer):
    doc_ref = db.collection("help_requests").document(request_id)
    request_data = doc_ref.get().to_dict()

    if not request_data:
        print(f"❌ No request found with ID: {request_id}")
        return

    # Update request
    doc_ref.update({
        "status": "resolved",
        "answer": answer
    })
    print(f"✅ Request {request_id} resolved by supervisor.")
    print(f"📞 [AI] Texting caller '{request_data['caller']}': '{answer}'")

    # Store in knowledge base
    db.collection("knowledge_base").add({
        "question": request_data["question"],
        "answer": answer
    })
    print(f"🧠 Learned new info: {request_data['question']} → {answer}")

# 🟢 3️⃣ List all requests
def list_help_requests():
    docs = db.collection("help_requests").stream()
    return [{"id": doc.id, **doc.to_dict()} for doc in docs]

# 🟢 4️⃣ Fetch learned answers
def list_knowledge():
    docs = db.collection("knowledge_base").stream()
    return [{"id": doc.id, **doc.to_dict()} for doc in docs]

import time
time.sleep(1)
print(f"💬 [Simulated Callback] Caller '{request_data['caller']}' notified: '{answer}'")
