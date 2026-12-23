# Sonora v0.1

A Flet desktop companion prototype with a hybrid ASCII / image-scene direction.

## Included in v0.1
- Dark desktop UI with a scene preview and companion/player panel.
- Built-in ASCII scenes (romantic night, raccoon vs duck, terminal rain).
- Local image loading and image-to-ASCII conversion.
- Adjustable output width and character ramp.
- Simple animated built-in ASCII scene preview.
- Renderer separated from the Flet UI.

## Requirements
- Windows 10/11 (64-bit recommended)
- Python 3.12 or 3.13
- `uv`

## Run

```powershell
cd sonora
uv sync
uv run flet run main.py
```

If you prefer pip:

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -e .
flet run main.py
```

## Notes
- v0.1 does not connect to Spotify yet.
- The image converter processes images locally.
- The scene preview is currently rendered as monospace text. The later sprite renderer will support pixel-art characters and richer animation.
- The floating always-on-top companion is planned for the next milestone. This first build keeps the scene embedded in the main window so the renderer can be tested reliably.

## Project structure

```text
sonora/
├── main.py
├── pyproject.toml
├── README.md
├── src/
│   └── sonora/
│       ├── __init__.py
│       ├── renderer/
│       │   ├── __init__.py
│       │   ├── ascii_renderer.py
│       │   └── scenes.py
│       └── ui/
│           ├── __init__.py
│           └── app.py
└── tests/
    └── test_ascii_renderer.py
```
