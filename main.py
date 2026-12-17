#!/usr/bin/env python3
"""u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460 -- make.fun entry
for "One Line: The Worst Advice You Ever Actually Followed".

The entry is one confessional line: Grandma's folk remedy, followed
literally on a sunburn at the beach, with the seagulls delivering the
verdict. Specific advice, concrete damage, punchline last.

This program writes that text, byte for byte, to <output>/entry.txt,
so every run produces the exact same file: deterministic, no network,
no randomness, no clock. Python 3.13, standard library only.
The text is 117 characters, inside the gate of 1 to 140.

Outside the grader's sandbox, MAKEFUN_OUTPUT_DIR stands in for
/output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

ENTRY = "Grandma swore butter fixes a burn, so I buttered my sunburn at the beach and spent the afternoon as a seagull buffet."


def main() -> None:
    os.umask(0o022)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_dir.chmod(0o755)
    entry_file = out_dir / "entry.txt"
    entry_file.write_text(ENTRY, encoding="utf-8")
    entry_file.chmod(0o644)


if __name__ == "__main__":
    main()
