#!/usr/bin/env python3
"""A reusable AI video formula that locks character, voice and finish.

Revised with a hard rule: never change anchors mid-series.

The whole entry is the text below: one small program writes it to
/output/entry.txt, checking the 1000-character gate first so
an over-long edit fails loudly here instead of silently in grading.
"""

import os

LIMIT = 1000  # the competition gate, in characters
LINE = (
    '1) LOCK: build a character sheet (front/side/expressions) + identity anchors: face shape, hair, outfit, palette hex, proportions, one signature prop; reuse the same seed and reference image every shot. 2) SHOT TEMPLATE: [anchor block verbatim] + action + camera (lens, angle, move) + lighting + style + negative: no face drift, extra fingers, wardrobe change, text. 3) CONTINUITY: same wardrobe/prop/background per scene, match eyelines, cut on motion, keep screen direction. 4) VOICE: one voice profile (age, timbre, pace), record dialogue first, lip-sync to it, room tone + music at -18dB under speech. 5) FINISH: upscale 2x, interpolate to 24fps, fix flicker, export 1080p. 6) QC: freeze first/last frame of each shot vs sheet; if hair, outfit or palette moved, regenerate that shot only with stronger reference weight. Never change anchors mid-series.'
)


def main():
    assert 1 <= len(LINE) <= LIMIT, f"entry is {len(LINE)} chars, gate is {LIMIT}"
    assert LINE.strip(), "entry must not be only white space"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
