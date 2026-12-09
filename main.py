#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

A program that writes one line, at most 199 characters: the review a cat
would write about its human's life choices, in the cat's own voice.

The career, the hours, the money and the relationships all go through
feline judgment. The line is composed from four judgments -- career,
money, love, verdict -- and validated before it is printed.

Usage:
    python3 main.py            print the review
    python3 main.py --check    validate the review without printing it
    python3 main.py --alternates
                               print the backup reviews, one per line
"""

import argparse
import sys

MAX_CHARS = 199

# The four judgments behind the review.
CAREER = "your sunny naps for a job"
MONEY = "your savings for boxes I sleep in"
LOVE = "your dignity for a date who's allergic to me"
VERDICT = "one star, would not re-adopt"

# Backup reviews, kept in case the first line ever needs a re-roll.
# Every one of them must pass the same validation as the main review.
ALTERNATES = [
    "You work ten hours to buy food I refuse, come home smelling of "
    "other cats, and wonder why I judge you from the top of the fridge.",
    "You sold nine lives of naps for a job that pays in kibble, married "
    "a sneezer, and still ask why I knocked your ambitions off the table.",
    "Your career peaked at petting me, your savings live in boxes I "
    "claimed, and your love life sneezes. One star; the sunbeam stays.",
]


def compose_review() -> str:
    """Build the one-line review from its four judgments."""
    return f"You traded {CAREER}, {MONEY}, and {LOVE} \u2014 {VERDICT}."


def validate_review(line: str) -> list[str]:
    """Return every rule the review breaks, or an empty list when it passes."""
    problems: list[str] = []
    if not line:
        problems.append("review is empty")
    if line != line.strip():
        problems.append("review has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        problems.append("review must be exactly one line")
    if len(line) > MAX_CHARS:
        problems.append(
            f"review is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    if "  " in line:
        problems.append("review has a double space")
    if not line.endswith("."):
        problems.append("review must end with a full stop")
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Print a cat's one-line review of its human."
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="validate the review without printing it",
    )
    parser.add_argument(
        "--alternates",
        action="store_true",
        help="print the backup reviews instead of the main one",
    )
    args = parser.parse_args(argv)

    lines = ALTERNATES if args.alternates else [compose_review()]

    if args.alternates and compose_review() in lines:
        print("invalid review: an alternate repeats the main review",
              file=sys.stderr)
        return 1
    if len(set(lines)) != len(lines):
        print("invalid review: duplicate lines", file=sys.stderr)
        return 1

    for line in lines:
        problems = validate_review(line)
        if problems:
            for problem in problems:
                print(f"invalid review: {problem}", file=sys.stderr)
            return 1

    if args.check:
        print(f"review OK ({len(lines[0])} characters)")
        return 0

    for line in lines:
        print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
