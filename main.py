#!/usr/bin/env python3
"""The Friday Afternoon Alibi — writes one excuse line to /output/entry.txt.

Pure standard library, deterministic: the entry text is a fixed string.
"""

from pathlib import Path

ENTRY = (
    "I deleted the production database at 4:47pm, but I've already filed "
    "the incident under 'Monday's problem' \u2014 priority low, "
    "assignee: future me."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
