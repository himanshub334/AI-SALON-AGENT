# AI Salon Agent (Local JSON version)

This package contains a ready-to-run simulated AI receptionist for a fake salon.
It uses local JSON files for requests and a simple Flask supervisor UI, so you can
run it immediately without Firebase or other external services.

## Quick start (local, no Docker)
1. Create a Python venv, install requirements:
   python -m venv venv
   source venv/bin/activate   # or venv\Scripts\activate on Windows
   pip install -r requirements.txt

2. Start backend (supervisor UI):
   python backend/app.py

3. Start AI agent (in another terminal):
   python agent/ai_agent.py

4. Open http://localhost:5000 to view pending requests and teach the AI.

## With Docker (optional)
docker-compose up --build

## Notes
- The AI agent simulates incoming calls via console input.
- When the AI doesn't know an answer, it creates a pending request (saved to ./data/help_requests.json)
- When supervisor answers via the UI, the AI is simulated to "text" the caller (server console logs) and the answer is saved into ./data/knowledge.json
# AI-SALON-AGENT
