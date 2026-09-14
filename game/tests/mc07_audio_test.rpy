## Automated integration checks for the Room of Possibilities music controller.

testcase mc07_audio_state_matrix:
    description "Every MC07 state can be applied while all synchronized channels are active."

    run Function(mc07_music_start, "room", 0.0)
    pause 0.25

    assert eval mc07_music_started
    assert eval all(renpy.music.get_playing(channel=channel) is not None for channel, _filename in _mc07_channels)
    assert eval all(renpy.audio.audio.get_channel(channel).default_synchro_start for channel, _filename in _mc07_channels)
    assert eval all(isinstance(renpy.audio.audio.get_channel(channel).context, renpy.revertable.RevertableObject) for channel, _filename in _mc07_channels)

    run Function(_mc07_apply_state, "bright", 0.0)
    assert eval mc07_music_state == "bright"
    run Function(_mc07_apply_state, "flickering", 0.0)
    assert eval mc07_music_state == "flickering"
    run Function(_mc07_apply_state, "flicker_shifting", 0.0)
    assert eval mc07_music_state == "flicker_shifting"
    run Function(_mc07_apply_state, "flicker_extremes", 0.0)
    assert eval mc07_music_state == "flicker_extremes"
    run Function(_mc07_apply_state, "flicker_exhausted", 0.0)
    assert eval mc07_music_state == "flicker_exhausted"
    run Function(_mc07_apply_state, "flicker_afterimage", 0.0)
    assert eval mc07_music_state == "flicker_afterimage"
    run Function(_mc07_apply_state, "dim", 0.0)
    assert eval mc07_music_state == "dim"
    run Function(_mc07_apply_state, "dim_quiet", 0.0)
    assert eval mc07_music_state == "dim_quiet"
    run Function(_mc07_apply_state, "dim_acts", 0.0)
    assert eval mc07_music_state == "dim_acts"
    run Function(_mc07_apply_state, "dim_grateful", 0.0)
    assert eval mc07_music_state == "dim_grateful"
    run Function(_mc07_apply_state, "dim_beautiful", 0.0)
    assert eval mc07_music_state == "dim_beautiful"

    run Function(mc07_music_stop, 0.0)
    assert eval not mc07_music_started


testcase mc07_audio_latest_request_wins:
    description "Rapid requests supersede older pending states at the next bar boundary."

    run Function(mc07_music_start, "room", 0.0)
    pause 0.25

    run Function(mc07_music_request, "flicker_shifting", 1)
    run Function(mc07_music_request, "flicker_extremes", 1)
    assert eval mc07_music_pending == "flicker_extremes"

    pause 3.3
    # The testcase runner does not display normal config.overlay_screens,
    # so invoke the same tick function used by mc07_music_quantizer.
    run Function(_mc07_music_tick)
    assert eval mc07_music_state == "flicker_extremes" timeout 1.0
    assert eval mc07_music_pending is None

    run Function(mc07_music_stop, 0.0)
    assert eval not mc07_music_started
