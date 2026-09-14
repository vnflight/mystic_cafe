## Quantized adaptive music for MC07 — Crystalline Possibilities.

define MC07_BPM = 75.0
define MC07_BEATS_PER_BAR = 4
define MC07_BAR_SECONDS = 3.2
define MC07_LOOP_SECONDS = 64.0

define audio.orb_room_hum = "audio/ambience/orb_room_hum.ogg"

default mc07_music_started = False
default mc07_music_state = "room"
default mc07_music_pending = None
default mc07_music_request_pos = 0.0
default mc07_music_wait_seconds = 0.0

init -20 python:
    _mc07_channels = (
        ("mc07_slow_glass", "audio/music/mc07/mc07_slow_glass.ogg"),
        ("mc07_fast_glass", "audio/music/mc07/mc07_fast_glass.ogg"),
        ("mc07_bell_points", "audio/music/mc07/mc07_bell_points.ogg"),
        ("mc07_undertow", "audio/music/mc07/mc07_undertow.ogg"),
        ("mc07_bright_harp", "audio/music/mc07/mc07_bright_harp.ogg"),
        ("mc07_bright_air", "audio/music/mc07/mc07_bright_air.ogg"),
        ("mc07_flicker_drive", "audio/music/mc07/mc07_strings_drive.ogg"),
        ("mc07_flicker_pulse", "audio/music/mc07/mc07_strings_pulse.ogg"),
        ("mc07_flicker_swings", "audio/music/mc07/mc07_strings_swings.ogg"),
        ("mc07_dim_kalimba", "audio/music/mc07/mc07_dim_kalimba.ogg"),
        ("mc07_dim_breath", "audio/music/mc07/mc07_dim_breath.ogg"),
        ("mc07_dim_kalimba_answer", "audio/music/mc07/mc07_dim_kalimba_answer.ogg"),
        ("mc07_dim_breath_warm", "audio/music/mc07/mc07_dim_breath_warm.ogg"),
    )

    _mc07_states = {
        "room": {
            "mc07_slow_glass": 0.48,
            "mc07_fast_glass": 0.10,
            "mc07_bell_points": 0.08,
            "mc07_undertow": 0.18,
            "mc07_bright_harp": 0.0,
            "mc07_bright_air": 0.0,
            "mc07_flicker_drive": 0.0,
            "mc07_dim_kalimba": 0.0,
            "mc07_dim_breath": 0.0,
            "mc07_dim_kalimba_answer": 0.0,
            "mc07_dim_breath_warm": 0.0,
        },
        "bright": {
            "mc07_slow_glass": 0.14,
            "mc07_fast_glass": 0.02,
            "mc07_bell_points": 0.10,
            "mc07_undertow": 0.02,
            "mc07_bright_harp": 0.62,
            "mc07_bright_air": 0.42,
            "mc07_flicker_drive": 0.0,
            "mc07_dim_kalimba": 0.0,
            "mc07_dim_breath": 0.0,
            "mc07_dim_kalimba_answer": 0.0,
            "mc07_dim_breath_warm": 0.0,
        },
        "flickering": {
            "mc07_slow_glass": 0.10,
            "mc07_fast_glass": 0.38,
            "mc07_bell_points": 0.22,
            "mc07_undertow": 0.06,
            "mc07_bright_harp": 0.0,
            "mc07_bright_air": 0.0,
            "mc07_flicker_drive": 0.78,
            "mc07_dim_kalimba": 0.0,
            "mc07_dim_breath": 0.0,
            "mc07_dim_kalimba_answer": 0.0,
            "mc07_dim_breath_warm": 0.0,
        },
        "flicker_shifting": {
            "mc07_slow_glass": 0.08,
            "mc07_fast_glass": 0.34,
            "mc07_bell_points": 0.18,
            "mc07_undertow": 0.04,
            "mc07_flicker_drive": 0.76,
            "mc07_flicker_pulse": 0.32,
            "mc07_flicker_swings": 0.18,
        },
        "flicker_extremes": {
            "mc07_slow_glass": 0.05,
            "mc07_fast_glass": 0.44,
            "mc07_bell_points": 0.26,
            "mc07_undertow": 0.08,
            "mc07_flicker_drive": 0.86,
            "mc07_flicker_pulse": 0.62,
            "mc07_flicker_swings": 0.56,
        },
        "flicker_exhausted": {
            "mc07_slow_glass": 0.08,
            "mc07_fast_glass": 0.30,
            "mc07_bell_points": 0.14,
            "mc07_undertow": 0.12,
            "mc07_flicker_drive": 0.68,
            "mc07_flicker_pulse": 0.38,
            "mc07_flicker_swings": 0.32,
        },
        "flicker_afterimage": {
            "mc07_slow_glass": 0.08,
            "mc07_fast_glass": 0.10,
            "mc07_bell_points": 0.06,
            "mc07_undertow": 0.12,
            "mc07_flicker_drive": 0.30,
            "mc07_flicker_pulse": 0.10,
            "mc07_flicker_swings": 0.0,
        },
        "dim": {
            "mc07_slow_glass": 0.12,
            "mc07_fast_glass": 0.0,
            "mc07_bell_points": 0.0,
            "mc07_undertow": 0.14,
            "mc07_bright_harp": 0.0,
            "mc07_bright_air": 0.0,
            "mc07_flicker_drive": 0.0,
            "mc07_dim_kalimba": 0.22,
            "mc07_dim_breath": 0.52,
            "mc07_dim_kalimba_answer": 0.0,
            "mc07_dim_breath_warm": 0.0,
        },
        "dim_quiet": {
            "mc07_slow_glass": 0.10,
            "mc07_fast_glass": 0.0,
            "mc07_bell_points": 0.0,
            "mc07_undertow": 0.12,
            "mc07_bright_harp": 0.0,
            "mc07_bright_air": 0.0,
            "mc07_flicker_drive": 0.0,
            "mc07_dim_kalimba": 0.40,
            "mc07_dim_breath": 0.50,
            "mc07_dim_kalimba_answer": 0.0,
            "mc07_dim_breath_warm": 0.0,
        },
        "dim_acts": {
            "mc07_slow_glass": 0.07,
            "mc07_fast_glass": 0.0,
            "mc07_bell_points": 0.0,
            "mc07_undertow": 0.08,
            "mc07_bright_harp": 0.0,
            "mc07_bright_air": 0.0,
            "mc07_flicker_drive": 0.0,
            "mc07_dim_kalimba": 0.42,
            "mc07_dim_breath": 0.42,
            "mc07_dim_kalimba_answer": 0.34,
            "mc07_dim_breath_warm": 0.14,
        },
        "dim_grateful": {
            "mc07_slow_glass": 0.04,
            "mc07_fast_glass": 0.0,
            "mc07_bell_points": 0.0,
            "mc07_undertow": 0.05,
            "mc07_bright_harp": 0.0,
            "mc07_bright_air": 0.0,
            "mc07_flicker_drive": 0.0,
            "mc07_dim_kalimba": 0.38,
            "mc07_dim_breath": 0.34,
            "mc07_dim_kalimba_answer": 0.40,
            "mc07_dim_breath_warm": 0.38,
        },
        "dim_beautiful": {
            "mc07_slow_glass": 0.02,
            "mc07_fast_glass": 0.0,
            "mc07_bell_points": 0.0,
            "mc07_undertow": 0.04,
            "mc07_bright_harp": 0.0,
            "mc07_bright_air": 0.0,
            "mc07_flicker_drive": 0.0,
            "mc07_dim_kalimba": 0.34,
            "mc07_dim_breath": 0.28,
            "mc07_dim_kalimba_answer": 0.44,
            "mc07_dim_breath_warm": 0.52,
        },
    }

    for _mc07_channel, _mc07_filename in _mc07_channels:
        renpy.music.register_channel(
            _mc07_channel,
            mixer="music",
            loop=True,
            tight=True,
            buffer_queue=True,
            synchro_start=True,
        )

    renpy.music.register_channel(
        "orb_ambience",
        mixer="sfx",
        loop=True,
        tight=True,
        buffer_queue=True,
    )

    def _mc07_apply_state(state, fade=1.5):
        if state not in _mc07_states:
            raise ValueError("Unknown MC07 music state: %r" % (state,))
        for channel, _filename in _mc07_channels:
            volume = _mc07_states[state].get(channel, 0.0)
            renpy.music.set_volume(volume, delay=fade, channel=channel)
        renpy.store.mc07_music_state = state
        renpy.store.mc07_music_pending = None
        renpy.store.mc07_music_request_pos = 0.0
        renpy.store.mc07_music_wait_seconds = 0.0

    def mc07_music_start(state="room", fadein=2.5):
        if state not in _mc07_states:
            raise ValueError("Unknown MC07 music state: %r" % (state,))
        _mc07_apply_state(state, fade=0.0)
        for channel, filename in _mc07_channels:
            renpy.music.play(
                filename,
                channel=channel,
                loop=True,
                synchro_start=True,
                fadein=fadein,
                tight=True,
            )
        renpy.store.mc07_music_started = True

    def mc07_music_request(state, quantize_bars=1):
        if state not in _mc07_states:
            raise ValueError("Unknown MC07 music state: %r" % (state,))
        if not renpy.store.mc07_music_started:
            mc07_music_start(state)
            return
        pos = renpy.music.get_pos(channel="mc07_slow_glass")
        if pos is None:
            _mc07_apply_state(state)
            return
        bars = max(1, int(quantize_bars))
        grid = MC07_BAR_SECONDS * bars
        phase = pos % grid
        wait = grid - phase
        if wait < 0.05:
            wait = grid
        renpy.store.mc07_music_pending = state
        renpy.store.mc07_music_request_pos = pos % MC07_LOOP_SECONDS
        renpy.store.mc07_music_wait_seconds = wait

    def _mc07_music_tick():
        if not renpy.store.mc07_music_pending:
            return
        pos = renpy.music.get_pos(channel="mc07_slow_glass")
        if pos is None:
            _mc07_apply_state(renpy.store.mc07_music_pending)
            return
        current = pos % MC07_LOOP_SECONDS
        elapsed = current - renpy.store.mc07_music_request_pos
        if elapsed < -0.05:
            elapsed += MC07_LOOP_SECONDS
        if elapsed + 0.035 >= renpy.store.mc07_music_wait_seconds:
            _mc07_apply_state(renpy.store.mc07_music_pending)

    def mc07_music_stop(fadeout=2.0):
        for channel, _filename in _mc07_channels:
            renpy.music.stop(channel=channel, fadeout=fadeout)
        renpy.store.mc07_music_started = False
        renpy.store.mc07_music_pending = None

    def orb_ambience_start(fadein=2.5):
        renpy.music.set_volume(0.46, delay=0.0, channel="orb_ambience")
        renpy.music.play(
            renpy.store.audio.orb_room_hum,
            channel="orb_ambience",
            loop=True,
            fadein=fadein,
            tight=True,
        )

    def orb_ambience_stop(fadeout=2.0):
        renpy.music.stop(channel="orb_ambience", fadeout=fadeout)

    if "mc07_music_quantizer" not in config.overlay_screens:
        config.overlay_screens.append("mc07_music_quantizer")


screen mc07_music_quantizer():
    if mc07_music_pending is not None:
        timer 0.04 repeat True action Function(_mc07_music_tick)
