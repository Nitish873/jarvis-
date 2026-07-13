from __future__ import annotations

import platform

from jarvis_core.skills import Skill, exact


def system_skill() -> Skill:
    return Skill(
        name="system",
        description="Show basic machine information.",
        matches=exact("system", "system info"),
        handle=lambda _message, _assistant: (
            f"System: {platform.system()} {platform.release()} | "
            f"Python: {platform.python_version()} | Machine: {platform.machine()}"
        ),
    )

