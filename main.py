#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Writes exactly one line (92 chars, within the 1-120 gate) to
$MAKEFUN_OUTPUT_DIR/entry.txt.
"""
import os

EXCUSE = "My neighbour's parrot learned my alarm tone and has been hitting snooze for me since Tuesday."


def main():
    # Gate self-check: exactly one line, 1-120 chars, not only whitespace.
    assert 1 <= len(EXCUSE) <= 120, "excuse must be 1-120 chars"
    assert "\n" not in EXCUSE and EXCUSE.strip(), "excuse must be one non-blank line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
