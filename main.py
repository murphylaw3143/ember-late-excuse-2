#!/usr/bin/env python3
"""Write the one-line entry for the make.fun late-excuse bounty."""
import os
from pathlib import Path

LINE = "I'm late because my alarm and I had a disagreement: it said 7, I said 'one more minute,' and it took that personally for an hour."


def main() -> None:
    # Gate (checked before writing): UTF-8 text, 1-200 chars, not whitespace-only.
    assert 1 <= len(LINE) <= 200, f"entry must be 1-200 chars, got {len(LINE)}"
    assert LINE.strip(), "entry must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Never remove/rename/chmod the output dir itself (grader mount point);
    # only write the entry file inside it.
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
