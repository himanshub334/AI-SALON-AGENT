# agent/livekit_agent.py
import os, time, asyncio, requests
from dotenv import load_dotenv
from agent.knowledge import KnowledgeBase
from agent.help_request import HelpRequestHandler

load_dotenv()
TOKEN_SERVER = os.getenv('TOKEN_SERVER','http://localhost:7000/token')

KB = KnowledgeBase()        # Firestore-backed KB (from Phase 3)
HELP = HelpRequestHandler() # Firestore-backed requests

# --- Helper: get join token from token server
def get_token(identity='ai-agent-1', room='ai-salon-room'):
    r = requests.post(TOKEN_SERVER, json={"identity": identity, "room": room})
    r.raise_for_status()
    return r.json()['token'], r.json().get('url')

# ---- PSEUDOCODE for LiveKit client usage ----
# Replace the following with the actual LiveKit Python client join / data handler code.
# Many teams implement the agent using Node.js because the client SDK is richer and
# examples are more widely available. If you'd like, I can provide a Node agent version.

async def start_agent():
    token, url = get_token()
    print("Obtained token; now join the room (SDK-specific step)")

    # --- PSEUDOCODE: join room with your LiveKit client SDK:
    # client = LiveKitClient(url, token)
    # await client.connect()
    # client.on_data_message(handle_data_message)
    # ... and set up Firestore snapshot listener

    # we will instead simulate: poll help_requests every 2s (simple fallback)
    while True:
        # In a real agent you'd block on events from LiveKit and Firestore snapshots.
        # For demo, keep process alive.
        await asyncio.sleep(2)

def handle_data_message(sender_identity, text):
    print(f"Received question from {sender_identity}: {text}")
    answer = KB.get_answer(text)
    if answer:
        # send via LiveKit data channel back to room/caller
        print(f"Responding: {answer}")
        # client.send_data(answer)
    else:
        print("Creating help request & replying to caller that we'll check")
        req_id = HELP.create_request(text)
        # client.send_data("Let me check with my supervisor and get back to you.")

if __name__ == "__main__":
    asyncio.run(start_agent())
