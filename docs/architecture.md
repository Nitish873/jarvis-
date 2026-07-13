# Architecture

Jarvis is split into four simple layers:

1. Interface: how the user talks to Jarvis.
2. Assistant core: routing, context, and orchestration.
3. Skills: independent capabilities with matchers and handlers.
4. Memory: persisted local state.

The current CLI is intentionally small. Future interfaces can reuse the same
assistant core, including a web UI, background worker, or voice interface.

## Adding a Skill

Create a file in `src/jarvis_core/skills/`, return a `Skill`, and register it
in `build_default_registry()`.

Each skill receives the raw message and the assistant context. Skills should
stay focused and avoid owning global state.

