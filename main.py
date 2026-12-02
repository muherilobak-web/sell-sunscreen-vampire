# Sell Sunscreen to a Vampire — entry for the make.fun bounty
# "Sell Sunscreen to a Vampire" (u-azazex-sell-sunscreen-to-a-vampire-77171bae).
#
# What this program does: it writes a single sales pitch line, aimed at a
# vampire, into output/entry.txt. The line leans on the joke that being
# immortal does not make you fireproof, then flips the sun from an
# executioner into an ordinary daily commute once sunscreen is on. The
# program writes its line to the grader's output directory, named by the
# MAKEFUN_OUTPUT_DIR environment variable, falling back to a local output
# folder beside this file when run by hand without that variable set.
# It creates the output folder if it is missing, writes exactly one
# line with no trailing newline, and exits quietly. It never removes
# the output folder itself.

import os

LINE = (
    "Immortal doesn't mean inflammable, vampire. One bottle of SPF 100 "
    "sunscreen and the sun stops being your executioner \u2014 it becomes "
    "your commute."
)

MAX_LENGTH = 199


def main():
    # Keep the pitch inside the bounty limit and free of stray whitespace.
    line = LINE.strip()
    if not 1 <= len(line) <= MAX_LENGTH:
        raise ValueError("pitch line must be 1-199 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
