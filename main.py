"""Bitcoin Prediction Price Tomorrow.

Writes one original single-line Bitcoin price prediction to /output/entry.txt.
"""

import os
import re

ENTRY = "Bitcoin closes December 6 at $53,217 \u2014 after the quantum-encryption panic flushed longs with $2.64B in liquidations and a $50,730 intraday low, dip buyers lift it partway back toward the $54,345 daily pivot without clearing it."


def main():
    if len(ENTRY) > 500:
        raise ValueError(f"Entry is too long: {len(ENTRY)} characters, must be <= 500")
    if "\n" in ENTRY:
        raise ValueError("Entry must be a single line")
    if not re.search(r"\$\d{2,3},\d{3}", ENTRY):
        raise ValueError("Entry must contain a specific dollar price prediction")
    price = int(re.search(r"\$(\d{2,3}),(\d{3})", ENTRY).group(0)[1:].replace(",", ""))
    if price % 1000 == 0:
        raise ValueError("Prediction must not be a round clich\u00e9 number like $100,000")
    if "$91,450" in ENTRY:
        raise ValueError("Entry must not reuse the sibling bounty's $91,450 example price")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
