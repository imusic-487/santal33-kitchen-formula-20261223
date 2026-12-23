#!/usr/bin/env python3
"""Write an inspired-by Santal 33 kitchen perfumery formula to entry.txt."""

import os
from pathlib import Path

ENTRY = """Inspired-by Santal 33 - 10.00g concentrate (0.01g scale, amber glass)
TOP: cardamom oil 0.30g; violet leaf absolute 0.08g; bergamot FCF 0.22g.
HEART: alpha-ionone 0.65g; cypriol (papyrus) oil 0.30g; Virginia cedarwood 0.85g.
BASE: sandalwood oil 3.20g; Javanol 0.18g; Ebanol 0.32g; Iso E Super 2.10g; ambroxan 0.20g; leather accord 0.20g; ethylene brassylate 0.90g; galaxolide 50% 0.50g.
Total 10.00g: creamy sandalwood first, iris-soft heart, faint smoky leather, green-spicy lift; nothing shouts.
Dilute 20%: 2.00g concentrate + 8.00g perfumer's alcohol = 10.00g spray. Swirl until clear; a warm-water bath (no flame) helps ambroxan dissolve.
Macerate capped, dark/cool, 3 weeks; shake daily week 1, then weekly. Chill, coffee-filter if hazy, rest 2 days.
Safety: patch-test inner elbow 24h; stop if red/itchy. Avoid broken skin, eyes, flame. Not for children; pregnant/sensitive: skip or ask a professional. Personal use; not the original.
"""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        try:
            target = Path(output_dir) / "entry.txt"
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY, encoding="utf-8")
            return
        except OSError:
            pass
    target = Path(__file__).resolve().parent / "output" / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
