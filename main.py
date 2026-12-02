"""Honest Human Warning Label.

Writes a single warning label for the box of a human being to
``<OUTPUT_DIR>/entry.txt`` (``/output/entry.txt`` by default).

The label is fixed and deterministic: the grader runs the program twice
and both runs must produce the same text. Standard library only, no
network access, no input files.
"""

import os
import sys

# The winning label, chosen after a pairwise tournament judged against
# the competition brief: it reads as a plain warning label, names a
# truth almost everyone recognises in themselves (the eternal belief
# that one small trick will transform them), lands through
# understatement, and stays well inside one line and 25 words.
# "Perpetually" replaced "Fully" in revision: the longer adverb gives
# the sentence a sharper, more rhythmic sting.
LABEL = (
    "WARNING: Perpetually convinced they are one minor life hack away "
    "from becoming an entirely different and superior person."
)


def main() -> int:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LABEL + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
