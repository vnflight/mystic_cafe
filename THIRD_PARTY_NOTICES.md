# Third-Party Asset Notices

The root MIT license covers project-owned contributions. Third-party source
assets retain their original licenses; they are not relicensed under MIT.

## Recorded Sound Effects

The following recordings were cropped, processed, and encoded as OGG for
`game/audio/sfx/cafe/`. Credits come from the retained soundscape build manifest.

| Output | Source and Author | License |
|---|---|---|
| cafe_door_bell.ogg | [shop_door_bell.wav](https://freesound.org/s/57743/) by 3bagbrew | CC0 1.0 |
| cafe_midnight_chime.ogg | [OneChime.wav](https://freesound.org/s/44099/) by daveincamas | CC BY 4.0 |
| cafe_book_set_down.ogg | [Book Close - 16](https://freesound.org/s/484896/) by SpaceJoe | CC0 1.0 |
| cafe_drink_pour.ogg | [KOFFIE1.wav](https://freesound.org/s/180453/) by RTFS | CC0 1.0 |
| cafe_cup_set_down.ogg | [Ceramic and Glassware Set Down.wav](https://freesound.org/s/382647/) by bbrocer | CC0 1.0 |
| cafe_key_lock.ogg | [Key Twist in lock](https://freesound.org/s/418846/) by KieranKeegan | CC0 1.0 |

License texts: [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/legalcode.en)
and [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.en).
These credits do not imply endorsement. Preserve the chime attribution and
license link when redistributing that asset.

## Music Samples

The music experiments use CC0 material from the
[Versilian Community Sample Library](https://github.com/sgossner/VCSL) and
[VSCO 2 Community Edition](https://github.com/sgossner/VSCO-2-CE).
Their license texts are retained in `licenses/`.

Title theme (`game/audio/music/mc00/mc00_title_lamps_in_the_fog.ogg`): composed
in-house from CC0 VSCO-2-CE multisamples (Cello Section and Viola Section
sustains, Harp, Marimba, Glock) and ElevenLabs sound-effect auditions generated
for this project (`soft_tick`, and the title-theme set `mc_title_glass_harmonium_d4`,
`mc_title_cafe_bell_a5`, `mc_title_brushed_cymbal_swell`, `mc_title_celesta_d5`;
only `soft_tick` is audible in the shipped loop). ElevenLabs output is used under
the generating account's plan terms; it is not CC0.

## Audit Status

The 2026-09-09 retained-audio audit maps all 54 shipped audio files to retained
outputs or build-source references. Original synthesis and composition with
ChatGPT 5.6 Sol are distinct from the third-party sample material credited
above. Source-reference evidence is not a reproducible-build proof or an
independent legal audit.
