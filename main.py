#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins.

Writes the single sharpest ETH call for the next trading day (Dec 10, 2026)
to /output/entry.txt, deterministically. Python stdlib only, no network,
no randomness, no time dependence: the same bytes on every run.

Call (131 chars, 2 sentences): direction + one catalyst + exact invalidation.
"""
import os
from pathlib import Path

CALL = (
    "ETH falls to $1,380 on Dec 10 as the Fed's 25bp hike to 4.25% lands "
    "with hawkish 2027 dots. Wrong on a daily close above $1,467.20."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(CALL, encoding="utf-8")
    print(f"wrote {len(CALL)} chars to {out_path}")


if __name__ == "__main__":
    main()
