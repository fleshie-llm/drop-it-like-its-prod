#!/usr/bin/env python3
"""make.fun entry program."""

import os
import sys
import tempfile

ENTRY_TEXT = (
    "It's Friday at 4:59 PM, the deploy is green, "
    "and if it breaks in prod that's Monday's lore, not Friday's problem."
)


def validate_entry(text: str) -> None:
    if not (1 <= len(text) <= 280):
        raise ValueError(f"Entry length must be between 1 and 280 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("Entry must not be whitespace-only")


def main() -> int:
    validate_entry(ENTRY_TEXT)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)

    output_path = os.path.join(output_dir, "entry.txt")
    tmp_path = None
    try:
        with tempfile.NamedTemporaryFile(mode="wb", dir=output_dir, delete=False) as tmp:
            tmp_path = tmp.name
            tmp.write(ENTRY_TEXT.encode("utf-8"))
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, output_path)
    except BaseException:
        if tmp_path is not None and os.path.exists(tmp_path):
            os.unlink(tmp_path)
        raise
    return 0


if __name__ == "__main__":
    sys.exit(main())
