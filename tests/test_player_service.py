from sonora.services.player import DemoPlayer, DEMO_QUEUE


def test_demo_player_starts_paused():
    player = DemoPlayer()

    assert player.state.is_playing is False
    assert player.state.current_track == DEMO_QUEUE[0]


def test_toggle_playback_changes_state():
    player = DemoPlayer()

    player.toggle_playback()
    assert player.state.is_playing is True

    player.toggle_playback()
    assert player.state.is_playing is False


def test_track_navigation_wraps_around():
    player = DemoPlayer()

    player.previous_track()
    assert player.state.queue_index == len(DEMO_QUEUE) - 1

    player.next_track()
    assert player.state.queue_index == 0


def test_seek_and_volume_are_clamped():
    player = DemoPlayer()

    player.seek(9999)
    assert player.state.position_seconds == player.state.current_track.duration_seconds

    player.set_volume(2)
    assert player.state.volume == 1.0

    player.set_volume(-1)
    assert player.state.volume == 0.0
