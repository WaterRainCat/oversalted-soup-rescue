#!/usr/bin/env python3
"""Write the oversalted-soup rescue plan to the make.fun output file.

Standard library only. The plan is a single numbered rescue plan in plain
English, kept within the competition limits: at most 120 words and
1-780 characters in the output file.
"""

import os
import sys
from pathlib import Path

PLAN = """1. Ladle out and save 3 cups of salty broth for another diluted soup; do not throw it away.
2. Add 2 cups hot water and 1 cup small-diced carrots, celery, or dry small noodles.
3. Simmer 8-10 minutes, stirring twice, until vegetables or noodles are tender.
4. Stir in 1 tablespoon lemon juice or vinegar and 1 tablespoon butter or olive oil.
5. Taste: if still too salty, swap 1 more cup broth for hot water; if bland, return saved broth by spoonfuls.
6. Serve over unsalted rice or with plain bread; add no extra salt.
Why it works: Dilution lowers salt concentration; acid and fat soften perceived saltiness."""

MAX_CHARS = 780
MAX_WORDS = 120


def validate(text: str) -> None:
    """Raise ValueError if the text breaks any competition limit."""
    if not text.strip():
        raise ValueError("entry is blank")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters; must be 1-{MAX_CHARS}")
    words = len(text.split())
    if words > MAX_WORDS:
        raise ValueError(f"entry is {words} words; must be at most {MAX_WORDS}")
    # The brief asks for clear numbered steps plus one "why it works" line;
    # check that structure so an accidental edit cannot silently break it.
    lines = [line for line in text.splitlines() if line.strip()]
    for number, line in enumerate(lines[:-1], start=1):
        if not line.startswith(f"{number}. "):
            raise ValueError(f"step {number} is not numbered as expected: {line!r}")
    if not lines[-1].startswith("Why it works:"):
        raise ValueError("final line must be the single 'Why it works:' line")


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"

    content = PLAN + "\n"
    validate(content)
    entry_path.write_text(content, encoding="utf-8")

    # Read back and verify exactly what landed on disk.
    written = entry_path.read_text(encoding="utf-8")
    if written != content:
        raise ValueError("read-back does not match the plan that was written")
    validate(written)

    print(f"Wrote {entry_path}: {len(written)} characters, "
          f"{len(written.split())} words")
    return 0


if __name__ == "__main__":
    sys.exit(main())
