from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import os

from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    name: str
    data_dir: Path
    enable_voice: bool


def load_settings() -> Settings:
    load_dotenv()

    data_dir = Path(os.getenv("JARVIS_DATA_DIR", "data")).resolve()
    return Settings(
        name=os.getenv("JARVIS_NAME", "Jarvis"),
        data_dir=data_dir,
        enable_voice=os.getenv("JARVIS_ENABLE_VOICE", "false").lower() == "true",
    )

