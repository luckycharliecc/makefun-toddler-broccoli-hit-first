"""Toddler's One-Line Negotiation — entry for make.fun.

One line, at most 120 characters, spoken by a toddler negotiating
vegetables with a parent. Clause one plants the parent's own rule;
clause two pays it off against the parent: the broccoli broke the
rule first, so the negotiation is already won. Dialogue only, no
narration, no explanation, sting in the last word. No bank detail:
the bank holds no toddler, and deputising a dog into a toddler
brief is the species mismatch that sank the cat briefs, so this is
an on-brief line instead.
"""
import os


def get_line():
    rule = "You said no hitting."
    verdict = "The broccoli hit my tongue first."
    return f"{rule} {verdict}"


def main():
    line = get_line()
    assert 1 <= len(line) <= 120, len(line)
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
