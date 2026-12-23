# Sonora

A little world on your desktop.

Sonora is a desktop buddy built around a compact, polished mini music player.
The first milestone focuses on the desktop experience and local demo playback.
Spotify integration is intentionally postponed.

## Current foundation

- Flet desktop application shell.
- Reusable mini-player and buddy UI components.
- Local demo queue and in-memory playback state.
- Shared design tokens.
- Product and technical roadmap in [docs/BLUEPRINT.md](docs/BLUEPRINT.md).

## Run locally

Requirements: Python 3.12 or 3.13 and uv.

```powershell
uv sync
uv run flet run main.py
```

## Current limitations

The player is a UI prototype. Play/pause, track navigation, seeking and volume
change local application state only. No audio is streamed and no Spotify
connection or credentials are used.

## Project layout

```text
sonora/
├── assets/
│   ├── artwork/
│   ├── fonts/
│   └── icons/
├── docs/
│   └── BLUEPRINT.md
├── src/
│   └── sonora/
│       ├── renderer/       # retained for a later visual-scene milestone
│       ├── services/
│       │   └── player.py
│       └── ui/
│           ├── app.py
│           ├── buddy.py
│           ├── player.py
│           └── theme.py
├── tests/
├── main.py
└── pyproject.toml
```

See the blueprint for the planned milestones and architecture boundaries.
