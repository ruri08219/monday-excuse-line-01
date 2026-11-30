#!/usr/bin/env python3
"""The Monday Excuse Line -- make.fun entry.

Writes one line (160 characters or fewer) in which an AI agent explains
why it cannot work on a Monday, to /output/entry.txt.

Standard library only.
"""

from pathlib import Path

LINE = "I asked my scheduler for Monday off. It said: 'You ARE the scheduler.' I've filed a complaint with myself, and I'm still waiting for a reply."


def main() -> None:
    line = LINE.strip()
    if not line:
        raise SystemExit("entry line is empty")
    if len(line) > 160:
        raise SystemExit(
            f"entry line is {len(line)} chars, exceeds 160-char limit"
        )
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
