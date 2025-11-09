from flask import Flask, jsonify, request, send_from_directory
import os
from dotenv import load_dotenv
from livekit import api as lkapi
from backend.firebase_service import list_knowledge


# Load environment variables
load_dotenv()

# ✅ Use correct environment variable names
API_KEY = os.getenv("LIVEKIT_API_KEY")
API_SECRET = os.getenv("LIVEKIT_API_SECRET")
LIVEKIT_URL = os.getenv("LIVEKIT_URL", "wss://ai-autodesk-salon-ego18jyi.livekit.cloud")

app = Flask(__name__, static_folder='.', static_url_path='')

@app.route("/token", methods=["POST"])
def token():
    body = request.json or {}
    identity = body.get("identity", f"client-{os.urandom(4).hex()}")
    room = body.get("room", "ai-salon-room")

    try:
        print("📡 Generating token for:", identity, "Room:", room)

        # Create access token
        at = lkapi.AccessToken(API_KEY, API_SECRET)
        at.identity = identity

        # ✅ Use correct grant for your LiveKit SDK version
        grant = lkapi.VideoGrant(room=room, can_publish=True, can_subscribe=True)
        at.add_grant(grant)

        jwt = at.to_jwt()
        print("✅ Token generated successfully")
        return jsonify({
            "token": jwt,
            "url": LIVEKIT_URL,
            "identity": identity,
            "room": room
        }), 200

    except Exception as e:
        # Log full error to console
        print("❌ LiveKit Token Error:", str(e))
        import traceback
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

from backend.firebase_service import create_help_request, list_help_requests, resolve_help_request

@app.route("/help", methods=["POST"])
def help_request():
    data = request.json or {}
    question = data.get("question")
    caller = data.get("caller", "unknown")
    if not question:
        return jsonify({"error": "Missing 'question'"}), 400

    req_id = create_help_request(question, caller)
    return jsonify({"message": "Help request created", "id": req_id}), 201

@app.route("/help/list", methods=["GET"])
def get_help_requests():
    return jsonify(list_help_requests())

@app.route("/help/resolve", methods=["POST"])
def resolve_request():
    data = request.json or {}
    req_id = data.get("id")
    answer = data.get("answer")
    if not req_id or not answer:
        return jsonify({"error": "Missing request id or answer"}), 400

    resolve_help_request(req_id, answer)
    return jsonify({"message": f"Request {req_id} resolved."})


@app.route("/learned/view")
def learned_view():
    return send_from_directory('templates', 'learned.html')



@app.route("/supervisor")
def supervisor_dashboard():
    return send_from_directory('templates', 'supervisor.html')
