#!/usr/bin/env bash
# ==================================================
# AI Salon Agent Launcher Script (with Firebase)
# ==================================================

cd /c/Users/Himanshu/Desktop/ai-salon-agent || exit

# Activate venv
if [ -d "venv/Scripts" ]; then
  source venv/Scripts/activate
else
  echo "❌ Virtual environment not found. Please run: python -m venv venv"
  exit 1
fi

echo "✅ Virtual environment activated!"
echo "⚙️  Checking dependencies..."
pip install -q flask python-dotenv livekit livekit-api firebase-admin requests

echo "🚀 Starting Flask LiveKit Server with Firebase Integration..."
python livekit_token_server.py &

sleep 4
echo "🌐 Opening browser to http://localhost:7000 ..."
start "" "http://localhost:7000"

wait
