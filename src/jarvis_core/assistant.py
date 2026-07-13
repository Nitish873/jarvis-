from __future__ import annotations

from dataclasses import dataclass

from jarvis_core.config import Settings
from jarvis_core.memory import MemoryStore
from jarvis_core.skills import SkillRegistry, build_default_registry


@dataclass
class Assistant:
    settings: Settings
    memory: MemoryStore
    skills: SkillRegistry

    @classmethod
    def create(cls, settings: Settings) -> "Assistant":
        memory = MemoryStore.load(settings.data_dir / "memory.json")
        return cls(settings=settings, memory=memory, skills=build_default_registry())

    def respond(self, message: str) -> str:
        cleaned = message.strip()
        if not cleaned:
            return "I am listening."

        skill = self.skills.match(cleaned)
        if skill is None:
            return (
                "I do not know that one yet. Try `help`, `time`, `remember ...`, "
                "`remind me to ...`, `calculate ...`, or `system`."
            )

        return skill.handle(cleaned, self)

