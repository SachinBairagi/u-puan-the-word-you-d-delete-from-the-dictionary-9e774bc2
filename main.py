"""Write the one word to erase from the dictionary to the output file.

The entry is a single word, written to ``entry.txt`` inside the output
directory the harness provides (``MAKEFUN_OUTPUT_DIR``, ``/output`` by
default). Nothing else is written: no explanation, no punctuation, no
extra text. The program is deterministic: same word, same bytes, every
run. Standard library only, no network, no randomness, no wall clock.
"""

import os
import sys

# The word to delete: the only word for throwing someone out of a window.
# Erase it and the act loses its name, which is the joke in one word.
WORD = "defenestration"


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")

    # The gate allows 1 to 77 characters of non-blank UTF-8 text, and the
    # entry must be exactly one correctly spelled word, so refuse to write
    # anything that is not a single plain word.
    if not WORD or len(WORD) > 77 or not WORD.isalpha():
        return 1

    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(WORD + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
