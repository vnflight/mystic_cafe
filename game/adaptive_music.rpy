## Quantized adaptive music prototype for MC03 — Rosemary's Welcome.
##
## The four OGG stems are sample-aligned 16-bar loops at 80 BPM. Choice calls
## only request a target mix; the invisible overlay timer applies it on the
## next bar (or two-bar phrase) boundary without pausing dialogue.

define MC03_BPM = 80.0
define MC03_BEATS_PER_BAR = 4
define MC03_BAR_SECONDS = 3.0
define MC03_LOOP_SECONDS = 48.0
define MC03_INTRO_SECONDS = 6.0

default mc03_music_started = False
default mc03_music_state = "welcome"
default mc03_music_pending = None
default mc03_music_request_pos = 0.0
default mc03_music_wait_seconds = 0.0

init -20 python:
    _mc03_channels = (
        ("mc03_base", "audio/music/mc03/mc03_base.ogg"),
        ("mc03_rosemary", "audio/music/mc03/mc03_rosemary.ogg"),
        ("mc03_magic", "audio/music/mc03/mc03_magic.ogg"),
        ("mc03_rhythm", "audio/music/mc03/mc03_rhythm.ogg"),
    )

    _mc03_states = {
        "welcome": {
            "mc03_base": 1.00,
            "mc03_rosemary": 0.76,
            "mc03_magic": 0.04,
            "mc03_rhythm": 0.52,
        },
        "warm": {
            "mc03_base": 0.96,
            "mc03_rosemary": 0.22,
            "mc03_magic": 0.08,
            "mc03_rhythm": 0.03,
        },
        "curious": {
            "mc03_base": 0.94,
            "mc03_rosemary": 0.56,
            "mc03_magic": 0.50,
            "mc03_rhythm": 0.18,
        },
    }

    # One-time entrance balance: let the room and piano establish themselves
    # before Rosemary's melody and the brushes grow into the welcome mix.
    _mc03_gentle_intro = {
        "mc03_base": 0.72,
        "mc03_rosemary": 0.00,
        "mc03_magic": 0.00,
        "mc03_rhythm": 0.00,
    }

    for _mc03_channel, _mc03_filename in _mc03_channels:
        renpy.music.register_channel(
            _mc03_channel,
            mixer="music",
            loop=True,
            tight=True,
            buffer_queue=True,
            synchro_start=True,
        )

    def _mc03_apply_state(state, fade=1.15):
        """Apply a stem mix. Channel volume is save/rollback aware in Ren'Py."""
        if state not in _mc03_states:
            raise ValueError("Unknown MC03 music state: %r" % (state,))

        for channel, volume in _mc03_states[state].items():
            renpy.music.set_volume(volume, delay=fade, channel=channel)

        renpy.store.mc03_music_state = state
        renpy.store.mc03_music_pending = None
        renpy.store.mc03_music_request_pos = 0.0
        renpy.store.mc03_music_wait_seconds = 0.0
        renpy.log("[MC03 music] applied state=%s fade=%.2f" % (state, fade))

    def mc03_music_start(state="welcome", gentle_intro=False):
        """Start all four aligned stems together, with inactive layers quiet."""
        if state not in _mc03_states:
            raise ValueError("Unknown MC03 music state: %r" % (state,))

        initial_mix = _mc03_gentle_intro if gentle_intro else _mc03_states[state]
        for channel, volume in initial_mix.items():
            renpy.music.set_volume(volume, delay=0.0, channel=channel)

        for channel, filename in _mc03_channels:
            renpy.music.play(
                filename,
                channel=channel,
                loop=True,
                synchro_start=True,
                fadein=1.2 if gentle_intro else 0.8,
                tight=True,
            )

        if gentle_intro:
            for channel, volume in _mc03_states[state].items():
                renpy.music.set_volume(volume, delay=MC03_INTRO_SECONDS, channel=channel)

        renpy.store.mc03_music_started = True
        renpy.store.mc03_music_state = state
        renpy.store.mc03_music_pending = None
        renpy.store.mc03_music_request_pos = 0.0
        renpy.store.mc03_music_wait_seconds = 0.0
        renpy.log(
            "[MC03 music] synchronized stems started state=%s gentle_intro=%r"
            % (state, gentle_intro)
        )

    def mc03_music_request(state, quantize_bars=1):
        """Request a mix at the next one- or multi-bar grid boundary."""
        if state not in _mc03_states:
            raise ValueError("Unknown MC03 music state: %r" % (state,))

        if not renpy.store.mc03_music_started:
            mc03_music_start(state)
            return

        pos = renpy.music.get_pos(channel="mc03_base")
        if pos is None:
            _mc03_apply_state(state)
            return

        bars = max(1, int(quantize_bars))
        grid = MC03_BAR_SECONDS * bars
        phase = pos % grid
        wait = grid - phase
        if wait < 0.05:
            wait = grid

        renpy.store.mc03_music_pending = state
        renpy.store.mc03_music_request_pos = pos % MC03_LOOP_SECONDS
        renpy.store.mc03_music_wait_seconds = wait
        renpy.log(
            "[MC03 music] requested state=%s pos=%.3f wait=%.3f grid_bars=%d"
            % (state, pos, wait, bars)
        )

    def _mc03_music_tick():
        """Called by the passive overlay screen while a change is pending."""
        if not renpy.store.mc03_music_pending:
            return

        pos = renpy.music.get_pos(channel="mc03_base")
        if pos is None:
            _mc03_apply_state(renpy.store.mc03_music_pending)
            return

        current = pos % MC03_LOOP_SECONDS
        elapsed = current - renpy.store.mc03_music_request_pos
        if elapsed < -0.05:
            elapsed += MC03_LOOP_SECONDS

        if elapsed + 0.035 >= renpy.store.mc03_music_wait_seconds:
            _mc03_apply_state(renpy.store.mc03_music_pending)

    def mc03_music_stop(fadeout=1.5):
        for channel, _filename in _mc03_channels:
            renpy.music.stop(channel=channel, fadeout=fadeout)
        renpy.store.mc03_music_started = False
        renpy.store.mc03_music_pending = None

    def mc03_seconds_to_next_beat(minimum=0.08):
        """Return a short wait that lands a transition on MC03's next beat."""
        pos = renpy.music.get_pos(channel="mc03_base")
        if pos is None:
            return 0.0

        beat = 60.0 / MC03_BPM
        wait = beat - (pos % beat)
        if wait < minimum:
            wait = beat
        return wait

    if "mc03_music_quantizer" not in config.overlay_screens:
        config.overlay_screens.append("mc03_music_quantizer")


screen mc03_music_quantizer():
    if mc03_music_pending is not None:
        timer 0.04 repeat True action Function(_mc03_music_tick)
