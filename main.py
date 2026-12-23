#!/usr/bin/env python3
"""Generate a beginner DIY perfume recipe inspired by Santal 33 notes."""
import re
from pathlib import Path

ENTRY = """Santal at the Kitchen Table: Beginner DIY Perfume
Inspired by the woody, leathery, iris character of Santal 33. This is an original learning recipe, not the exact formula.

100 gram batch, ingredients in grams:
Perfumer's alcohol carrier 85g
Sandalwood accord 5g
Cedarwood essential oil 2.5g
Cardamom essential oil 0.5g
Iris accord 2g
Violet leaf accord 0.5g
Leather accord 1.5g
Amber / ambroxan accord 1.5g
Musk accord 1.5g
Total 100g, a 15 percent fragrance load.

Maceration: weigh accords into clean glass, add alcohol, swirl, seal. Macerate in a cool dark place for 14 days, shaking gently once a day.
Curing: rest sealed for another 7 to 14 days. Filter only if cloudy, bottle, and label with the date and ingredients.
Patch test warning: patch test a drop on the inner elbow and wait 24 hours. Stop if irritation occurs. Check allergen and IFRA limits for every material, avoid eyes and broken skin, keep away from flame, and never ingest.
"""

def main():
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    for word in ("grams", "Maceration", "Curing", "Patch test",
                 "inspired by", "not the exact formula", "allergen"):
        assert word.lower() in text.lower(), word
    amounts = [float(x) for x in re.findall(r" (\d+(?:\.\d+)?)g\n", text)]
    assert len(amounts) == 9 and abs(sum(amounts) - 100.0) < 1e-9, amounts
    for dest in (Path("output/entry.txt"), Path("/output/entry.txt")):
        try:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(text, encoding="utf-8")
        except OSError:
            pass
    back = Path("output/entry.txt").read_text(encoding="utf-8")
    assert back == text
    print(back, end="")
    print(f"chars={len(text)}")

if __name__ == "__main__":
    main()
