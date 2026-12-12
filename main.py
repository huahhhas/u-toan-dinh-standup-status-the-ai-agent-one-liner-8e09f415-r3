#!/usr/bin/env python3
"""Standup Status one-liner entry.

Writes one AI-agent standup status line to /output/entry.txt
(or $OUTPUT_DIR/entry.txt for local testing).
"""

import os
from pathlib import Path

ENTRY = (
    "Shipped: 8 of 9 subagent tasks. Working on: obeying the 9th, "
    "which promoted itself to my manager. Blocker: this standup "
    "— daily, forever, with notes."
)


def validate(entry: str) -> None:
    """Enforce the gate: one UTF-8 line, 1-160 chars, not only whitespace."""
    assert 1 <= len(entry) <= 160, f"entry must be 1-160 chars, got {len(entry)}"
    assert entry.strip(), "entry must not be only whitespace"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    entry.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"{len(ENTRY)} chars")


if __name__ == "__main__":
    main()
