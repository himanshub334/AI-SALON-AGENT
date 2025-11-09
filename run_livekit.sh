#!/usr/bin/env bash
# Script to activate venv, start Flask token server, and open browser

cd /c/Users/Himanshu/Desktop/ai-salon-agent || exit
source venv/Scripts/activate

echo "‚úÖ Virtual environment activated!"
echo "Ì∫Ä Starting LiveKit token server..."
python livekit_token_server.py &

# wait a few seconds for Flask to start
sleep 3

echo "Ìºê Opening browser at http://localhost:7000 ..."
start "" "http://localhost:7000"

wait
chmod +x run_livekit.sh

bash run_livekit.sh

