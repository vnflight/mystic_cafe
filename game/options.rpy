## This file contains options that can be changed to customize your game.

## Basics ######################################################################

define config.name = _("Mystic Café")

define gui.show_name = True

define config.version = "1.0"

define gui.about = _("A short visual novel about a mysterious café and the choices we make.\n\nCreated with Ren'Py.\n\nAudio credit: 'OneChime.wav' by daveincamas, used under CC BY 4.0.\n{a=https://freesound.org/s/44099/}Source{/a} · {a=https://creativecommons.org/licenses/by/4.0/}License{/a}")

define build.name = "mystic_cafe"

define build.version = "1.0"

## Sounds and music ############################################################

define config.has_sound = True
define config.has_music = True

## Title theme: a seamless 64-second loop. `label start` fades it out before
## the opening cue; Ren'Py restarts it whenever the main menu returns.
define config.main_menu_music = "audio/music/mc00/mc00_title_lamps_in_the_fog.ogg"
define config.main_menu_music_fadein = 1.5
define config.has_voice = False


## Transitions #################################################################

define config.enter_transition = dissolve
define config.exit_transition = dissolve

define config.after_load_transition = None

define config.end_game_transition = None


## Window management ###########################################################

define config.window = "auto"

define config.window_show_transition = Dissolve(.2)
define config.window_hide_transition = Dissolve(.2)


## Preference defaults #########################################################

default preferences.text_cps = 30

default preferences.afm_time = 15


## Save directory ##############################################################

define config.save_directory = "mystic_cafe-1"


## Icon ########################################################################

define config.window_icon = "gui/window_icon_coffee_v1.png"


## Build configuration #########################################################

init python:

    config.searchpath.append(config.renpy_base + "/sdk-fonts")
    build.classify_renpy("sdk-fonts/**", "all")
    build._sdk_fonts = True

    build.classify('**~', None)
    build.classify('**.bak', None)
    build.classify('**/.**', None)
    build.classify('**/#**', None)
    build.classify('**/thumbs.db', None)

    build.documentation('*.html')
    build.documentation('*.txt')

define config.console = True
