## Mystic Café — A short visual novel about a mysterious café and the choices we make.

## ============================================================================
## Transitions
## ============================================================================

define flash = Fade(0.1, 0.0, 0.5, color="#ffffff")

## ============================================================================
## Characters
## ============================================================================

define mc = Character("[player_name]", color="#c8e6ff")
define r = Character("Rosemary", color="#ff9ecb")
define old = Character("Old Man", color="#c8c8c8")
define v = Character("Mysterious Voice", color="#d4a0ff")
define n = Character("Narrator", color="#e8dcc8", what_italic=True)

## ============================================================================
## Variables
## ============================================================================

default player_name = "Alex"
default trust = 0
default curiosity = 0
default kindness = 0
default has_locket = False
default knows_secret = False
default helped_old_man = False
default room_orb_choice = None

## ============================================================================
## Image definitions (using solid colors and text as placeholders)
## ============================================================================

image bg street = Transform("images/backgrounds/BgStreet_v3.png", size=(1280, 720))
image bg cafe_exterior = Transform("images/backgrounds/BgCafeExterior_v4_signed.png", size=(1280, 720))
image bg cafe_interior = Transform("images/backgrounds/BgCafeInteriorMidnight_normal_candidate_20260812.png", size=(1280, 720))
image bg cafe_warm = Transform("images/backgrounds/BgCafeInteriorMidnight_warm_candidate_20260812.png", size=(1280, 720))
image bg kitchen = Transform("images/BgKitchen_v5.png", size=(1280, 720))
image bg back_room = Transform("images/backgrounds/BgBackRoom.png", size=(1280, 720))
image bg garden = Transform("images/backgrounds/BgGarden.png", size=(1280, 720))
image bg street_night = Transform("images/backgrounds/BgStreetNight_v3.png", size=(1280, 720))
image bg dream = Transform("images/backgrounds/BgDream.png", size=(1280, 720))
image bg sunrise = Transform("images/backgrounds/BgSunrise.png", size=(1280, 720))
image bg void = Solid("#000000")

image rosemary happy = Transform("images/characters/Rosemary_happy_v5.png", zoom=0.55, yalign=1.0)
image rosemary welcome_serene = Transform("images/characters/Rosemary_welcome_serene_v5.png", zoom=0.55, yalign=1.0)
image rosemary neutral = Transform("images/characters/Rosemary_neutral_v5.png", zoom=0.55, yalign=1.0)
image rosemary neutral_kitchen = Transform("images/characters/Rosemary_neutral_v5.png", zoom=0.55, yalign=1.0, matrixcolor=BrightnessMatrix(-0.08))
image rosemary gentle_serious = Transform("images/characters/Rosemary_gentle_serious_v5.png", zoom=0.55, yalign=1.0)
image rosemary happy_empathic_sad = Transform("images/characters/Rosemary_happy_empathic_sad_v5.png", zoom=0.55, yalign=1.0)
image rosemary sad = Transform("images/characters/Rosemary_happy_empathic_sad_v5.png", zoom=0.55, yalign=1.0)
image rosemary mysterious = Transform("images/characters/Rosemary_mysterious.png", zoom=0.55, yalign=1.0)
image rosemary mysterious_playful = Transform("images/characters/Rosemary_mysterious_playful_v5.png", zoom=0.55, yalign=1.0)
image rosemary subtle_happy_surprised = Transform("images/characters/Rosemary_subtle_happy_surprised_v5.png", zoom=0.55, yalign=1.0)
image rosemary surprised = Transform("images/characters/Rosemary_subtle_happy_surprised_v5.png", zoom=0.55, yalign=1.0)

image oldman = Transform("images/characters/OldMan.png", zoom=0.55, yalign=1.0, xzoom=-1.0)
image oldman comforted = Transform("images/characters/OldMan_comforted.png", zoom=0.55, yalign=1.0, xzoom=-1.0)
image oldman smile = Transform("images/characters/OldMan_smile.png", zoom=0.55, yalign=1.0, xzoom=-1.0)

## ============================================================================
## Splash / Title Overlay
## ============================================================================

label splashscreen:
    scene black
    with Pause(0.5)

    show text "{size=+20}Mystic Café{/size}\n\n{size=-4}A cup of coffee can change everything.{/size}" at truecenter with dissolve
    with Pause(2.5)
    hide text with dissolve

    return

## ============================================================================
## MAIN STORY
## ============================================================================

label start:

    ## The title theme plays on the "music" channel; the opening cue uses its
    ## own mc01_* channels, so fade the theme out here, under the void, before
    ## anything else starts. Nothing overlaps and nothing cuts hard.
    stop music fadeout 2.0

    ## --- Ask player's name ---------------------------------------------------

    scene bg void
    with fade

    $ player_name = renpy.input("What is your name?", default="Alex", length=20)
    $ player_name = player_name.strip()
    if player_name == "":
        $ player_name = "Alex"

    ## --- Prologue ------------------------------------------------------------

    scene bg street
    with fade

    $ mc01_music_start("tired", 2.5)
    $ street_ambience_start(2.5, 0.78)

    n "The city felt different tonight. A thick fog rolled through the narrow streets, muffling the sounds of traffic and turning the streetlights into pale ghosts."

    mc "I really should have left the office earlier..."

    n "You pull your coat tighter and glance at your phone. 11:47 PM. The last bus left twenty minutes ago."

    mc "Great. Just great."

    n "As you trudge through the unfamiliar back streets, looking for a shortcut home, something catches your eye."

    scene bg cafe_exterior
    with dissolve

    $ mc01_music_request("threshold_hint", 4.5)

    n "A small café, nestled between two ancient brick buildings. A wooden sign swings gently in the breeze."

    n "\"The Mystic Café\" — painted in faded gold letters."

    $ mc01_music_request("threshold_bloom", 5.5)

    n "Warm amber light spills from the windows. The scent of fresh coffee and cinnamon drifts through the air."

    mc "I've walked this route a hundred times. How have I never noticed this place?"

    menu:
        "What do you do?"

        "Go inside — you could use a warm drink.":
            $ curiosity += 1
            jump enter_cafe

        "Peer through the window first.":
            $ curiosity += 2
            jump peek_window

        "Keep walking — it's late and you should get home.":
            jump keep_walking

## --- Keep Walking (Short Ending) -----------------------------------------

label keep_walking:

    $ mc01_music_request("missed", 1.8)

    scene bg street_night
    with dissolve

    n "You shake your head and keep walking. It's just a café. Nothing special."

    n "You find your way home eventually, cold and tired."

    n "But as you lie in bed that night, you can't shake the feeling that you missed something important."

    n "The scent of cinnamon lingers in your memory, and in your dreams you see warm amber light behind frosted glass."

    mc "Maybe I'll find it again tomorrow..."

    n "But you never do. The café is never there when you look for it."

    n "Some doors only open once."

    n "{b}Ending: The Road Not Taken{/b}"
    n "You got 1 of 5 endings."

    $ mc01_music_stop(3.0)
    $ street_ambience_stop(3.0)

    return

## --- Peek Through Window -------------------------------------------------

label peek_window:

    n "You cup your hands against the glass and peer inside."

    n "The interior is cozy — mismatched wooden furniture, bookshelves lining the walls, candles flickering on every table."

    n "There's only one person inside: a young woman behind the counter, reading a thick leather-bound book."

    n "As if sensing your gaze, she looks up and meets your eyes through the glass."

    n "She smiles and gestures for you to come in."

    mc "Well... it would be rude not to, now that she's seen me."

    jump enter_cafe

## --- Enter the Café ------------------------------------------------------

label enter_cafe:

    scene bg cafe_interior
    with fade

    $ mc01_music_stop(2.0)
    $ street_ambience_stop(2.0)
    $ mc03_music_start("welcome", gentle_intro=True)
    $ cafe_ambience_start()

    pause 1.5

    play foley cafe_door_bell

    n "A small bell chimes as you push open the heavy wooden door."

    n "The warmth hits you immediately — not just temperature, but something else. A feeling of comfort that seeps into your bones."

    n "The café is even more charming on the inside. Every surface tells a story: vintage photographs on the walls, peculiar trinkets on the shelves, a grandfather clock ticking softly in the corner."

    show rosemary happy with dissolve

    r "Welcome to the Mystic Café!"

    play foley_detail cafe_book_set_down

    n "The woman behind the counter sets down her book and beams at you. She has warm brown eyes and auburn hair tied back with a violet ribbon."

    show rosemary welcome_serene with dissolve

    r "You look like you could use something warm. I'm Rosemary — I run this little place."

    mc "I'm [player_name]. I honestly didn't even know this café existed."

    r "Most people don't. We have a way of... appearing when someone needs us."

    menu:
        "\"What do you mean by that?\"":
            $ curiosity += 1
            $ mc03_music_request("curious", 1)
            r "Oh, you'll see. For now, let's get you settled. What can I make you?"

        "\"That's a charming way to put it.\"":
            $ trust += 1
            $ mc03_music_request("welcome", 1)
            r "Charming? I suppose so. I like to think of it as honest. Now, what can I make you?"

    ## --- The Drink Choice ---------------------------------------------------

    menu:
        "Rosemary waits for your order."

        "A regular black coffee — keep it simple.":
            $ curiosity += 0
            $ mc03_music_request("welcome", 1)
            r "A purist! I can respect that."
            play foley cafe_drink_pour
            n "She pours a perfectly dark cup. The aroma alone makes you feel more awake."
            play foley_detail cafe_cup_set_down

        "Surprise me — your choice.":
            $ trust += 2
            $ mc03_music_request("curious", 1)
            show rosemary happy with dissolve
            r "Oh, I love an adventurous soul!"
            show rosemary welcome_serene with dissolve
            play foley cafe_drink_pour
            n "She moves behind the counter with practiced grace, mixing ingredients you can't quite identify."
            play foley_detail cafe_cup_set_down
            n "She slides a cup across the counter. The liquid shimmers faintly — violet at the edges, deep amber at the center."
            r "I call it the 'Threshold.' It's my own recipe."

        "Do you have tea? I don't really drink coffee.":
            $ kindness += 1
            $ mc03_music_request("warm", 1)
            r "Of course! I have a lovely chamomile-lavender blend."
            play foley cafe_drink_pour
            n "She prepares it with care, and the gentle floral scent fills the air around you."
            play foley_detail cafe_cup_set_down

    n "You take a seat at the counter. The first sip is remarkable — possibly the best drink you've ever had."

    mc "This is incredible. What's your secret?"

    r "If I told you, it wouldn't be a secret anymore, would it?"

    n "She winks, then leans against the counter."

    r "So, [player_name]... what brings you out so late on a night like this?"

    menu:
        "How do you respond?"

        "\"Just a long day at work. Nothing special.\"":
            $ mc03_music_request("welcome", 1)
            r "Hmm. I don't think that's entirely true. People who wander into the Mystic Café usually have more on their minds than overtime."
            mc "You're pretty perceptive."
            r "It comes with the territory."

        "\"Honestly? I feel a bit lost lately. Not just tonight — in general.\"":
            $ trust += 2
            $ kindness += 1
            $ mc03_music_request("warm", 1)
            r "That takes courage to admit. I think you're in the right place, then."
            n "Her expression softens, and for a moment something ancient and knowing flickers in her eyes."

        "\"I'm not sure, really. My feet just brought me here.\"":
            $ curiosity += 1
            $ mc03_music_request("curious", 1)
            r "Sometimes our feet are wiser than our heads. I believe that."

    ## --- The Old Man --------------------------------------------------------

    $ mc03_music_request("warm", 1)

    scene bg cafe_interior
    show rosemary neutral at right
    show oldman at left
    with dissolve

    play foley "<silence 0.5>"
    queue foley cafe_door_bell

    n "An elderly man shuffles in, leaning on a worn wooden cane. His coat is threadbare and damp from the fog."

    old "Excuse me... is this place still open? I saw the light..."

    r "Of course. Come in, come in. Sit anywhere you like."

    n "The old man settles into a chair near the window with a weary sigh. He pats his pockets and frowns."

    old "I... I'm afraid I don't have any money on me. I'm sorry, I'll go—"

    menu:
        "What do you do?"

        "\"Stay, please. I'll cover whatever you'd like.\"":
            $ kindness += 3
            $ helped_old_man = True
            jump help_old_man

        "\"Rosemary, would you mind? He looks like he needs it.\"":
            $ kindness += 2
            $ trust += 1
            $ helped_old_man = True
            r "Of course. This café has never turned anyone away."
            jump help_old_man

        "Stay quiet — it's not really your business.":
            n "Rosemary glances at you for a moment, then turns to the old man."
            r "Don't worry about money. Tonight, everything is on the house."
            show oldman comforted at left with dissolve
            n "Rosemary brings him a steaming bowl of soup and a cup of tea. He smiles down at the bowl and wraps both hands around its warmth."
            jump after_old_man

## --- Help the Old Man ----------------------------------------------------

label help_old_man:

    n "The old man looks at you with surprise and gratitude."

    old "That's very kind of you. Very kind indeed."

    show oldman comforted at left with dissolve

    n "Rosemary brings him a steaming bowl of soup and a cup of tea. He eats slowly, savoring every bite."

    n "After a while, he reaches into his coat and pulls out something small and tarnished."

    show oldman smile at left with dissolve

    old "[player_name], was it? I couldn't help but overhear. I want you to have this."

    n "He holds out an old silver locket on a delicate chain."

    old "It was my wife's. She passed many years ago. But this locket... it always helped me find my way when I was lost."

    menu:
        "\"I can't accept something so precious.\"":
            old "Please. I'm an old man with no one to give it to. It would make me happy knowing it went to someone kind."
            $ has_locket = True

        "\"Thank you. I'll treasure it.\"":
            $ has_locket = True
            $ trust += 1

    if has_locket:
        n "You take the locket carefully. It's warm to the touch — warmer than it should be."
        n "When you open it, there's no photograph inside. Instead, the interior seems to shimmer, like looking into deep water."
        mc "What...?"
        old "You'll understand when the time comes."
        n "When you look up, the old man is already at the door. He tips his hat, smiles, and disappears into the fog."
        hide oldman with dissolve
        r "He comes in from time to time. Always when someone needs to receive what he has to give."
        mc "That's cryptic."
        show rosemary mysterious_playful with dissolve
        r "Welcome to the Mystic Café."

    jump after_old_man

## --- After the Old Man ---------------------------------------------------

label after_old_man:

    scene bg cafe_interior
    show rosemary neutral
    with dissolve

    play foley cafe_midnight_chime
    $ cafe_ambience_level(0.30, 0.8)

    n "The grandfather clock strikes midnight. Its chime resonates through the café with an almost musical quality."

    # Keep the familiar café cue beneath the strike. After the player advances,
    # begin the reveal on its next beat and crossfade both pieces together.
    $ renpy.pause(mc03_seconds_to_next_beat())
    $ mc05_music_start("reveal", 2.2)
    $ mc03_music_stop(2.2)
    $ cafe_ambience_level(0.48, 2.2)

    scene bg cafe_warm
    show rosemary neutral
    with dissolve

    n "As the chime fades, something shifts. The candles flicker. The shadows deepen."

    r "Ah... midnight."

    n "Rosemary's demeanor changes. She sets down the glass she was polishing and looks at you with an expression that's equal parts serious and gentle."

    show rosemary gentle_serious with dissolve

    r "[player_name], I should tell you something about this café."

    r "The Mystic Café exists in a space between moments. Between one day and the next, between one chapter of your life and the next."

    r "People find their way here when they're at a crossroads — when a choice needs to be made."

    mc "What kind of choice?"

    r "That depends on the person."

    n "She reaches under the counter and pulls out two ornate keys — one silver, one gold."

    r "Behind this café, there are two doors. They've been waiting for you."

    r "The silver key opens the door to the Garden of Memories. There, you can revisit a moment from your past and understand it differently."

    r "The gold key opens the door to the Room of Possibilities. There, you can glimpse the paths your future might take."

    menu:
        "Which key do you choose?"

        "The silver key — the Garden of Memories.":
            $ curiosity += 1
            $ mc05_music_request("memory", 1)
            jump garden_path

        "The gold key — the Room of Possibilities.":
            $ curiosity += 2
            $ mc05_music_request("possibility", 1)
            jump room_path

        "\"What if I don't want either? What if I just want to stay here?\"":
            $ trust += 2
            $ mc05_music_request("stillness", 1)
            jump stay_path

## --- The Garden of Memories -----------------------------------------------

label garden_path:

    n "You take the silver key. It's cool in your hand, and for a moment you feel a pang of nostalgia you can't explain."

    r "Follow me."

    scene bg kitchen
    show rosemary neutral_kitchen
    with fade

    n "Rosemary leads you through the kitchen — past copper pots and bundles of dried herbs — to a small wooden door at the very back."

    r "Whatever you see in there... remember that the past can't be changed. But how you carry it can."

    play foley_detail cafe_key_lock
    n "You insert the silver key. It turns with a soft click."

    $ cafe_ambience_stop()
    $ mc05_music_stop(2.5)
    $ mc06_music_start("memory", 2.5)
    $ garden_ambience_start(2.5)

    scene bg garden
    with fade

    n "You step through and gasp."

    n "A vast garden stretches before you under a sky full of stars. Flowers you've never seen glow faintly in the darkness — blues, purples, and silvers."

    n "Pathways of pale stone wind between the flower beds, and at the center stands a great willow tree, its branches swaying in a breeze you can barely feel."

    n "Beneath the tree, you see a bench. And on that bench sits a figure you recognize."

    n "It's you — younger, maybe sixteen or seventeen."

    mc "Is that... me?"

    n "Your younger self sits hunched over, staring at the ground. You remember this feeling. A time when everything felt uncertain and overwhelming."

    menu:
        "What do you do?"

        "Sit beside your younger self.":
            $ kindness += 2
            $ mc06_music_request("compassion", 1)
            jump garden_sit

        "Watch from a distance.":
            $ curiosity += 1
            $ mc06_music_request("witness", 1)
            jump garden_watch

## --- Garden: Sit Beside ---------------------------------------------------

label garden_sit:

    n "You walk over and sit down on the bench. Your younger self doesn't look up, but somehow seems to know you're there."

    n "For a long time, you sit together in silence. The glowing flowers sway gently."

    n "Then, without thinking, you speak."

    mc "Hey. I know things feel impossible right now. I know you feel like you're not enough."

    mc "But I want you to know... you make it through. Not perfectly. Not without scars. But you make it."

    mc "And the things that hurt right now? They become the things that make you kind."

    n "Your younger self finally looks up. There are tears, but also the faintest smile."

    $ mc06_music_request("release", 1)

    n "Then the figure fades like morning mist, and you're alone under the willow tree."

    n "But you feel lighter. As if a weight you'd been carrying for years has quietly set itself down."

    $ kindness += 2

    jump garden_return

## --- Garden: Watch --------------------------------------------------------

label garden_watch:

    n "You stay at the edge of the garden, watching from behind a cluster of luminous flowers."

    n "Your younger self sits there for a while, then slowly stands up. They take a deep breath, square their shoulders, and walk down one of the stone paths."

    n "You watch them go and feel a strange pride."

    mc "I forgot that I did that. I forgot that even when things were at their worst, I kept going."

    $ mc06_music_request("release", 1)

    n "The figure disappears into the starlit distance, and the garden seems to brighten just a little."

    $ curiosity += 1

    jump garden_return

## --- Garden: Return -------------------------------------------------------

label garden_return:

    $ garden_ambience_stop(2.5)
    $ cafe_ambience_start()

    scene bg cafe_warm
    show rosemary welcome_serene
    with fade

    n "You find yourself back in the café. The garden door is closed behind you, and the silver key has vanished from your hand."

    r "How do you feel?"

    menu:
        "\"Lighter. Like I finally forgave myself for something.\"":
            $ trust += 1
            r "That's the garden's gift. We carry so much that isn't ours to carry."

        "\"Sad, but... in a good way? If that makes sense.\"":
            $ trust += 1
            show rosemary happy_empathic_sad with dissolve
            r "It makes perfect sense. Some sadness is just love with nowhere to go. The garden helps it find its way."

    jump finale

## --- The Room of Possibilities -------------------------------------------

label room_path:

    $ room_orb_choice = None

    n "You take the gold key. It's warm and hums faintly, as if alive."

    r "Follow me."

    scene bg kitchen
    show rosemary neutral_kitchen
    with fade

    n "Rosemary leads you through the kitchen to a door you're certain wasn't there before — tall, dark wood with intricate carvings of branching paths."

    r "The room will show you possibilities — not certainties. The future isn't written. Don't forget that."

    play foley_detail cafe_key_lock
    n "You insert the gold key. The carvings seem to shift and dance as the lock turns."

    $ cafe_ambience_stop()
    $ mc05_music_stop(2.5)
    $ mc07_music_start("room", 2.5)
    $ orb_ambience_start(2.5)

    scene bg back_room
    with fade

    n "The room beyond is vast and dark, except for floating orbs of golden light drifting through the air like lazy fireflies."

    n "Each orb contains a scene — a window into a possible future."

    n "Three orbs drift closer to you, as if drawn by your presence."

    menu:
        "Which orb do you reach for?"

        "The brightest one — shining with warm, steady light.":
            $ room_orb_choice = "bright"
            $ mc07_music_request("bright", 1)
            jump orb_bright

        "The flickering one — pulsing with restless energy.":
            $ room_orb_choice = "flickering"
            $ mc07_music_request("flickering", 1)
            jump orb_flickering

        "The dim one — barely glowing, hovering lowest.":
            $ room_orb_choice = "dim"
            $ kindness += 1
            $ mc07_music_request("dim", 1)
            jump orb_dim

## --- Orb: Bright ----------------------------------------------------------

label orb_bright:

    n "You touch the brightest orb and the room dissolves around you."

    scene bg sunrise
    with flash

    n "You see yourself in a sunlit apartment, laughing with people you love. There's warmth, stability, comfort."

    n "A simple life — but a full one. Morning coffee on a balcony. A dog at your feet. Phone calls with old friends."

    n "No fame, no fortune. Just... contentment."

    mc "Is this really a possible future for me?"

    v "It is. If you choose presence over ambition. If you let yourself be enough."

    n "The vision fades."

    $ trust += 1

    jump room_return

## --- Orb: Flickering ------------------------------------------------------

label orb_flickering:

    n "You reach for the flickering orb. The moment you touch it, energy surges through you."

    scene bg dream
    with flash

    $ mc07_music_request("flicker_shifting", 1)

    n "You see yourself on a stage — or maybe at a desk — or maybe at the helm of something entirely new. The image keeps shifting."

    $ mc07_music_request("flicker_extremes", 1)

    n "Success, but volatile. Breathtaking highs and crushing lows. A life lived at full volume."

    $ mc07_music_request("flicker_exhausted", 1)

    n "You see yourself exhausted but exhilarated. Alone sometimes, but never bored."

    mc "That looks... intense."

    v "It is. This path demands everything. But for some, that's exactly what they need."

    n "The vision fades."

    $ curiosity += 1

    jump room_return

## --- Orb: Dim -------------------------------------------------------------

label orb_dim:

    n "You gently cup the dim orb in your hands. It flickers, then grows slightly brighter at your touch."

    scene bg dream
    with flash

    $ mc07_music_request("dim_quiet", 1)

    n "You see yourself in a quiet room, writing. Or painting. Or simply sitting with someone who needs company."

    $ mc07_music_request("dim_acts", 1)

    n "It's a life of small, meaningful acts. Teaching a child to read. Holding a friend's hand in a hospital. Planting a garden in a forgotten lot."

    $ mc07_music_request("dim_grateful", 1)

    n "No one writes about this life in magazines. But the people in it are grateful you exist."

    $ mc07_music_request("dim_beautiful", 1)

    mc "That's... beautiful."

    v "Not everyone reaches for the dimmest light. It takes a certain kind of person to see the value in what's quiet."

    n "The vision fades."

    $ kindness += 2

    jump room_return

## --- Room: Return ---------------------------------------------------------

label room_return:

    $ orb_ambience_stop(2.5)
    $ cafe_ambience_start()

    scene bg cafe_warm
    show rosemary welcome_serene
    with fade

    n "You're back in the café. The gold key is gone, and the door behind you is just a wall now."

    if room_orb_choice == "flickering":
        $ mc07_music_request("flicker_afterimage", 1)

    r "What did you see?"

    menu:
        "Tell her everything.":
            $ trust += 2
            r "Thank you for sharing that with me. The room shows different things to different people, but the message is always the same."
            r "The future isn't something that happens to you. It's something you walk toward."

        "\"I'm still processing it.\"":
            r "Take your time. Some things need to settle before they make sense."

    jump finale

## --- Stay in the Café -----------------------------------------------------

label stay_path:

    r "You don't want to see your past or your future?"

    mc "I think... I've spent too long looking backward and too much energy worrying about what's ahead."

    mc "Right now, this moment, sitting here with good coffee and good company — this is enough."

    show rosemary subtle_happy_surprised with dissolve

    n "Rosemary stares at you for a long moment. Then she laughs — a real, warm, delighted laugh."

    r "Do you know how rare that is? Most people grab a key immediately. You might be the first person who's ever said that."

    mc "Is that a good thing?"

    r "It's a wonderful thing."

    play foley cafe_drink_pour
    n "She pours you another cup and sits down across from you."
    play foley_detail cafe_cup_set_down

    scene bg cafe_interior
    show rosemary welcome_serene
    with dissolve

    $ mc08_music_start("present", 2.5)
    $ mc05_music_stop(2.5)

    r "Then let's just talk. No magic doors, no mystical visions. Just two people sharing a moment."

    $ trust += 3
    $ kindness += 2
    $ knows_secret = True

    n "And so you talk. About everything and nothing. About childhood dreams and adult fears. About the way the world feels too big and too small at the same time."

    n "Hours pass like minutes."

    r "You know... this café has been here for a very long time. Longer than you'd believe."

    r "I've been its keeper for... well, let's just say a while."

    $ mc08_music_request("confession", 1)

    r "It gets lonely sometimes. People come, they choose a door, they have their experience, and they leave."

    r "But no one ever just... stays to talk."

    mc "Then I'm glad I did."

    $ mc08_music_request("companionship", 1)

    n "She smiles — not her usual bright, practiced smile, but something quieter and more real."

    jump finale

## ============================================================================
## FINALE
## ============================================================================

label finale:

    $ mc09_music_start("finale", 2.5)
    $ mc03_music_stop(2.5)
    $ mc05_music_stop(2.5)
    $ mc06_music_stop(2.5)
    $ mc07_music_stop(2.5)
    $ mc08_music_stop(2.5)

    scene bg cafe_interior
    show rosemary neutral
    with dissolve

    play foley cafe_midnight_chime volume 0.72
    $ cafe_ambience_level(0.36, 0.6)
    n "The grandfather clock chimes again. You glance at it — 1:00 AM."
    $ cafe_ambience_level(0.48, 2.0)

    r "It's getting late. Even the Mystic Café has to close eventually."

    mc "Will this place be here tomorrow?"

    n "Rosemary pauses, considering her answer."

    if trust >= 5 and kindness >= 5:
        jump ending_true

    elif has_locket and (kindness >= 4):
        jump ending_locket

    elif knows_secret:
        jump ending_friend

    elif curiosity >= 5:
        jump ending_seeker

    else:
        jump ending_wanderer

## --- Ending: True (Best) --------------------------------------------------

label ending_true:

    $ mc09_music_request("belong", 1)

    r "For you? Yes. I think it will be."

    n "She reaches behind the counter and pulls out a small card — cream-colored, with the café's name in gold."

    r "This is for people who understand what this place really is. Not a café — a reminder."

    r "A reminder that it's okay to pause. To reflect. To be kind — to others and to yourself."

    n "You take the card. On the back, in elegant handwriting, it reads: \"You are exactly where you need to be.\""

    if has_locket:
        n "The locket around your neck pulses warmly, and for a moment, you see the café's true form —"
        n "not a small shop on a foggy street, but a vast, luminous space stretching in all directions, full of warmth and possibility."

    r "Come back anytime, [player_name]. I mean it."

    mc "I will."

    $ cafe_ambience_stop()
    $ mc03_music_stop()
    $ mc05_music_stop()
    $ mc06_music_stop()
    $ garden_ambience_stop()
    $ mc07_music_stop()
    $ orb_ambience_stop()
    $ mc08_music_stop()
    $ mc09_play_stinger("belong")
    $ street_ambience_start(2.0, 0.68)

    scene bg street_night
    with fade

    n "You step outside. The fog has lifted. The stars are brilliant above you, and the air smells of rain and cinnamon."

    n "You know the way home now. You've known it all along."

    n "And when you glance back, the café is still there — warm and bright and waiting."

    n "{b}Ending: A Place to Belong{/b}"
    n "You got the True Ending. (1 of 5)"
    n "Thank you for playing Mystic Café."

    $ mc09_music_stop(2.0)
    $ mc09_stinger_stop()
    $ street_ambience_stop(2.0)

    return

## --- Ending: Locket -------------------------------------------------------

label ending_locket:

    $ mc09_music_request("locket", 1)

    r "That depends on whether you need it to be."

    $ cafe_ambience_stop()
    $ mc03_music_stop()
    $ mc05_music_stop()
    $ mc06_music_stop()
    $ garden_ambience_stop()
    $ mc07_music_stop()
    $ orb_ambience_stop()
    $ mc08_music_stop()
    $ mc09_play_stinger("locket")
    $ street_ambience_start(2.0, 0.74)

    n "You step outside, and the fog is thinner now. The locket around your neck glows faintly."

    scene bg street_night
    with fade

    n "As you walk home, you open the locket. This time, there's an image inside — the café, painted in miniature, warm and inviting."

    mc "A piece of the café... to carry with me."

    n "You close the locket and smile. The road ahead is long, but you don't feel lost anymore."

    n "Wherever you go, a small piece of warmth goes with you."

    n "{b}Ending: The Locket's Light{/b}"
    n "You got Ending 2 of 5."

    $ mc09_music_stop(2.0)
    $ mc09_stinger_stop()
    $ street_ambience_stop(2.0)

    return

## --- Ending: Friend -------------------------------------------------------

label ending_friend:

    $ mc09_music_request("friend", 1)

    r "You know... I'm not supposed to answer that. Café rules."

    r "But between you and me?"

    n "She leans in conspiratorially."

    show rosemary mysterious_playful with dissolve

    r "I'll leave the light on."

    $ cafe_ambience_stop()
    $ mc03_music_stop()
    $ mc05_music_stop()
    $ mc06_music_stop()
    $ garden_ambience_stop()
    $ mc07_music_stop()
    $ orb_ambience_stop()
    $ mc08_music_stop()
    $ mc09_play_stinger("friend")
    $ street_ambience_start(2.0, 0.74)

    scene bg street_night
    with fade

    n "You walk home through the thinning fog with a warmth in your chest that has nothing to do with coffee."

    n "You made a friend tonight — someone (or something) not quite ordinary."

    n "And somehow, that makes the ordinary world feel a little more magical."

    n "{b}Ending: Kindred Spirits{/b}"
    n "You got Ending 3 of 5."

    $ mc09_music_stop(2.0)
    $ mc09_stinger_stop()
    $ street_ambience_stop(2.0)

    return

## --- Ending: Seeker -------------------------------------------------------

label ending_seeker:

    $ mc09_music_request("seeker", 1)

    r "The café appears where it's needed. Whether you can find it again... that depends on whether you're looking."

    mc "That's not really an answer."

    r "No. But it's an invitation."

    $ cafe_ambience_stop()
    $ mc03_music_stop()
    $ mc05_music_stop()
    $ mc06_music_stop()
    $ garden_ambience_stop()
    $ mc07_music_stop()
    $ orb_ambience_stop()
    $ mc08_music_stop()
    $ mc09_play_stinger("seeker")
    $ street_ambience_start(2.0, 0.80)

    scene bg street_night
    with fade

    n "You walk home through the fog, your mind buzzing with questions."

    n "What was that place, really? Who is Rosemary? How old is the café?"

    n "You don't have answers. But for the first time in a long time, you feel awake — truly awake."

    n "And you know, with absolute certainty, that you'll spend the rest of your life searching for doors that others walk past."

    n "{b}Ending: The Eternal Curious{/b}"
    n "You got Ending 4 of 5."

    $ mc09_music_stop(2.0)
    $ mc09_stinger_stop()
    $ street_ambience_stop(2.0)

    return

## --- Ending: Wanderer (Default) -------------------------------------------

label ending_wanderer:

    $ mc09_music_request("wanderer", 1)

    r "I honestly don't know. The café has a mind of its own."

    mc "Well... thanks for the coffee, Rosemary. It was exactly what I needed."

    r "That's what we're here for."

    $ cafe_ambience_stop()
    $ mc03_music_stop()
    $ mc05_music_stop()
    $ mc06_music_stop()
    $ garden_ambience_stop()
    $ mc07_music_stop()
    $ orb_ambience_stop()
    $ mc08_music_stop()
    $ mc09_play_stinger("wanderer")
    $ street_ambience_start(2.0, 0.80)

    scene bg street_night
    with fade

    n "You step out into the night. The fog is still thick, but your feet find the way home without hesitation."

    n "As you walk, you think about the evening — the warmth, the conversation, the strange feeling that for one night, the world made a little more sense."

    n "You sleep well that night. Better than you have in months."

    n "And if the café is there tomorrow or not... well, at least tonight was real."

    n "{b}Ending: A Passing Warmth{/b}"
    n "You got Ending 5 of 5."

    $ mc09_music_stop(2.0)
    $ mc09_stinger_stop()
    $ street_ambience_stop(2.0)

    return
