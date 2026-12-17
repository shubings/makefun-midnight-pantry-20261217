#!/usr/bin/env python3
"""Midnight Pantry Rescue Recipe Card entry."""
import os
from pathlib import Path

ENTRY = """MIDNIGHT CHILI-CRISP CHICKPEA RICE (1 hungry human, 12 min)
Pantry raid: 200g cooked rice (or 90g dry), 120g drained canned chickpeas, 1 egg, 60g frozen peas, 1 tbsp oil, 2 tsp soy sauce, 1 tsp chili crisp, 1/2 tsp sugar, 1 garlic clove or 1/4 tsp garlic powder, squeeze of lemon/vinegar if you have it.
1. Pat chickpeas dry. Fry in oil over medium-high 4 min until golden spots appear; salt lightly.
2. Push chickpeas aside, scramble the egg in the same pan 30 sec. Add peas and garlic, 1 min.
3. Add rice, breaking clumps. Splash in 1 tbsp water, cover 2 min to steam, then uncover and fry 2 min for crisp edges.
4. Off heat: soy, sugar, chili crisp, lemon. Toss once. Taste: more soy for salt, more lemon for brightness.
Ratio to remember: roughly 2 parts rice to 1 part chickpea, sauce 2:1:1/2 (soy:chili crisp:sugar). Pro tip: dry chickpeas in a hot, uncrowded pan crunch like midnight croutons; wet ones only steam."""

CAP = 1000


def main() -> None:
    assert 1 <= len(ENTRY) <= CAP, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        Path(out_dir).mkdir(parents=True, exist_ok=True)
        target = Path(out_dir) / "entry.txt"
        target.write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
