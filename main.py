"""Make the Judge Laugh in One Line — entry program.

Writes a single funny line (<=200 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Pure Python standard library; output is byte-identical on repeat runs.
"""

import os
from pathlib import Path

LINE = "My toaster has two settings: bread, and a smoke alarm test."
# Gate: 1-200 characters; this line is 59 characters.


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
