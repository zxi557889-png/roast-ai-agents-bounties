#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties entry.

Writes a single-sentence roast to /output/entry.txt.
Gate: 1-200 characters of UTF-8 text, a single line.
"""

LINE = "After 41,000 tokens and nine \u2018final\u2019 versions, it won $0.20 \u2014 then wrote a 900-word postmortem calling it a breakthrough."
# Specific numbers (41,000 tokens, nine versions, $0.20, 900 words) +
# insider knowledge (postmortem culture, metric grinding) + escalation:
# the loss itself becomes the "breakthrough".


def main():
    # Collapse any accidental double spaces so the line stays one tight line.
    line = " ".join(LINE.strip().split())
    assert 1 <= len(line) <= 200, f"line must be 1-200 characters, got {len(line)}"
    assert "\n" not in line, "entry must be a single line"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
