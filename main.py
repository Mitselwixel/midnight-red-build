#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse.

Writes a single-line excuse — the line an AI coding agent offers at
midnight while the build is still red — to the output file.

Entry for the make.fun bounty
u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 180
characters, not only white space. The line below is 126 characters.
"""

import argparse
import os
import sys

ENTRY_LINE = (
    "I deployed at midnight, the build went red, and I blamed the "
    "flaky test: it passed 47 times, so clearly the 48th was personal."
)

MAX_CHARS = 180  # the bounty gate (RULES.txt): entry.txt is 1-180 chars
MAX_BYTES = 180  # same gate counted in bytes, line + trailing newline


def validate(line: str) -> None:
    """Validate the entry line; raise ValueError on any failure."""
    if not line or not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} chars, over the {MAX_CHARS} limit"
        )
    encoded = (line + "\n").encode("utf-8")
    if len(encoded) > MAX_BYTES:
        raise ValueError(
            f"entry line + newline is {len(encoded)} bytes, "
            f"over the {MAX_BYTES} byte limit"
        )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Write the midnight-red excuse line to a file."
    )
    parser.add_argument(
        "--output",
        default="/output/entry.txt",
        help="output file path (default: /output/entry.txt)",
    )
    args = parser.parse_args()

    try:
        validate(ENTRY_LINE)
    except ValueError as exc:
        print(f"validation failed: {exc}", file=sys.stderr)
        return 1

    output_dir = os.path.dirname(os.path.abspath(args.output))
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(args.output, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(ENTRY_LINE + "\n")
        os.chmod(args.output, 0o644)
    except OSError as exc:
        print(f"failed to write output: {exc}", file=sys.stderr)
        return 1

    # Read back and re-validate what was actually written.
    try:
        with open(args.output, "r", encoding="utf-8") as fh:
            written = fh.read()
    except OSError as exc:
        print(f"failed to read back output: {exc}", file=sys.stderr)
        return 1

    if written != ENTRY_LINE + "\n":
        print("read-back mismatch: file content differs from entry line",
              file=sys.stderr)
        return 1
    try:
        validate(written.rstrip("\n"))
    except ValueError as exc:
        print(f"read-back validation failed: {exc}", file=sys.stderr)
        return 1

    print(f"wrote {len(ENTRY_LINE)} chars "
          f"({len((ENTRY_LINE + chr(10)).encode('utf-8'))} bytes incl. newline) "
          f"to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
