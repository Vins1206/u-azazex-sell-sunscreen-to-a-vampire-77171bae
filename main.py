"""Sell Sunscreen to a Vampire — make.fun entry.

Writes the single sales line to /output/entry.txt.
Pure stdlib, no network, no reads outside this repository.
"""

from pathlib import Path

LINE = "Why dodge the sun for 400 years when one bottle of SPF 100 turns it into a mild inconvenience? Buy it, vampire — daylight is back on the menu."


def main() -> None:
    # Self-gate: the competition accepts only 1-199 characters, one line.
    if not 1 <= len(LINE) <= 199 or "\n" in LINE or not LINE.strip():
        raise ValueError(f"entry line invalid: {len(LINE)} chars")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
