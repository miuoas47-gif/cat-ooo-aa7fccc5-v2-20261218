#!/usr/bin/env python3
import os
from pathlib import Path

LINE = (
    "Auto-reply: My human is on vacation and left me in charge. "
    "I have received your email, sat on it in the sink, and will "
    "respond at 3 a.m. by screaming at the hallway."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
