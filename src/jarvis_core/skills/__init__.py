from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Protocol


class AssistantContext(Protocol):
    memory: object


Handler = Callable[[str, AssistantContext], str]
Matcher = Callable[[str], bool]


@dataclass(frozen=True)
class Skill:
    name: str
    description: str
    matches: Matcher
    handle: Handler


class SkillRegistry:
    def __init__(self, skills: list[Skill]) -> None:
        self._skills = skills

    @property
    def skills(self) -> list[Skill]:
        return list(self._skills)

    def match(self, message: str) -> Skill | None:
        lowered = message.lower()
        for skill in self._skills:
            if skill.matches(lowered):
                return skill
        return None


def starts_with(*prefixes: str) -> Matcher:
    return lambda message: message.startswith(prefixes)


def exact(*commands: str) -> Matcher:
    return lambda message: message in commands


def build_default_registry() -> SkillRegistry:
    from jarvis_core.skills.calculate import calculate_skill
    from jarvis_core.skills.help import help_skill
    from jarvis_core.skills.memory import memory_skills
    from jarvis_core.skills.system import system_skill
    from jarvis_core.skills.time import time_skill

    return SkillRegistry(
        [
            help_skill(),
            time_skill(),
            *memory_skills(),
            calculate_skill(),
            system_skill(),
        ]
    )

