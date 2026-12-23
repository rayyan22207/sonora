"""Local demo playback state.

This is deliberately a UI-facing mock service. Spotify and other providers
will be implemented behind this interface in a later milestone.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Track:
    title: str
    artist: str
    duration_seconds: int
    artwork_path: str | None = None


DEMO_QUEUE = (
    Track("Midnight City", "M83", 243),
    Track("The Less I Know The Better", "Tame Impala", 216),
    Track("Sunset Lover", "Petit Biscuit", 215),
)


@dataclass
class PlayerState:
    queue_index: int = 0
    position_seconds: int = 0
    is_playing: bool = False
    volume: float = 0.7

    @property
    def current_track(self) -> Track:
        return DEMO_QUEUE[self.queue_index]


class DemoPlayer:
    """Small local controller used until a real playback provider is added."""

    def __init__(self) -> None:
        self.state = PlayerState()

    def toggle_playback(self) -> PlayerState:
        self.state.is_playing = not self.state.is_playing
        return self.state

    def next_track(self) -> PlayerState:
        self.state.queue_index = (self.state.queue_index + 1) % len(DEMO_QUEUE)
        self.state.position_seconds = 0
        return self.state

    def previous_track(self) -> PlayerState:
        self.state.queue_index = (self.state.queue_index - 1) % len(DEMO_QUEUE)
        self.state.position_seconds = 0
        return self.state

    def seek(self, position_seconds: float) -> PlayerState:
        duration = self.state.current_track.duration_seconds
        self.state.position_seconds = max(0, min(int(position_seconds), duration))
        return self.state

    def set_volume(self, volume: float) -> PlayerState:
        self.state.volume = max(0.0, min(float(volume), 1.0))
        return self.state
