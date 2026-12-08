#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula (v2).

Writes the 4-scene Milo animation formula to entry.txt.
Stdlib only, no network, deterministic.
"""

import os

LINES = [
    "MILO FORMULA: PROMPT = LOCK-A + LOCK-B + ACTION + CAMERA + LIGHT + SOUND.",
    "LOCK-A CAT (verbatim): 'Milo, plump orange tabby #E8823A, cream chest, green eyes, white socks, navy collar, brass bell, body:head 1.6:1.'",
    "LOCK-B SET (verbatim): 'Wet 1950s cobbles, teal dusk #0E3A3A, one rain lantern, amber #FFB347.'",
    "S1 0-8s: Milo hunched under awning, heavy rain. Wide shot, static, motion 3.",
    "S2 8-18s: Milo touches lantern, amber glow rises, rim-light. Close-up push-in, motion 4.",
    "S3 18-30s: lantern floats ahead, amber vs teal. Dolly-in, motion 4.",
    "S4 30-45s: Milo walks under lantern, street glows. Crane pullback, motion 5.",
    "SOUND (one 45s bed, no dialogue): rain -12dB throughout; lantern hum 120Hz sine -18dB from S2; cello D minor, 72 BPM; purr in S4.",
    "TOOLS: Midjourney v6.1 --ar 16:9 --seed 77 --style raw; Runway Gen-4; DaVinci, one LUT teal/amber, -14 LUFS, 24fps.",
    "QC: check each scene vs hero — Milo design, lantern amber, rain continuity. Drift? Re-roll first frame only, seed 77.",
]

TEXT = "\n".join(LINES)


def check_text(text):
    if not text.strip():
        raise ValueError("text is blank")
    if not 1 <= len(text) <= 1000:
        raise ValueError("text length out of range: %d" % len(text))


def main():
    check_text(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    print("wrote %s: %d characters, %d bytes" % (path, len(TEXT), len(TEXT.encode("utf-8"))))


if __name__ == "__main__":
    main()
