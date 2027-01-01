# Sonora

A brutalist desktop music companion built with Python and Flet.

## Current features

- Frameless, always-on-top desktop widget.
- Custom minimize and close controls.
- Draggable title strip.
- Brutalist player layout with artwork canvas.
- Spotify Authorization Code with PKCE.
- Current track, artist and album artwork from Spotify.
- Play/pause, previous, next and seek controls.

## Setup

Requirements: Python 3.12 or 3.13 and uv.

1. Create an application in the [Spotify Developer Dashboard](https://developer.spotify.com/dashboard).
2. Register this redirect URI: `http://127.0.0.1:8888/callback`.
3. Copy `.env.example` to `.env`.
4. Add your Spotify Client ID to `.env`. Do not add a Client Secret.
5. Install dependencies and run:

```powershell
uv sync
uv run flet run -r main.py
```

6. Click **CONNECT SPOTIFY** in Sonora and approve the requested permissions.

Spotify Premium and an active Spotify Connect playback device are required for playback-control endpoints. Sonora controls Spotify playback; it does not stream or decode Spotify audio itself.

Tokens are stored in the user's home directory under `~/.sonora/spotify_tokens.json`, not in the repository. The project `.env` and local token file must never be committed.

## Current limitations

- Spotify playback state is refreshed manually using the REFRESH button.
- Repeat, queue, favourite and volume icons are visual placeholders.
- The artwork canvas currently displays album artwork; ASCII mode is a later milestone.
- Spotify Web API availability and developer-mode eligibility are controlled by Spotify.

## Project layout

```text
sonora/
├── assets/
├── docs/
├── src/sonora/
│   ├── core/
│   │   └── spotify_auth.py
│   ├── services/
│   │   ├── player.py
│   │   └── spotify.py
│   ├── ui/
│   │   ├── app.py
│   │   ├── buddy.py
│   │   ├── player.py
│   │   └── theme.py
│   └── const.py
├── .env.example
├── main.py
└── pyproject.toml
```
