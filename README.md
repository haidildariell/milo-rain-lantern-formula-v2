# Scene-Locked: The Milo Animation Formula (v2)

[![Scene-Locked: The Milo Animation Formula](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![Rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/haidildariell/milo-rain-lantern-formula-v2/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![Reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/haidildariell/milo-rain-lantern-formula-v2/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d

A tighter, fully specified 4-scene formula for a short animation about Milo, a plump orange tabby cat, and a hanging rain lantern on a wet 1950s cobblestone street at teal dusk. Version 2 replaces the generic v1 lock with named values everywhere: hex colours, decibel and hertz levels, tempo, motion strengths, and a per-scene check.

## How the formula works

- **Prompt template:** every scene prompt is built as `LOCK-A + LOCK-B + ACTION + CAMERA + LIGHT + SOUND`, so nothing is left to guess.
- **Character lock (verbatim):** LOCK-A fixes Milo as a plump orange tabby #E8823A with cream chest, green eyes, white socks, navy collar, brass bell, and body:head ratio 1.6:1; LOCK-B fixes the setting — wet 1950s cobbles at teal dusk #0E3A3A under one rain lantern, amber #FFB347. Both lock strings open every scene prompt.
- **4 scenes:** S1 Milo hunched under an awning in heavy rain (wide, static); S2 Milo touches the lantern as amber glow rises (close-up push-in); S3 the lantern floats ahead, amber against teal (dolly-in); S4 Milo walks beneath the lantern as the street glows (crane pullback).
- **Sound lock:** one continuous 45-second bed, no dialogue — rain loop at -12dB throughout, lantern hum as a 120Hz sine at -18dB from S2, cello in D minor at 72 BPM, a soft purr in S4.
- **Toolchain:** Midjourney v6.1 hero frame (`--ar 16:9 --seed 77 --style raw`), Runway Gen-4 image-to-video (motion 3–5 per scene), DaVinci with a single LUT (teal shadows, amber highlights), mix at -14 LUFS, 24fps.
- **QC loop:** after each scene, check the frame against the hero frame on three points — Milo's design, the lantern's amber, rain continuity. On drift, re-roll the first frame only with seed 77; the prompt stays unchanged.

## Run

```bash
python3 main.py
```

This writes the formula text to `/output/entry.txt` (UTF-8, 983 characters, no trailing newline). Set `OUTPUT_DIR` to write elsewhere, e.g. `OUTPUT_DIR=/tmp/out python3 main.py`. The program validates the text is 1–1000 characters and prints the character and byte counts.
