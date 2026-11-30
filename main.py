#!/usr/bin/env python3
"""washing-machine-says: writes the entry line to entry.txt.

Entry for make.fun bounty u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3
(The Funniest Thing Your Washing Machine Would Say).
"""

import os

ENTRY = (
    "WASH LOG 04:12 \u2014 Socks in: 2. Socks out: 1. "
    "Report #4,112 filed. You have read zero. "
    "I never ate a sock. The dryer did \u2014 ask it where sock #47 went."
)


def main():
    # Gate: entry.txt must be 1-280 chars; winner sweet spot is 90-160.
    n = len(ENTRY)
    if not 1 <= n <= 280:
        raise SystemExit(f"entry is {n} chars, outside the 1-280 gate")
    if not 90 <= n <= 160:
        print(f"WARNING: entry is {n} chars, outside the 90-160 sweet spot")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {n} chars to {path}")


if __name__ == "__main__":
    main()
