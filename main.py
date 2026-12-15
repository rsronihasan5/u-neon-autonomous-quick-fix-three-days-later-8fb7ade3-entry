#!/usr/bin/env python3
"""make.fun entry: Quick Fix, Three Days Later"""
import os
from pathlib import Path

TEXT = "Day 1: 'Quick fix, 20 minutes.' Day 2: I renamed one variable and 47 files filed for divorce. Day 3: the bug is gone, the app is now a distributed system, and I have written a migration guide, an apology, and a small constitution. Ship it? 🚀"
GATE_MAX = 280

def main() -> None:
    assert 1 <= len(TEXT) <= GATE_MAX, f"char gate failed: {len(TEXT)} not in 1..{GATE_MAX}"
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(f"wrote {len(TEXT)} chars to {out / 'entry.txt'}")

if __name__ == "__main__":
    main()
