## Quantized adaptive music for MC05 — Between One Chime and the Next.

define MC05_BPM = 75.0
define MC05_BEATS_PER_BAR = 4
define MC05_BAR_SECONDS = 3.2
define MC05_LOOP_SECONDS = 51.2

default mc05_music_started = False
default mc05_music_state = "reveal"
default mc05_music_pending = None
default mc05_music_request_pos = 0.0
default mc05_music_wait_seconds = 0.0

init -20 python:
    _mc05_channels = (
        ("mc05_base", "audio/music/mc05/mc05_base.ogg"),
        ("mc05_rosemary", "audio/music/mc05/mc05_rosemary.ogg"),
        ("mc05_halo", "audio/music/mc05/mc05_halo.ogg"),
        ("mc05_low", "audio/music/mc05/mc05_low.ogg"),
    )

    _mc05_states = {
        "reveal": {
            "mc05_base": 1.00,
            "mc05_rosemary": 0.26,
            "mc05_halo": 0.34,
            "mc05_low": 0.38,
        },
        "memory": {
            "mc05_base": 1.00,
            "mc05_rosemary": 0.50,
            "mc05_halo": 0.22,
            "mc05_low": 0.27,
        },
        "possibility": {
            "mc05_base": 0.94,
            "mc05_rosemary": 0.22,
            "mc05_halo": 0.58,
            "mc05_low": 0.42,
        },
        "stillness": {
            "mc05_base": 1.00,
            "mc05_rosemary": 0.44,
            "mc05_halo": 0.10,
            "mc05_low": 0.16,
        },
    }

    for _mc05_channel, _mc05_filename in _mc05_channels:
        renpy.music.register_channel(
            _mc05_channel,
            mixer="music",
            loop=True,
            tight=True,
            buffer_queue=True,
            synchro_start=True,
        )

    def _mc05_apply_state(state, fade=1.4):
        if state not in _mc05_states:
            raise ValueError("Unknown MC05 music state: %r" % (state,))
        for channel, volume in _mc05_states[state].items():
            renpy.music.set_volume(volume, delay=fade, channel=channel)
        renpy.store.mc05_music_state = state
        renpy.store.mc05_music_pending = None
        renpy.store.mc05_music_request_pos = 0.0
        renpy.store.mc05_music_wait_seconds = 0.0

    def mc05_music_start(state="reveal", fadein=3.5):
        if state not in _mc05_states:
            raise ValueError("Unknown MC05 music state: %r" % (state,))
        _mc05_apply_state(state, fade=0.0)
        for channel, filename in _mc05_channels:
            renpy.music.play(
                filename,
                channel=channel,
                loop=True,
                synchro_start=True,
                fadein=fadein,
                tight=True,
            )
        renpy.store.mc05_music_started = True

    def mc05_music_request(state, quantize_bars=1):
        if state not in _mc05_states:
            raise ValueError("Unknown MC05 music state: %r" % (state,))
        if not renpy.store.mc05_music_started:
            mc05_music_start(state)
            return
        pos = renpy.music.get_pos(channel="mc05_base")
        if pos is None:
            _mc05_apply_state(state)
            return
        bars = max(1, int(quantize_bars))
        grid = MC05_BAR_SECONDS * bars
        phase = pos % grid
        wait = grid - phase
        if wait < 0.05:
            wait = grid
        renpy.store.mc05_music_pending = state
        renpy.store.mc05_music_request_pos = pos % MC05_LOOP_SECONDS
        renpy.store.mc05_music_wait_seconds = wait

    def _mc05_music_tick():
        if not renpy.store.mc05_music_pending:
            return
        pos = renpy.music.get_pos(channel="mc05_base")
        if pos is None:
            _mc05_apply_state(renpy.store.mc05_music_pending)
            return
        current = pos % MC05_LOOP_SECONDS
        elapsed = current - renpy.store.mc05_music_request_pos
        if elapsed < -0.05:
            elapsed += MC05_LOOP_SECONDS
        if elapsed + 0.035 >= renpy.store.mc05_music_wait_seconds:
            _mc05_apply_state(renpy.store.mc05_music_pending)

    def mc05_music_stop(fadeout=2.0):
        for channel, _filename in _mc05_channels:
            renpy.music.stop(channel=channel, fadeout=fadeout)
        renpy.store.mc05_music_started = False
        renpy.store.mc05_music_pending = None

    if "mc05_music_quantizer" not in config.overlay_screens:
        config.overlay_screens.append("mc05_music_quantizer")


screen mc05_music_quantizer():
    if mc05_music_pending is not None:
        timer 0.04 repeat True action Function(_mc05_music_tick)
