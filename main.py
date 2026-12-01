"""Pitch a Game in One Line entry.

Writes one plain-text pitch line to $MAKEFUN_OUTPUT_DIR/entry.txt:
a single line, 1-140 characters, naming a game and its hook.
"""

import os
import sys

ENTRY = "Dungeon Daycare: your dungeon only pays when heroes survive, so you shove spike traps aside as your clumsy hero trips toward them."

# Why this pitch works: it flips the dungeon-keeper genre upside down.
# Every other dungeon game pays you for killing the hero; this one only
# pays when the hero walks out alive, so the player spends the whole game
# rescuing their guest from their own traps. The title does the setup in
# two words — a dungeon run like a daycare — and the last clause is the
# moment of play you can actually see: a spike trap sliding aside just
# as the clumsy hero trips toward it. The hero's clumsiness is the engine:
# without it, there would be nothing to save him from.


def main() -> int:
    if not 1 <= len(ENTRY) <= 140 or not ENTRY.strip():
        print("entry must be 1-140 non-whitespace characters", file=sys.stderr)
        return 1
    if "\n" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
