#!/usr/bin/env python3
"""The Router's Alibi — writes one funny line, the WiFi router's excuse
for dropping the connection at the worst possible moment, to
/output/entry.txt. Deterministic, stdlib only, no network.
The line stays under the 140-character gate with room to spare."""

import os
import sys

ENTRY = "I dropped you at 99% because I got scared of commitment \u2014 it\u2019s not you, it\u2019s my firmware."


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 140):
        print(f"entry is {len(text)} chars, must be 1-140", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is whitespace only", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
