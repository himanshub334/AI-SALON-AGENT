# agent/knowledge.py
import os
import firebase_admin
from firebase_admin import credentials, firestore
from dotenv import load_dotenv

load_dotenv()
cred_path = os.getenv("FIREBASE_CREDENTIALS_PATH")
if not firebase_admin._apps:
    cred = credentials.Certificate(cred_path)
    firebase_admin.initialize_app(cred)
db = firestore.client()

class KnowledgeBase:
    def get_answer(self, question):
        # simple strategy: lookup doc with question as id
        qid = question.lower().strip()
        doc = db.collection("knowledge").document(qid).get()
        if doc.exists:
            return doc.to_dict().get("answer")
        # fallback: scan keys (small scale)
        docs = db.collection("knowledge").stream()
        for d in docs:
            if d.id.lower() in question.lower():
                return d.to_dict().get("answer")
        return None

    def learn_answer(self, question, answer):
        qid = question.lower().strip()
        db.collection("knowledge").document(qid).set({"answer": answer})
        return True
