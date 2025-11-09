# agent/help_request.py
import os
import time
import uuid
import firebase_admin
from firebase_admin import credentials, firestore
from dotenv import load_dotenv

load_dotenv()

cred_path = os.getenv("FIREBASE_CREDENTIALS_PATH")
if not firebase_admin._apps:
    cred = credentials.Certificate(cred_path)
    firebase_admin.initialize_app(cred)
db = firestore.client()

class HelpRequestHandler:
    def create_request(self, question):
        req_id = str(uuid.uuid4())
        doc_ref = db.collection("help_requests").document(req_id)
        doc_ref.set({
            "id": req_id,
            "question": question,
            "status": "pending",
            "created_at": firestore.SERVER_TIMESTAMP,
            "answer": None
        })
        # Simulate texting supervisor (console)
        print(f"[Simulated SMS to Supervisor] Hey, I need help answering: \"{question}\" (request_id={req_id})")
        return req_id

    def update_request(self, req_id, answer):
        doc_ref = db.collection("help_requests").document(req_id)
        doc_ref.update({
            "status": "resolved",
            "answer": answer,
            "resolved_at": firestore.SERVER_TIMESTAMP
        })
        return True
