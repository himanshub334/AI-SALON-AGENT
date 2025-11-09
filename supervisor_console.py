# -*- coding: utf-8 -*-

import time
import os
from rich.console import Console
from rich.table import Table
from backend.firebase_service import list_help_requests, list_knowledge, db
from google.cloud.firestore_v1 import DocumentSnapshot
from dotenv import load_dotenv

load_dotenv()
console = Console()

def render_dashboard(help_requests, learned):
    """Render the dashboard layout"""
    help_table = Table(title=" Pending / Resolved Help Requests")
    help_table.add_column("ID", style="cyan", no_wrap=True)
    help_table.add_column("Caller", style="magenta")
    help_table.add_column("Question", style="white")
    help_table.add_column("Status", style="yellow")
    help_table.add_column("Answer", style="green")

    for item in help_requests:
        status_color = "[green]resolved[/green]" if item.get("status") == "resolved" else "[yellow]pending[/yellow]"
        help_table.add_row(
            item.get("id", ""),
            item.get("caller", ""),
            item.get("question", ""),
            status_color,
            item.get("answer", "") or ""
        )

    learn_table = Table(title=" Learned Knowledge Base")
    learn_table.add_column("Question", style="white")
    learn_table.add_column("Answer", style="green")

    for item in learned:
        learn_table.add_row(item.get("question", ""), item.get("answer", ""))

    return help_table, learn_table


def on_snapshot(col_snapshot, changes, read_time):
    """Callback when Firebase collection changes"""
    os.system("cls" if os.name == "nt" else "clear")
    console.rule("[bold cyan]Supervisor Console (Live Updates)")
    help_requests = list_help_requests()
    learned = list_knowledge()
    help_table, learn_table = render_dashboard(help_requests, learned)
    console.print(help_table)
    console.print(learn_table)
    console.rule("[dim]Listening for updates...")


def run_live_dashboard():
    """Attach listeners to Firebase collections"""
    console.print("[bold green]Starting Supervisor Console...")

    help_ref = db.collection("help_requests")
    learn_ref = db.collection("knowledge_base")

    # Attach live listeners
    help_ref.on_snapshot(on_snapshot)
    learn_ref.on_snapshot(on_snapshot)

    # Keep script running
    while True:
        time.sleep(5)


if __name__ == "__main__":
    try:
        run_live_dashboard()
    except KeyboardInterrupt:
        console.print("\n[red]Supervisor console stopped.")
