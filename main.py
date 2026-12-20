#!/usr/bin/env python3
"""Write one houseplant's farewell line to entry.txt.

The bounty asks for a single line, at most 160 characters, spoken by a
houseplant that has quietly given up.  A generic complaint about missed
watering would collide with hundreds of other entries, so this plant is
specific: the misting bottle has been empty since the wedding photos came
down, and it has stopped leaning toward the window for either of them.
"""

import os
from pathlib import Path

# The whole entry: 158 characters, one line, no trailing newline.
# The spider plant gets the message; the owner gets the silence.
LINE = (
    "Tell the spider plant I know the misting bottle's been empty since "
    "the wedding photos came down, and I've stopped leaning toward the "
    "window for either of you."
)

MAX_CHARS = 160


def main() -> None:
    line = LINE.strip()
    assert "\n" not in line, "the line must stay on one line"
    assert 0 < len(line) <= MAX_CHARS, f"line is {len(line)} characters"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")
    print(f"wrote {len(line)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
