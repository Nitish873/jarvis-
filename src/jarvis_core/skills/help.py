from __future__ import annotations

from jarvis_core.skills import Skill, exact


def help_skill() -> Skill:
    return Skill(
        name="help",
        description="Show available commands.",
        matches=exact("help", "commands"),
        handle=lambda _message, _assistant: (
            "I can help with: time, remember ..., what do you remember, "
            "remind me to ..., reminders, calculate ..., and system."
        ),
    )

