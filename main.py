# SPDX-License-Identifier: MIT
"""Make the Judge Laugh in One Line.

Entry for make.fun's "Make the Judge Laugh in One Line" bounty
(u-email-baru-make-the-judge-laugh-in-one-line-791ccb21, program/v1).

The grader runs `python3 main.py` with no arguments. It prints exactly
one original funny line to stdout and exits 0. The output is a fixed
string, so it is byte-identical on every run.
"""

LINE = (
    "I asked the judge to rule on my one-liner, and he declared a "
    "mistrial \u2014 the jury couldn't stop laughing long enough to deliberate."
)


def main() -> None:
    print(LINE)


if __name__ == "__main__":
    main()
