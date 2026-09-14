## Quantized adaptive music for MC08 — One More Cup.

define MC08_BPM = 75.0
define MC08_BEATS_PER_BAR = 4
define MC08_BAR_SECONDS = 3.2
define MC08_LOOP_SECONDS = 64.0

default mc08_music_started = False
default mc08_music_state = "present"
default mc08_music_pending = None
default mc08_music_request_pos = 0.0
default mc08_music_wait_seconds = 0.0

init -20 python:
    _mc08_channels = (
        ("mc08_base", "audio/music/mc08/mc08_base.ogg"),
        ("mc08_rosemary", "audio/music/mc08/mc08_rosemary.ogg"),
        ("mc08_ground", "audio/music/mc08/mc08_ground.ogg"),
        ("mc08_brush", "audio/music/mc08/mc08_brush.ogg"),
    )

    _mc08_states = {
        "present": {
            "mc08_base": 0.78,
            "mc08_rosemary": 0.45,
            "mc08_ground": 0.12,
            "mc08_brush": 0.02,
        },
        "confession": {
            "mc08_base": 0.72,
            "mc08_rosemary": 0.36,
            "mc08_ground": 0.16,
            "mc08_brush": 0.00,
        },
        "companionship": {
            "mc08_base": 0.78,
            "mc08_rosemary": 0.62,
            "mc08_ground": 0.14,
            "mc08_brush": 0.08,
        },
    }

    for _mc08_channel, _mc08_filename in _mc08_channels:
        renpy.music.register_channel(
            _mc08_channel,
            mixer="music",
            loop=True,
            tight=True,
            buffer_queue=True,
            synchro_start=True,
        )

    def _mc08_apply_state(state, fade=1.5):
        if state not in _mc08_states:
            raise ValueError("Unknown MC08 music state: %r" % (state,))
        for channel, volume in _mc08_states[state].items():
            renpy.music.set_volume(volume, delay=fade, channel=channel)
        renpy.store.mc08_music_state = state
        renpy.store.mc08_music_pending = None
        renpy.store.mc08_music_request_pos = 0.0
        renpy.store.mc08_music_wait_seconds = 0.0

    def mc08_music_start(state="present", fadein=2.5):
        if state not in _mc08_states:
            raise ValueError("Unknown MC08 music state: %r" % (state,))
        _mc08_apply_state(state, fade=0.0)
        for channel, filename in _mc08_channels:
            renpy.music.play(
                filename,
                channel=channel,
                loop=True,
                synchro_start=True,
                fadein=fadein,
                tight=True,
            )
        renpy.store.mc08_music_started = True

    def mc08_music_request(state, quantize_bars=1):
        if state not in _mc08_states:
            raise ValueError("Unknown MC08 music state: %r" % (state,))
        if not renpy.store.mc08_music_started:
            mc08_music_start(state)
            return
        pos = renpy.music.get_pos(channel="mc08_base")
        if pos is None:
            _mc08_apply_state(state)
            return
        bars = max(1, int(quantize_bars))
        grid = MC08_BAR_SECONDS * bars
        phase = pos % grid
        wait = grid - phase
        if wait < 0.05:
            wait = grid
        renpy.store.mc08_music_pending = state
        renpy.store.mc08_music_request_pos = pos % MC08_LOOP_SECONDS
        renpy.store.mc08_music_wait_seconds = wait

    def _mc08_music_tick():
        if not renpy.store.mc08_music_pending:
            return
        pos = renpy.music.get_pos(channel="mc08_base")
        if pos is None:
            _mc08_apply_state(renpy.store.mc08_music_pending)
            return
        current = pos % MC08_LOOP_SECONDS
        elapsed = current - renpy.store.mc08_music_request_pos
        if elapsed < -0.05:
            elapsed += MC08_LOOP_SECONDS
        if elapsed + 0.035 >= renpy.store.mc08_music_wait_seconds:
            _mc08_apply_state(renpy.store.mc08_music_pending)

    def mc08_music_stop(fadeout=2.0):
        for channel, _filename in _mc08_channels:
            renpy.music.stop(channel=channel, fadeout=fadeout)
        renpy.store.mc08_music_started = False
        renpy.store.mc08_music_pending = None

    if "mc08_music_quantizer" not in config.overlay_screens:
        config.overlay_screens.append("mc08_music_quantizer")


screen mc08_music_quantizer():
    if mc08_music_pending is not None:
        timer 0.04 repeat True action Function(_mc08_music_tick)
