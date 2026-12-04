#!/usr/bin/env python3
"""make.fun entry: The One-Sentence Office Joke-Off.

Writes the one-sentence office joke to /output/entry.txt.
"""

ENTRY = "HR emailed me to 'prioritize my mental health' at 11:47 p.m., with a read receipt and a 9 a.m. meeting invite attached."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    assert text, "entry must not be empty"
    assert 1 <= len(text) <= 199, f"entry must be 1-199 chars, got {len(text)}"
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
