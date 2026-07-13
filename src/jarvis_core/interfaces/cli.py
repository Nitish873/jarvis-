from __future__ import annotations

from jarvis_core.assistant import Assistant
from jarvis_core.config import load_settings


def main() -> None:
    settings = load_settings()
    assistant = Assistant.create(settings)

    print(f"{settings.name} online. Type `help` for commands or `exit` to quit.")
    while True:
        try:
            message = input("> ")
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye.")
            return

        if message.strip().lower() in {"exit", "quit", "bye"}:
            print("Goodbye.")
            return

        print(assistant.respond(message))

