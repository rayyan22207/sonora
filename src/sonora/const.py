"""Central configuration for Sonora's desktop widget."""

# Window dimensions
WINDOW_WIDTH = 620
WINDOW_HEIGHT = 280
HEADER_HEIGHT = 30

# Main layout dimensions
PLAYER_HEIGHT = WINDOW_HEIGHT - HEADER_HEIGHT
SIDEBAR_WIDTH = 48
MAIN_PANEL_WIDTH = 372
ARTWORK_PANEL_WIDTH = WINDOW_WIDTH - SIDEBAR_WIDTH - MAIN_PANEL_WIDTH
ARTWORK_SIZE = 180

# Spacing and typography
PANEL_PADDING = 14
TITLE_SIZE = 25
ARTIST_SIZE = 12
LABEL_SIZE = 9

# Brutalist default palette
BACKGROUND = "#111111"
SURFACE = "#F2F0E8"
SURFACE_DARK = "#202020"
TEXT = "#111111"
TEXT_LIGHT = "#F2F0E8"
MUTED = "#77766F"
ACCENT = "#D9FF35"
DANGER = "#FF553D"
BORDER = "#111111"
BORDER_WIDTH = 2

# Window behaviour
ALWAYS_ON_TOP = True
RESIZABLE = False
FRAMELESS = True

# Spotify
SPOTIFY_REDIRECT_URI = "http://127.0.0.1:8888/callback"
SPOTIFY_SCOPES = (
    "user-read-currently-playing "
    "user-read-playback-state "
    "user-modify-playback-state"
)
