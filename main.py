"""One-Star Earth: An Alien's Verdict.

Writes a single two-sentence, one-star review of planet Earth, as filed
by a disappointed alien tourist, to ``entry.txt`` in the output directory
named by the ``MAKEFUN_OUTPUT_DIR`` environment variable.

Python 3.13, standard library only. Deterministic: the same bytes on
every run.
"""

import os
from pathlib import Path

ENTRY = (
    "The complimentary breakfast was a lukewarm bean slurry beside a "
    "machine that shrieked every time the bread was done, and the front "
    "desk insisted this was normal. "
    "One star; I have slept in asteroid mining barracks with better "
    "housekeeping."
)


def main() -> None:
    # Gate self-check: the sealed scorer requires UTF-8 text of 1 to 250
    # characters, not only white space, in at most two sentences.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 250, f"entry is {len(text)} characters"
    assert text.count(".") <= 2, "entry must be at most two sentences"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
