#!/usr/bin/env python3
"""Kitchen Perfumery: an original inspired-by J'adore recipe.

Candidate notes (kept brief):
1. Top-first listing read like a note checklist and buried the mixing order.
2. Base->heart->top listing (chosen) mirrors the actual mixing sequence,
   names all 18 public notes with drops, and keeps proportions wearable:
   35 drops of fragrance oil in 8 g perfumer's alcohol for a 10 ml spray
   (bright citrus/fruit top, jasmine-led white-floral heart, soft
   musk-vanilla base), with maceration and a patch-test note.
"""
import os

ENTRY = """Golden Orchard Veil (original, inspired by J'adore's public notes — not its formula): one 10 ml spray. Use skin-safe fragrance oils for each note and 8 g perfumer's alcohol.
Base: musk 3 drops, vanilla 2, cedar 1, blackberry 1.
Heart: jasmine 4 drops, lily-of-the-valley 3, freesia 2, rose 2, tuberose 1, orchid 1, plum 1, violet 1.
Top: bergamot 3 drops, mandarin 3, pear 2, peach 2, magnolia 2, melon 1.
At a kitchen table, add base drops to a clean bottle and swirl, then add heart drops and swirl again. Add top drops, pour in the alcohol, cap, label with the date, and shake 30 seconds.
Macerate 2 weeks in a dark cupboard, shaking daily the first week, so juicy fruit melts into luminous white flowers over soft musk and vanilla. Patch-test one spray inside your elbow; wait 24 hours and skip it if skin itches or reddens. Keep from eyes and broken skin; never ingest."""


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 900, f"entry length {len(text)} outside 1-900"
    assert text.strip(), "entry must not be only whitespace"
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        out = "./entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
    print(text)
    print(f"\n[{len(text)} characters -> {out}]")


if __name__ == "__main__":
    main()
