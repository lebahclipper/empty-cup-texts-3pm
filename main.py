# SPDX-License-Identifier: MIT
"""What an Empty Coffee Cup Would Text You at 3 PM."""

import os
from pathlib import Path

# The mug texts like a coworker who has rehearsed this in the sink:
# a soft hello, the 3pm status report, then one gentle threat.
BEATS = (
    "hey. it's your mug.",
    "3pm check-in: still empty, still on your desk, still believing in us.",
    "refill me before I tell the plant how you treat me.",
)
TEXT = " ".join(BEATS)


__all__ = ["BEATS", "TEXT", "render", "output_path", "main"]


def render() -> str:
    """Return the mug's text, guaranteed inside the 1-160 character limit."""
    if not 1 <= len(TEXT) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(TEXT)}")
    return TEXT


def output_path() -> Path:
    """Default to /output/entry.txt; OUTPUT_DIR overrides for local tests."""
    return Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
