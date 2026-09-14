## Automated integration check for the one-time cafe entrance mix.

testcase mc03_gentle_intro_starts_aligned_stems:
    description "The gentle cafe intro starts every MC03 stem and resolves toward welcome."

    run Function(mc03_music_start, "welcome", True)
    pause 0.25

    assert eval mc03_music_started
    assert eval mc03_music_state == "welcome"
    assert eval mc03_music_pending is None
    assert eval all(renpy.music.get_playing(channel=channel) is not None for channel, _filename in _mc03_channels)

    run Function(mc03_music_stop, 0.0)
    assert eval not mc03_music_started
