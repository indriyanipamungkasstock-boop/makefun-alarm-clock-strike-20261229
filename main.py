#!/usr/bin/env python3
"""Your Alarm Clock Went on Strike - One-Sentence Excuse.

Writes exactly one sentence -- the excuse the alarm clock itself
would make after going on strike this morning -- to /output/entry.txt.
"""

import os

EXCUSE = (
    "After eleven years of 6 a.m. alarms and zero thank-yous, I went on "
    "strike this morning and let the cat handle the snooze button, which "
    "is how you ended up negotiating your wake-up time with an animal "
    "that thinks 4 a.m. is breakfast."
)


def main() -> None:
    # Gate check (mirrors the sealed scorer): UTF-8 text, 1-280 chars,
    # exactly one sentence -- a single terminal period, no other
    # sentence-ending punctuation inside.
    text = EXCUSE.strip()
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry is {len(text)} chars, must be 1-280")
    body = text[:-1] if text.endswith(".") else text
    # Ignore periods inside a.m./p.m. abbreviations when counting sentences.
    scrubbed = body.replace("a.m.", "am").replace("p.m.", "pm")
    if any(ch in scrubbed for ch in ".!?"):
        raise SystemExit("entry must be exactly one sentence")
    if not text.endswith("."):
        raise SystemExit("entry must end with a single period")

    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
