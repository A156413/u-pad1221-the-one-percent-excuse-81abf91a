#!/usr/bin/env python3
"""The one-percent excuse: what a laptop says as its battery dies.

A laptop at 1% battery has roughly one sentence left in it, and it spends
that sentence the way we all do when cornered: denying everything. The
line below is its final excuse — it did not ghost you, it simply used its
last seconds of life pretending the two of you never met.

This script is deliberately tiny and dependency-free. It writes the line
to a file (OUTPUT_PATH, default /output/entry.txt), reads the file back
to make sure every byte survived, sets the file mode to 0644, and echoes
the line to stdout.
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

LINE = (
    "I didn't ghost you — my laptop hit 1% and decided to spend its "
    "last seconds of life pretending it never met me."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def output_path() -> Path:
    """Where the line goes: OUTPUT_PATH if set, otherwise the default."""
    return Path(os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT))


def payload() -> bytes:
    """The line plus its trailing newline, encoded as UTF-8 bytes."""
    return f"{LINE}\n".encode("utf-8")


def ensure_parent(path: Path) -> None:
    """Make sure the directory holding the output file exists."""
    if path.parent != Path(""):
        path.parent.mkdir(parents=True, exist_ok=True)


def emit(path: Path) -> None:
    """Write the line to disk and stamp the file 0644."""
    ensure_parent(path)
    path.write_bytes(payload())
    os.chmod(path, 0o644)


def audit(path: Path) -> bool:
    """True when the file on disk is byte-for-byte the line we expect."""
    try:
        return path.read_bytes() == payload()
    except OSError:
        return False


def fail(message: str) -> int:
    """Report a problem to stderr and signal failure."""
    print(f"error: {message}", file=sys.stderr)
    return 1


def main(argv: list[str] | None = None) -> int:
    """Parse flags, write and/or verify the line, then optionally print it."""
    parser = argparse.ArgumentParser(
        description="Write a dying laptop's 1% battery excuse to a file."
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="verify the existing output file without writing anything",
    )
    parser.add_argument(
        "--quiet",
        action="store_true",
        help="suppress printing the line to stdout",
    )
    args = parser.parse_args(argv)

    target = output_path()

    if not args.check:
        emit(target)

    if not audit(target):
        return fail("output file does not match the one-liner byte-for-byte")

    if not args.quiet:
        print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
