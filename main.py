"""One backup-reindeer name for the make.fun bounty.

Final pick after cross-review between Muse and GPT-6.3 Astra:
GPT's top candidate (9.8/10) beat Muse's strongest rewrite,
"On Call" (9.7/10), because the name itself is the joke --
"Nobody can replace Rudolph" turns into a job offer the moment
the little reindeer hears it as his own name. It lands on first
read with no explanation, in English and in Chinese gloss alike.
92 characters, one plain-text line, under the 160-character cap.
"""

import os
from pathlib import Path

LINE = (
    'Nobody. Santa said, "Nobody can replace Rudolph." '
    'He ran home yelling, "Mom, I got the job!"'
)


MAX_CHARS = 160
OUTPUT_NAME = "entry.txt"


def check_line(line: str) -> None:
    """Guard the bounty rules: one plain line, capped, no links/tags."""
    assert "\n" not in line, "entry must be a single line"
    assert line == line.strip(), "entry must not have outer whitespace"
    assert "http" not in line, "entry must not contain a URL"
    assert "#" not in line, "entry must not contain a hashtag"
    assert len(line) == 92, f"expected 92 characters, got {len(line)}"
    assert len(line) <= MAX_CHARS, f"entry exceeds {MAX_CHARS} characters"


def main() -> None:
    check_line(LINE)
    print(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / OUTPUT_NAME
    target.write_text(LINE + "\n", encoding="utf-8")
    # Read the file back: the grader must receive exactly this line,
    # never a truncated or swapped one.
    written = target.read_text(encoding="utf-8")
    assert written == LINE + "\n", "written entry does not match LINE"


if __name__ == "__main__":
    main()
