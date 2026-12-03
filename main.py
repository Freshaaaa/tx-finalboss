"""One-liner entry: Name the Final Boss.

The brief asks for one original boss name, one to three words, nothing else. "The Final Auditor" is a boss who does not fight with a sword: he fights with a ledger. Every dodge is a discrepancy, every potion is an undeclared expense, and the only way to win is to survive the audit. The title is epic when spoken aloud because it turns the most boring job in the world into the last encounter in the game.
"""
import os

# The boss: an auditor, not a swordsman — every dodge is a discrepancy.
# The title is the whole joke: the last encounter is a performance review.
# One to three words only, as the brief demands; this one is three.
LINE = "The Final Auditor"

assert 1 <= len(LINE) <= 60, f"line length {len(LINE)} outside gate 1..60"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
