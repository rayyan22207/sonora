# Sonora — Desktop Buddy Blueprint

## Product direction

Sonora is a small desktop companion with an elegant, Apple-inspired mini music
player and a character that reacts to the user's listening state.

The first milestone is a polished desktop shell with local demo playback.
Spotify is intentionally out of scope until the UI and playback abstraction
are stable.

## Experience principles

- Compact, calm, tactile interface.
- Rounded surfaces, restrained color, strong typography and generous spacing.
- The buddy and player feel like one product, not two unrelated panels.
- Keep the window useful at compact sizes.
- Keep playback-provider logic separate from presentation.
- Do not add ASCII scenes, pixel-art tools or a scene studio to this milestone.

## Initial architecture

```text
src/sonora/
├── services/
│   ├── __init__.py
│   └── player.py          # local demo state and playback contract
└── ui/
    ├── __init__.py
    ├── app.py             # application composition and window setup
    ├── buddy.py           # companion presentation
    ├── player.py          # mini-player presentation
    └── theme.py           # shared design tokens

assets/
├── artwork/
├── icons/
└── fonts/

docs/
└── BLUEPRINT.md
```

## Milestones

### M0 — Foundation
- Establish package structure and design tokens.
- Build reusable buddy and mini-player components.
- Add a local demo queue and in-memory playback state.
- No network calls and no Spotify credentials.

### M1 — Desktop experience
- Compact window sizing and draggable behaviour.
- Always-on-top preference.
- Optional system-tray behaviour.
- Keyboard shortcuts and polished hover/focus states.

### M2 — Playback provider
- Define a provider interface independently of the UI.
- Add Spotify authentication and playback only after reviewing its current
  API requirements and account limitations.
- Keep provider credentials out of source control.

### M3 — Companion personality
- Buddy expressions and playback-aware moods.
- Optional animations with reduced-motion behaviour.
- Later: ASCII and pixel-art scenes as optional companion skins.

## Current demo limitations

- Track metadata is sample data.
- Play/pause changes local UI state only; it does not play audio.
- Seeking and volume update local state only.
- Progress does not advance automatically yet.
- Spotify integration is not present.
