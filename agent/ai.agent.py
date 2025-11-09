import requests
import json
import time
from backend.firebase_service import create_help_request, list_knowledge

# ✅ Simulate AI Agent that handles caller questions

def get_known_answer(question):
    """Search in knowledge base for known answers."""
    for entry in list_knowledge():
        if entry["question"].strip().lower() == question.strip().lower():
            return entry["answer"]
    return None


def ai_agent_listen(question, caller="guest"):
    """Main logic for the AI agent."""
    print(f"\n👂 Caller ({caller}) asked: '{question}'")

    # Check knowledge base
    known = get_known_answer(question)
    if known:
        print(f"🤖 [AI]: {known}")
        return known
    else:
        # Unknown → create help request
        print("🤖 [AI]: Let me check with my supervisor and get back to you.")
        req_id = create_help_request(question, caller)
        print(f"📩 Help request created (ID: {req_id}) for '{question}'")
        return None


# ✅ Example usage (simulate calls)
if __name__ == "__main__":
    print("🎧 AI Salon Agent Active. Type questions below (Ctrl+C to exit).")
    while True:
        q = input("\n💬 Caller: ")
        ai_agent_listen(q, caller="test-user")
        time.sleep(1)
