import os
import asyncio
from livekit.agents import AutoSubscribe, JobContext, WorkerOptions, cli, llm
from livekit.agents.voice_assistant import VoiceAssistant
from livekit import api as lkapi
from backend.firebase_service import create_help_request, list_knowledge

# Load env variables
from dotenv import load_dotenv
load_dotenv()

API_KEY = os.getenv("LIVEKIT_API_KEY")
API_SECRET = os.getenv("LIVEKIT_API_SECRET")
LIVEKIT_URL = os.getenv("LIVEKIT_URL")

# 🔹 Check if we already know the answer
def get_known_answer(question):
    for entry in list_knowledge():
        if entry["question"].strip().lower() == question.strip().lower():
            return entry["answer"]
    return None


async def main(context: JobContext):
    """Main AI Voice agent logic"""
    print("🎧 Voice AI Agent connected to LiveKit room!")

    # Create a voice assistant instance
    va = VoiceAssistant(
        context,
        # We’ll just use OpenAI GPT-based reasoning text for now
        llm=llm.OpenAI(model="gpt-4o-mini"),
        tts="gpt-4o-mini-tts"
    )

    @va.on_message
    async def on_user_message(msg: str):
        print(f"🗣 Caller said: {msg}")

        # 1️⃣ Try to find known answer
        known = get_known_answer(msg)
        if known:
            response = f"Our salon says: {known}"
        else:
            response = "Let me check with my supervisor and get back to you."
            create_help_request(msg, caller="livekit-caller")

        print(f"🤖 Responding: {response}")
        await va.say(response)

    # Start listening for messages
    await va.start()

    # Keep agent running
    await context.wait_until_disconnected()


# 🔹 Entry point for LiveKit Worker
if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint=main))
