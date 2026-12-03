#!/usr/bin/env python3
"""The Microwave's Best Excuse — make.fun entry.

Writes one line (at most 280 characters): the excuse a microwave gives
when it stops heating food but keeps spinning.

Standard library only, no network, deterministic output.
"""

import os
import sys

EXCUSE = (
    "The heating element quit without notice, "
    "so I'm keeping the plate spinning to make it look like I'm still trying."
)

MAX_CHARS = 280


def build_excuse() -> str:
    """Return the entry line, exactly one line, no trailing newline issues."""
    line = EXCUSE.strip()
    return line


def validate(line: str) -> None:
    """Fail loudly if the line breaks the gate rules."""
    if not line or not line.strip():
        raise ValueError("entry line is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    # One sentence only: at most one sentence-ending mark, and only at the end.
    terminators = sum(1 for ch in line if ch in ".!?")
    if terminators > 1 or (terminators == 1 and line[-1] not in ".!?"):
        raise ValueError("entry line must be a single sentence")


def main() -> int:
    line = build_excuse()
    validate(line)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")

    print(f"Wrote {len(line)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
