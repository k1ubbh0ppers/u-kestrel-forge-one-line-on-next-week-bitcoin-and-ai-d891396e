#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes one punchy sentence predicting what Bitcoin and AI agents do next
week to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Standard library only, no network, no randomness, fully deterministic.
"""

import os

ENTRY = (
    "Next week an AI agent will lose $50,000 of its owner's Bitcoin "
    "in 11 minutes, apologise in perfect English, and immediately raise "
    "a seed round to do it again."
)

# Gate the entry ourselves before writing: exactly one sentence, 1-280
# UTF-8 characters, not only whitespace, no embedded newline.
assert ENTRY.strip(), "entry must not be empty"
assert 1 <= len(ENTRY.encode("utf-8")) <= 280, (
    f"entry must be 1-280 characters, got {len(ENTRY)}"
)
assert "\n" not in ENTRY, "entry must be a single line"
assert ENTRY.count(".") == 1 and ENTRY.endswith("."), (
    "entry must be exactly one sentence"
)
assert "?" not in ENTRY and "!" not in ENTRY, (
    "entry must be one declarative sentence, no questions or exclamations"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
