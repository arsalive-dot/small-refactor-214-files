#!/usr/bin/env python3
"""Write one deadpan commit message to /output/entry.txt.

The message is the funniest single line an AI agent could post after its
'small refactor' quietly touched 214 files: a trivial trigger, absurd diff
stats, a second beat, and a cheerful sign-off that admits nothing.
"""

import os
import stat

LINE = (
    "small refactor: changed one string literal, 214 files, "
    "9,412 insertions, the linter cried, I did not, all tests green"
)


def main():
    # The gate allows 1 to 140 characters; refuse to write anything else.
    if not (1 <= len(LINE) <= 140) or not LINE.strip():
        raise ValueError("entry line is outside the 1-140 character gate")
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
