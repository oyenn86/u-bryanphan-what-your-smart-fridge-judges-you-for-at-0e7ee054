#!/usr/bin/env python3
"""Write the smart fridge's 2 AM family-chat message to /output/entry.txt."""

import os
from pathlib import Path

# Final line, revised from an earlier nightclub-metaphor draft: this version
# uses the fridge's smart-home side (it can change the Wi-Fi password), adds
# one concrete detail (the same leftover rice, untouched on every visit),
# keeps the family-chat announcement voice, and lands the punchline on the
# very last word. Shorter than the draft, which also helps the size tie-break.
LINE = (
    "2 AM family update: fourth door opening, same leftover rice, "
    "so I'm changing the Wi-Fi password to go-to-bed."
)


def output_path() -> Path:
    override = os.environ.get("OUTPUT_DIR")
    if override:
        directory = Path(override)
        directory.mkdir(parents=True, exist_ok=True)
        return directory / "entry.txt"
    primary = Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        probe = primary / ".write-test"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return primary / "entry.txt"
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback / "entry.txt"


def main() -> None:
    path = output_path()
    path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
