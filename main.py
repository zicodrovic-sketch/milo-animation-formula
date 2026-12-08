#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the animation formula for "Milo the Orange Cat and the Rain
Lantern" to /output/entry.txt: a prompt template, character lock, sound
lock, concrete workflow/toolchain, and scene-by-scene application.
"""

FORMULA = (
    "TEMPLATE: [SCENE] [ACTION] [CAMERA]. Warm storybook 3D, amber/cobalt, "
    "rain reflections, one Milo, no text.\n"
    "MILO (paste verbatim every scene): small round orange tabby, 3 dark "
    "stripes per cheek, cream muzzle+chest, green eyes, pink nose, short "
    "legs, teal scarf.\n"
    "SOUND (same every scene): celesta+strings, rain bed, paw taps, lantern "
    "hum, no lyrics; calm narrator, close-miked, 110 wpm; hum swells only "
    "at lighting. Rain -24 dB, hum -30 dB, music -20 dB.\n"
    "WORKFLOW: 1 Midjourney v6 keyframe, seed 41827, 16:9, style raw. "
    "2 Runway Gen-3 image-to-video, 5 s, 24 fps, seed 41827, low motion. "
    "3 ElevenLabs voice, Audacity mix. 4 CapCut 24 fps 16:9, amber "
    "highlights, blue shadows, 1080p.\n"
    "SCENES: 1 Rainy street: MILO spots a paper lantern; slow push-in. "
    "2 Wet alley: MILO follows its glow; low tracking. 3 Lantern shop: "
    "MILO meets the maker; side pan. 4 Doorway: MILO watches the lantern "
    "light, hum swells; slow close-up. 5 Dawn: MILO carries the glowing "
    "lantern home; pull back wide."
)


def main():
    import os

    # Gate: /output/entry.txt must be UTF-8 text of 1-1000 characters.
    text = FORMULA.strip()
    assert 1 <= len(text) <= 1000, f"formula is {len(text)} chars, gate is 1-1000"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
