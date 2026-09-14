## Quiet environmental audio and Foley for the first café scene.

define audio.cafe_roomtone = "audio/ambience/cafe_interior_roomtone.ogg"
define audio.street_fog_night = "audio/ambience/street_fog_night.ogg"
define audio.cafe_door_bell = "audio/sfx/cafe/cafe_door_bell.ogg"
define audio.cafe_midnight_chime = "audio/sfx/cafe/cafe_midnight_chime.ogg"
define audio.cafe_book_set_down = "audio/sfx/cafe/cafe_book_set_down.ogg"
define audio.cafe_drink_pour = "audio/sfx/cafe/cafe_drink_pour.ogg"
define audio.cafe_cup_set_down = "audio/sfx/cafe/cafe_cup_set_down.ogg"
define audio.cafe_key_lock = "audio/sfx/cafe/cafe_key_lock.ogg"

init -19 python:
    renpy.music.register_channel(
        "ambience",
        mixer="sfx",
        loop=True,
        tight=True,
        buffer_queue=True,
    )
    renpy.music.register_channel("foley", mixer="sfx", loop=False)
    renpy.music.register_channel("foley_detail", mixer="sfx", loop=False)
    renpy.music.register_channel(
        "street_ambience",
        mixer="sfx",
        loop=True,
        tight=True,
        buffer_queue=True,
    )

    def cafe_ambience_start(fadein=1.5):
        renpy.music.set_volume(0.62, delay=0.0, channel="ambience")
        renpy.music.play(
            renpy.store.audio.cafe_roomtone,
            channel="ambience",
            loop=True,
            fadein=fadein,
            tight=True,
        )

    def cafe_ambience_stop(fadeout=1.5):
        renpy.music.stop(channel="ambience", fadeout=fadeout)

    def cafe_ambience_level(volume=0.62, fade=1.0):
        renpy.music.set_volume(volume, delay=fade, channel="ambience")

    def street_ambience_start(fadein=2.5, volume=0.78):
        renpy.music.set_volume(volume, delay=0.0, channel="street_ambience")
        renpy.music.play(
            renpy.store.audio.street_fog_night,
            channel="street_ambience",
            loop=True,
            fadein=fadein,
            tight=True,
        )

    def street_ambience_stop(fadeout=2.0):
        renpy.music.stop(channel="street_ambience", fadeout=fadeout)
