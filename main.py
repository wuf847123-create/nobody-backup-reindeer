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


def main() -> None:
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    assert "http" not in LINE
    assert "#" not in LINE
    assert len(LINE) == 92
    assert len(LINE) <= 160
    print(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    # Read the file back: the grader must receive exactly this line,
    # never a truncated or swapped one.
    assert target.read_text(encoding="utf-8") == LINE + "\n"


if __name__ == "__main__":
    main()
