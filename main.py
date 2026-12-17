#!/usr/bin/env python3
"""Kitchen perfumery: original Libre-inspired parfum, 10.00 g bottle.

Design choices (gate: entry.txt 1-800 chars; judge: beginner could
follow it at a kitchen table, every ingredient in grams, top/heart/
base from the listed notes, mixing + maceration, one patch test):
- 20% concentrate (2.00 g) in 8.00 g perfumer's alcohol = a real
  parfum strength a beginner can still measure on a 0.01 g scale.
- Lavender appears twice on purpose: bright lavender oil in the top,
  softer lavender absolute in the heart, matching Libre's pyramid.
- Smallest amount is 0.05 g (cedar, ambergris accord) so nothing
  needs a lab balance; potent absolutes stay at 0.10-0.30 g.
- Ambergris is an accord, not the animal material: kitchen-safe and
  honestly labelled, and the blend is stated as original inspired-by.
"""
import os
import sys

# (section, [(ingredient, grams), ...]) -- concentrate only.
SECTIONS = [
    ("Top", [
        ("lavender oil", 0.35),
        ("mandarin oil", 0.25),
        ("blackcurrant bud absolute", 0.10),
        ("petitgrain oil", 0.20),
    ]),
    ("Heart", [
        ("lavender absolute", 0.15),
        ("orange blossom absolute", 0.30),
        ("jasmine absolute", 0.20),
    ]),
    ("Base", [
        ("white musk", 0.20),
        ("vanilla absolute", 0.15),
        ("cedarwood oil", 0.05),
        ("ambergris accord", 0.05),
    ]),
]
ALCOHOL_G = 8.00
TOTAL_G = 10.00
MAX_CHARS = 800

NOTES = ["lavender", "mandarin", "blackcurrant", "petitgrain",
         "orange blossom", "jasmine", "musk", "vanilla", "cedar",
         "ambergris"]


def build() -> str:
    concentrate = round(sum(g for _, items in SECTIONS
                            for _, g in items), 2)
    assert concentrate == 2.00, concentrate
    assert round(concentrate + ALCOHOL_G, 2) == TOTAL_G
    pct = round(concentrate / TOTAL_G * 100)
    lines = [
        f"Libre-inspired kitchen parfum, {TOTAL_G:.2f} g bottle "
        f"({pct}% concentrate; original blend, not the proprietary "
        f"formula).",
    ]
    for section, items in SECTIONS:
        lines.append(section + ": " + ", ".join(
            f"{name} {grams:.2f} g" for name, grams in items) + ".")
    lines.append(
        f"Perfumer's alcohol {ALCOHOL_G:.2f} g. Total {TOTAL_G:.2f} g.")
    lines.append(
        "Weigh base, then heart, then top into a clean glass vial "
        "on a 0.01 g scale; add the alcohol, cap, shake 30 seconds. "
        "Macerate dark and cool 14 days, shaking daily; filter if "
        "cloudy, then bottle.")
    lines.append(
        "Patch test first: dab one drop inside the elbow, wait 24 h, "
        "and skip it if skin itches or reddens. Keep off broken skin "
        "and away from flame.")
    return "\n".join(lines)


def main() -> None:
    text = build()
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    low = text.lower()
    for note in NOTES:
        assert note in low, note
    out = sys.argv[1] if len(sys.argv) > 1 else (
        "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    )
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)
    print(len(text))


if __name__ == "__main__":
    main()
