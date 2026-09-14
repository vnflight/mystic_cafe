## Quantized adaptive music for MC09 — The Road Knows Your Name.

define MC09_BPM = 75.0
define MC09_BEATS_PER_BAR = 4
define MC09_BAR_SECONDS = 3.2
define MC09_LOOP_SECONDS = 64.0

default mc09_music_started = False
default mc09_music_state = "finale"
default mc09_music_pending = None
default mc09_music_request_pos = 0.0
default mc09_music_wait_seconds = 0.0

init -20 python:
    _mc09_channels = (
        ("mc09_road", "audio/music/mc09/mc09_road.ogg"),
        ("mc09_rosemary", "audio/music/mc09/mc09_rosemary.ogg"),
        ("mc09_light", "audio/music/mc09/mc09_light.ogg"),
        ("mc09_motion", "audio/music/mc09/mc09_motion.ogg"),
    )

    _mc09_states = {
        "finale": {"mc09_road": 0.78, "mc09_rosemary": 0.40, "mc09_light": 0.15, "mc09_motion": 0.08},
        "belong": {"mc09_road": 0.84, "mc09_rosemary": 0.58, "mc09_light": 0.28, "mc09_motion": 0.08},
        "locket": {"mc09_road": 0.78, "mc09_rosemary": 0.34, "mc09_light": 0.48, "mc09_motion": 0.04},
        "friend": {"mc09_road": 0.76, "mc09_rosemary": 0.68, "mc09_light": 0.16, "mc09_motion": 0.14},
        "seeker": {"mc09_road": 0.70, "mc09_rosemary": 0.28, "mc09_light": 0.34, "mc09_motion": 0.38},
        "wanderer": {"mc09_road": 0.74, "mc09_rosemary": 0.30, "mc09_light": 0.08, "mc09_motion": 0.03},
        "street_belong": {"mc09_road": 0.22, "mc09_rosemary": 0.22, "mc09_light": 0.46, "mc09_motion": 0.20},
        "street_locket": {"mc09_road": 0.12, "mc09_rosemary": 0.08, "mc09_light": 0.62, "mc09_motion": 0.08},
        "street_friend": {"mc09_road": 0.18, "mc09_rosemary": 0.38, "mc09_light": 0.24, "mc09_motion": 0.24},
        "street_seeker": {"mc09_road": 0.08, "mc09_rosemary": 0.08, "mc09_light": 0.40, "mc09_motion": 0.56},
        "street_wanderer": {"mc09_road": 0.18, "mc09_rosemary": 0.12, "mc09_light": 0.16, "mc09_motion": 0.14},
    }

    _mc09_stingers = {
        "belong": "audio/music/mc09/stingers/mc09_stinger_belong.ogg",
        "locket": "audio/music/mc09/stingers/mc09_stinger_locket.ogg",
        "friend": "audio/music/mc09/stingers/mc09_stinger_friend.ogg",
        "seeker": "audio/music/mc09/stingers/mc09_stinger_seeker.ogg",
        "wanderer": "audio/music/mc09/stingers/mc09_stinger_wanderer.ogg",
    }

    for _mc09_channel, _mc09_filename in _mc09_channels:
        renpy.music.register_channel(
            _mc09_channel,
            mixer="music",
            loop=True,
            tight=True,
            buffer_queue=True,
            synchro_start=True,
        )

    renpy.music.register_channel("ending_stinger", mixer="music", loop=False)

    def _mc09_apply_state(state, fade=1.5):
        if state not in _mc09_states:
            raise ValueError("Unknown MC09 music state: %r" % (state,))
        for channel, volume in _mc09_states[state].items():
            renpy.music.set_volume(volume, delay=fade, channel=channel)
        renpy.store.mc09_music_state = state
        renpy.store.mc09_music_pending = None
        renpy.store.mc09_music_request_pos = 0.0
        renpy.store.mc09_music_wait_seconds = 0.0

    def mc09_music_start(state="finale", fadein=2.5):
        if state not in _mc09_states:
            raise ValueError("Unknown MC09 music state: %r" % (state,))
        _mc09_apply_state(state, fade=0.0)
        for channel, filename in _mc09_channels:
            renpy.music.play(filename, channel=channel, loop=True, synchro_start=True, fadein=fadein, tight=True)
        renpy.store.mc09_music_started = True

    def mc09_music_request(state, quantize_bars=1):
        if state not in _mc09_states:
            raise ValueError("Unknown MC09 music state: %r" % (state,))
        if not renpy.store.mc09_music_started:
            mc09_music_start(state)
            return
        pos = renpy.music.get_pos(channel="mc09_road")
        if pos is None:
            _mc09_apply_state(state)
            return
        bars = max(1, int(quantize_bars))
        grid = MC09_BAR_SECONDS * bars
        phase = pos % grid
        wait = grid - phase
        if wait < 0.05:
            wait = grid
        renpy.store.mc09_music_pending = state
        renpy.store.mc09_music_request_pos = pos % MC09_LOOP_SECONDS
        renpy.store.mc09_music_wait_seconds = wait

    def _mc09_music_tick():
        if not renpy.store.mc09_music_pending:
            return
        pos = renpy.music.get_pos(channel="mc09_road")
        if pos is None:
            _mc09_apply_state(renpy.store.mc09_music_pending)
            return
        current = pos % MC09_LOOP_SECONDS
        elapsed = current - renpy.store.mc09_music_request_pos
        if elapsed < -0.05:
            elapsed += MC09_LOOP_SECONDS
        if elapsed + 0.035 >= renpy.store.mc09_music_wait_seconds:
            _mc09_apply_state(renpy.store.mc09_music_pending)

    def mc09_music_stop(fadeout=2.0):
        for channel, _filename in _mc09_channels:
            renpy.music.stop(channel=channel, fadeout=fadeout)
        renpy.store.mc09_music_started = False
        renpy.store.mc09_music_pending = None

    def mc09_play_stinger(name):
        if name not in _mc09_stingers:
            raise ValueError("Unknown MC09 stinger: %r" % (name,))
        _mc09_apply_state("street_" + name, fade=0.9)
        renpy.music.play(_mc09_stingers[name], channel="ending_stinger", loop=False, fadein=0.08)

    def mc09_stinger_stop(fadeout=0.8):
        renpy.music.stop(channel="ending_stinger", fadeout=fadeout)

    if "mc09_music_quantizer" not in config.overlay_screens:
        config.overlay_screens.append("mc09_music_quantizer")


screen mc09_music_quantizer():
    if mc09_music_pending is not None:
        timer 0.04 repeat True action Function(_mc09_music_tick)
