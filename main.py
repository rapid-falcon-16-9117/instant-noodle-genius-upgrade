#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes one vivid sentence proposing the single best real-world upgrade
that turns a packet of instant noodles into a restaurant-grade bowl.
"""

import os

ENTRY = (
    "Crack one egg into the last 60 seconds, swirl it into silk, "
    "and your 49-cent Maruchan stops tasting like a dorm room "
    "and starts tasting like a Tokyo ramen bar at midnight."
)


def main() -> None:
    # Self-check: the gate requires UTF-8 text of 1 to 180 characters,
    # a single line, and exactly one sentence.
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars, gate is 1-180"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), (
        "entry must be exactly one sentence"
    )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"wrote {path}: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
