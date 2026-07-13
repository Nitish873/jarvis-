from __future__ import annotations

from jarvis_core.skills import Skill, exact, starts_with


def memory_skills() -> list[Skill]:
    return [
        Skill(
            name="remember",
            description="Store a fact in local memory.",
            matches=starts_with("remember "),
            handle=_remember,
        ),
        Skill(
            name="recall",
            description="List saved facts.",
            matches=exact("what do you remember", "memory", "recall"),
            handle=_recall,
        ),
        Skill(
            name="remind",
            description="Save a basic reminder.",
            matches=starts_with("remind me to ", "reminder "),
            handle=_remind,
        ),
        Skill(
            name="reminders",
            description="List reminders.",
            matches=exact("reminders", "list reminders"),
            handle=_list_reminders,
        ),
    ]


def _remember(message: str, assistant: object) -> str:
    fact = message.removeprefix("remember ").strip()
    if not fact:
        return "Tell me what to remember after `remember`."
    assistant.memory.remember(fact)
    return f"Remembered: {fact}"


def _recall(_message: str, assistant: object) -> str:
    facts = assistant.memory.facts
    if not facts:
        return "I do not have any saved facts yet."
    return "Here is what I remember:\n" + "\n".join(f"- {item['text']}" for item in facts)


def _remind(message: str, assistant: object) -> str:
    reminder = message.removeprefix("remind me to ").removeprefix("reminder ").strip()
    if not reminder:
        return "Tell me what to remind you about."
    assistant.memory.add_reminder(reminder)
    return f"Reminder saved: {reminder}"


def _list_reminders(_message: str, assistant: object) -> str:
    reminders = assistant.memory.reminders
    if not reminders:
        return "You have no reminders saved."
    return "Reminders:\n" + "\n".join(f"- {item['text']}" for item in reminders)

