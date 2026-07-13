from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
import json


@dataclass
class MemoryStore:
    path: Path
    facts: list[dict[str, str]] = field(default_factory=list)
    reminders: list[dict[str, str]] = field(default_factory=list)

    @classmethod
    def load(cls, path: Path) -> "MemoryStore":
        path.parent.mkdir(parents=True, exist_ok=True)
        if not path.exists():
            return cls(path=path)

        data = json.loads(path.read_text(encoding="utf-8"))
        return cls(
            path=path,
            facts=list(data.get("facts", [])),
            reminders=list(data.get("reminders", [])),
        )

    def save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        payload = {"facts": self.facts, "reminders": self.reminders}
        self.path.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    def remember(self, text: str) -> None:
        self.facts.append({"text": text, "created_at": _now()})
        self.save()

    def add_reminder(self, text: str) -> None:
        self.reminders.append({"text": text, "created_at": _now()})
        self.save()


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()

