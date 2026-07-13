from __future__ import annotations

from jarvis_core.assistant import Assistant
from jarvis_core.config import Settings


def make_assistant(tmp_path):
    settings = Settings(name="Jarvis", data_dir=tmp_path, enable_voice=False)
    return Assistant.create(settings)


def test_help_response(tmp_path):
    assistant = make_assistant(tmp_path)

    assert "time" in assistant.respond("help")


def test_remember_and_recall(tmp_path):
    assistant = make_assistant(tmp_path)

    assert assistant.respond("remember test fact") == "Remembered: test fact"
    assert "test fact" in assistant.respond("what do you remember")


def test_calculate(tmp_path):
    assistant = make_assistant(tmp_path)

    assert assistant.respond("calculate 12 * (5 + 3)") == "12 * (5 + 3) = 96"

