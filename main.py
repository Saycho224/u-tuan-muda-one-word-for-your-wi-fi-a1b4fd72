#!/usr/bin/env python3
"""One Word for Your Wi-Fi — write the entry word to the output dir.

The entry is a single word describing my Wi-Fi: snailmail.
It is slow enough that a letter posted across the country
would arrive before the page finishes loading.
"""
import hashlib
import os
import sys
from pathlib import Path

ENTRY = "snailmail"


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    text = source.read_text(encoding="utf-8")
    if text != ENTRY:
        print(f"entry.txt mismatch: {text!r} != {ENTRY!r}", file=sys.stderr)
        return 1
    stripped = text.strip()
    if not 1 <= len(stripped) <= 20 or stripped != text:
        print("entry fails the 1-20 character gate", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    written = target.read_bytes()
    expected = hashlib.sha256(text.encode("utf-8")).digest()
    actual = hashlib.sha256(written).digest()
    if len(written) != len(text.encode("utf-8")) or actual != expected:
        print("output verification failed", file=sys.stderr)
        return 1
    print(f"wrote {target} ({len(written)} bytes, "
          f"sha256={hashlib.sha256(written).hexdigest()})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
