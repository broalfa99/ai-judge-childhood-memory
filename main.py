#!/usr/bin/env python3
"""Write one nostalgic childhood memory to /output/entry.txt.

Entry for the make.fun bounty "Make the AI Judge Feel Nostalgic:
A Childhood Memory": a single sentence, at most 280 characters,
that brings back a childhood memory for the house judge.
"""

import os

MEMORY = (
    "My father carried me home on his shoulders after the fireworks, "
    "my cheek against his hair, the whole dark street smelling of "
    "gunpowder and summer grass."
)


def main() -> None:
    text = MEMORY.strip()
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry must be 1-280 characters, got {len(text)}")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be a single sentence")
    if "\n" in text or text != text.strip():
        raise SystemExit("entry must be one line with no surrounding whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"Wrote {len(text)} characters to /output/entry.txt")
    print(text)


if __name__ == "__main__":
    main()
