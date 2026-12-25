"""One Percent, One Last Line.

Specificity-first selection (see README): a dying phone's farewell to a
named charger, with receipt detail (214 notifications, 3 a.m.
doomscroll, 6:40 alarm) and escalation at the end (the boarding pass
dies with it) rather than a generic "tell my charger I love her" joke.
"""

import os
from pathlib import Path

LINE = (
    "Tell the kitchen-drawer charger I waited through 214 notifications "
    "and your 3 a.m. doomscroll — I'm taking your 6:40 alarm and "
    "boarding pass with me."
)


def main() -> None:
    assert 1 <= len(LINE) <= 159, len(LINE)
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
