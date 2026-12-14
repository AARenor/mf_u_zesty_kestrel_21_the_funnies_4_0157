"""Write one short late-excuse line for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "I'm late because the stairs took the long way round and I followed them."


def output_dir() -> Path:
    """Return MAKEFUN_OUTPUT_DIR, else OUTPUT_DIR, else /output."""
    name = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    return Path(name)


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
