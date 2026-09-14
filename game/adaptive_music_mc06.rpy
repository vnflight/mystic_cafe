## Quantized adaptive music for MC06 — What You Carried.

define MC06_BPM = 75.0
define MC06_BEATS_PER_BAR = 4
define MC06_BAR_SECONDS = 3.2
define MC06_LOOP_SECONDS = 64.0

define audio.garden_night_air = "audio/ambience/garden_night_air.ogg"

default mc06_music_started = False
default mc06_music_state = "memory"
default mc06_music_pending = None
default mc06_music_request_pos = 0.0
default mc06_music_wait_seconds = 0.0

init -20 python:
    _mc06_channels = (
        ("mc06_base", "audio/music/mc06/mc06_base.ogg"),
        ("mc06_memory", "audio/music/mc06/mc06_memory.ogg"),
        ("mc06_low", "audio/music/mc06/mc06_low.ogg"),
        ("mc06_light", "audio/music/mc06/mc06_light.ogg"),
    )

    _mc06_states = {
        "memory": {
            "mc06_base": 0.80,
            "mc06_memory": 0.42,
            "mc06_low": 0.22,
            "mc06_light": 0.10,
        },
        "compassion": {
            "mc06_base": 0.80,
            "mc06_memory": 0.52,
            "mc06_low": 0.14,
            "mc06_light": 0.32,
        },
        "witness": {
            "mc06_base": 0.77,
            "mc06_memory": 0.36,
            "mc06_low": 0.10,
            "mc06_light": 0.40,
        },
        "release": {
            "mc06_base": 0.80,
            "mc06_memory": 0.46,
            "mc06_low": 0.08,
            "mc06_light": 0.56,
        },
    }

    for _mc06_channel, _mc06_filename in _mc06_channels:
        renpy.music.register_channel(
            _mc06_channel,
            mixer="music",
            loop=True,
            tight=True,
            buffer_queue=True,
            synchro_start=True,
        )

    renpy.music.register_channel(
        "garden_ambience",
        mixer="sfx",
        loop=True,
        tight=True,
        buffer_queue=True,
    )

    def _mc06_apply_state(state, fade=1.5):
        if state not in _mc06_states:
            raise ValueError("Unknown MC06 music state: %r" % (state,))
        for channel, volume in _mc06_states[state].items():
            renpy.music.set_volume(volume, delay=fade, channel=channel)
        renpy.store.mc06_music_state = state
        renpy.store.mc06_music_pending = None
        renpy.store.mc06_music_request_pos = 0.0
        renpy.store.mc06_music_wait_seconds = 0.0

    def mc06_music_start(state="memory", fadein=2.5):
        if state not in _mc06_states:
            raise ValueError("Unknown MC06 music state: %r" % (state,))
        _mc06_apply_state(state, fade=0.0)
        for channel, filename in _mc06_channels:
            renpy.music.play(
                filename,
                channel=channel,
                loop=True,
                synchro_start=True,
                fadein=fadein,
                tight=True,
            )
        renpy.store.mc06_music_started = True

    def mc06_music_request(state, quantize_bars=1):
        if state not in _mc06_states:
            raise ValueError("Unknown MC06 music state: %r" % (state,))
        if not renpy.store.mc06_music_started:
            mc06_music_start(state)
            return
        pos = renpy.music.get_pos(channel="mc06_base")
        if pos is None:
            _mc06_apply_state(state)
            return
        bars = max(1, int(quantize_bars))
        grid = MC06_BAR_SECONDS * bars
        phase = pos % grid
        wait = grid - phase
        if wait < 0.05:
            wait = grid
        renpy.store.mc06_music_pending = state
        renpy.store.mc06_music_request_pos = pos % MC06_LOOP_SECONDS
        renpy.store.mc06_music_wait_seconds = wait

    def _mc06_music_tick():
        if not renpy.store.mc06_music_pending:
            return
        pos = renpy.music.get_pos(channel="mc06_base")
        if pos is None:
            _mc06_apply_state(renpy.store.mc06_music_pending)
            return
        current = pos % MC06_LOOP_SECONDS
        elapsed = current - renpy.store.mc06_music_request_pos
        if elapsed < -0.05:
            elapsed += MC06_LOOP_SECONDS
        if elapsed + 0.035 >= renpy.store.mc06_music_wait_seconds:
            _mc06_apply_state(renpy.store.mc06_music_pending)

    def mc06_music_stop(fadeout=2.0):
        for channel, _filename in _mc06_channels:
            renpy.music.stop(channel=channel, fadeout=fadeout)
        renpy.store.mc06_music_started = False
        renpy.store.mc06_music_pending = None

    def garden_ambience_start(fadein=2.5):
        renpy.music.set_volume(0.50, delay=0.0, channel="garden_ambience")
        renpy.music.play(
            renpy.store.audio.garden_night_air,
            channel="garden_ambience",
            loop=True,
            fadein=fadein,
            tight=True,
        )

    def garden_ambience_stop(fadeout=2.0):
        renpy.music.stop(channel="garden_ambience", fadeout=fadeout)

    if "mc06_music_quantizer" not in config.overlay_screens:
        config.overlay_screens.append("mc06_music_quantizer")


screen mc06_music_quantizer():
    if mc06_music_pending is not None:
        timer 0.04 repeat True action Function(_mc06_music_tick)
