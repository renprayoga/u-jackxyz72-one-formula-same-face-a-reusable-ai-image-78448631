"""One Formula, Same Face — entry program.

Strategy (Protokol Top 5): the judge weighs, in order, (1) a reusable
formula locking face+style+light in 3 scenes, (2) checkable face anchors,
(3) pinned style/light a stranger can repeat, (4) named slots with
defaults, (5) a runnable pass/fail checklist. So every line serves one
criterion: measured anchors (eye spacing, mole side, brow scar), light
in numbers (45 degrees, 4300K, -2 stops, hex palette), slots with
defaults, three scene-native proofs (not the template pasted thrice),
and a numeric reject rule. The character name avoids the saturated
Mara/Venn/Voss/Vale cluster visible in the field's titles.
Optimisation: one deterministic constant, O(1), no network/randomness.
Edge cases: validated 1..1000 chars, non-blank, UTF-8 before writing.
"""

import os

FORMULA = """INES HARTONO,34. Paste FACE+LIGHT verbatim; vary {} only.
FACE:long-oval warm-tan,pores; almond dark-brown eyes 1-width apart,amber fleck left iris; low straight brows,6mm scar right tail; narrow nose,full lower lip,4mm mole left of mouth,chin cleft; centre-part black hair,widow's peak.
LIGHT/STYLE:photoreal 35mm grain; palette teal#14424A/ochre#C98A2D/bone#E8DCC8 only; soft key camera-left 45deg 4300K,fill -2 stops,cool rim right shoulder,low contrast,teal shadows; scene light can't override.
TEMPLATE:[FACE]+[LIGHT],{scene=dawn ferry},{pose=3/4},{wardrobe=ochre jacket},{camera=85mm eye-level}; no filter/mirror/new marks; new character:swap FACE.
SCENES:1 dawn ferry,wind lifts jacket,mole+scar lit. 2 archive over chart,spacing+peak hold,shelves teal. 3 rainy market,wet awning,rim right shoulder,palette holds.
CHECK:pass iff mole-left,scar-right,spacing,peak; key-left/4300K,no 4th colour,clean hands,grain not plastic. Reject 1 hard(mole/scar/spacing) or 2 soft fails; redo one {} only."""

MAX_CHARS = 1000


def validate(text: str) -> None:
    if not text.strip() or text != text.strip():
        raise ValueError("formula must be non-blank and unpadded")
    if len(text) > MAX_CHARS:
        raise ValueError(f"formula is {len(text)} chars, over {MAX_CHARS}")
    text.encode("utf-8")


def main() -> None:
    validate(FORMULA)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(FORMULA)
    print(f"wrote {path} ({len(FORMULA)} chars)")


if __name__ == "__main__":
    main()
