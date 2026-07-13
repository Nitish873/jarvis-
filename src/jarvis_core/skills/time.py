from __future__ import annotations

from datetime import datetime

from jarvis_core.skills import Skill, exact


def time_skill() -> Skill:
    return Skill(
        name="time",
        description="Tell the local date and time.",
        matches=exact("time", "date", "what time is it"),
        handle=lambda _message, _assistant: datetime.now().strftime(
            "It is %A, %B %d, %Y at %I:%M %p."
        ),
    )

