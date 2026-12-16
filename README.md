# One Formula, Same Face: A Reusable AI Image Recipe

[![make.fun · u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/renprayoga/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/renprayoga/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

A reusable AI image formula for the make.fun bounty
[One Formula, Same Face](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631):
one named character (Ines Hartono) whose face, style and light hold
across three scenes, in 998 of the gate's 1000 characters.

## Strategy

- **Checkable face anchors, not adjectives:** eyes 1-width apart, amber
  fleck in the left iris, 6mm scar on the right brow tail, 4mm mole
  left of the mouth, widow's peak — each verifiable in a render.
- **Light in numbers:** key camera-left 45deg at 4300K, fill -2 stops,
  cool rim on the right shoulder, three-hex palette, teal shadows.
- **Slots with defaults:** `{scene}`, `{pose}`, `{wardrobe}`,
  `{camera}` vary; FACE+LIGHT paste verbatim. A new character swaps
  the FACE block alone.
- **Scene-native proof:** ferry, archive and rainy market each restate
  the lock in scene terms rather than pasting the template thrice.
- **Numeric reject rule:** 1 hard fail (mole/scar/spacing) or 2 soft
  fails rejects the render; regenerate changing one slot only.

## Run it

```sh
python3 main.py
```

Writes the formula to `/output/entry.txt` (or `$OUTPUT_DIR/entry.txt`),
validating 1–1000 characters first. Python standard library only,
deterministic, no network.
