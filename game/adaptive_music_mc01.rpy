## Adaptive opening music for MC01 — Fogbound Streets.
## Four synchronized, sample-based tracker stems share an exact 64-second loop.

define MC01_LOOP_SECONDS = 64.0

default mc01_music_started = False
default mc01_music_state = "tired"

init -10 python:
    _mc01_stems = (
        ("mc01_fog", "audio/music/mc01/mc01_fog.ogg"),
        ("mc01_steps", "audio/music/mc01/mc01_steps.ogg"),
        ("mc01_weight", "audio/music/mc01/mc01_weight.ogg"),
        ("mc01_lamps", "audio/music/mc01/mc01_lamps.ogg"),
        ("mc01_invitation", "audio/music/mc01/mc01_invitation.ogg"),
        ("mc01_bloom", "audio/music/mc01/mc01_bloom.ogg"),
    )

    _mc01_states = {
        "tired": {"mc01_fog": 0.88, "mc01_steps": 0.78, "mc01_weight": 0.68, "mc01_lamps": 0.19, "mc01_invitation": 0.00, "mc01_bloom": 0.00},
        "threshold_hint": {"mc01_fog": 0.75, "mc01_steps": 0.90, "mc01_weight": 0.78, "mc01_lamps": 0.44, "mc01_invitation": 0.00, "mc01_bloom": 0.00},
        "threshold_bloom": {"mc01_fog": 0.60, "mc01_steps": 0.75, "mc01_weight": 0.75, "mc01_lamps": 0.60, "mc01_invitation": 0.00, "mc01_bloom": 0.00},
        "missed": {"mc01_fog": 0.95, "mc01_steps": 0.00, "mc01_weight": 0.88, "mc01_lamps": 0.35, "mc01_invitation": 0.00, "mc01_bloom": 0.00},
    }

    for _channel, _filename in _mc01_stems:
        renpy.music.register_channel(
            _channel,
            mixer="music",
            loop=True,
            tight=True,
            buffer_queue=True,
            synchro_start=True,
        )

    def _mc01_apply_state(state, fade=1.5):
        if state not in _mc01_states:
            raise ValueError("Unknown MC01 music state: %r" % (state,))
        for channel, volume in _mc01_states[state].items():
            renpy.music.set_volume(volume, delay=fade, channel=channel)
        renpy.store.mc01_music_state = state

    def mc01_music_start(state="tired", fadein=2.5):
        if state not in _mc01_states:
            raise ValueError("Unknown MC01 music state: %r" % (state,))
        _mc01_apply_state(state, 0.0)
        for channel, filename in _mc01_stems:
            renpy.music.play(filename, channel=channel, loop=True, synchro_start=True, fadein=fadein, tight=True)
        renpy.store.mc01_music_started = True

    def mc01_music_request(state, fade=1.5):
        if not renpy.store.mc01_music_started:
            mc01_music_start(state)
            return
        _mc01_apply_state(state, fade)

    def mc01_music_stop(fadeout=2.0):
        for channel, _filename in _mc01_stems:
            renpy.music.stop(channel=channel, fadeout=fadeout)
        renpy.store.mc01_music_started = False
