#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes exactly one line -- the git commit subject for a Friday 5 PM
production hotfix -- to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback
/output/entry.txt). Stdlib only, fully deterministic.
"""

import os

# The line: names what broke (the Friday 5 PM deploy took checkout down)
# and that it is fixed (revert; checkout is back), in the fewest hard
# words. The humour comes from the hour itself, not a bolted-on pun.
LINE = "fix: revert Friday 5 PM deploy; checkout is back"


def main() -> None:
    # Gate self-check (mirrors the sealed scorer): 1-100 chars, one line.
    assert 1 <= len(LINE) <= 100, f"line is {len(LINE)} chars, gate is 1-100"
    assert "\n" not in LINE and LINE.strip() == LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
