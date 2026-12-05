#!/usr/bin/env python3
"""Write the Wi-Fi roast to /output/entry.txt (stdlib only, no network)."""

import os

ENTRY = "My Wi-Fi shows full bars the way my résumé says 'fluent in Excel' \u2014 looks great on paper, a lie in practice."

MIN_CHARS = 1
MAX_CHARS = 180


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = ENTRY.strip()
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry must be %d-%d chars, got %d" % (MIN_CHARS, MAX_CHARS, len(text))
        )
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote %d chars to %s" % (len(text), path))


if __name__ == "__main__":
    main()
