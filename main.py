"""A kitchen-table perfume inspired by Libre's public notes.

An original inspired-by blend for one 30 g bottle: every ingredient in
grams, top, heart and base built from the listed materials, simple
mixing and maceration steps, and one patch-test safety note. Lavender
is split across the top and the heart, as in the public note pyramid.
The amounts sum to exactly 30.00 g.
"""

import os

ENTRY = (
    "Libre-inspired kitchen perfume, 30 g bottle (original blend, not the proprietary formula).\n"
    "Top: mandarin oil 0.45 g, blackcurrant bud absolute 0.15 g, petitgrain oil 0.30 g, lavender oil 0.35 g.\n"
    "Heart: lavender oil 0.35 g, orange blossom absolute 0.35 g, jasmine absolute 0.25 g.\n"
    "Base: musk accord 0.50 g, vanilla absolute 0.40 g, cedarwood oil 0.30 g, ambergris accord 0.20 g.\n"
    "Carrier: perfumer's alcohol 26.40 g.\n"
    "Mix base, then heart, then top into the alcohol in glass; cap and shake 1 minute. "
    "Macerate dark and cool 14 days, shaking daily; rest 2 days, then bottle.\n"
    "Safety: patch-test one drop inside the elbow and wait 24 hours; stop if irritation occurs."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        # Exactly one trailing newline, whatever ENTRY ends with.
        fh.write(ENTRY.rstrip("\n") + "\n")


if __name__ == "__main__":
    main()
