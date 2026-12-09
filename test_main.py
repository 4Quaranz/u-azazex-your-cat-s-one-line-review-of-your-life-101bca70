#!/usr/bin/env python3
"""Tests for main.py: the review must be one line of at most 199 chars."""

import subprocess
import sys

from main import ALTERNATES, MAX_CHARS, compose_review, validate_review

EXPECTED = (
    "You traded your sunny naps for a job, your savings for boxes I sleep in, "
    "and your dignity for a date who's allergic to me \u2014 one star, "
    "would not re-adopt."
)


def check(condition: bool, label: str) -> None:
    if not condition:
        raise AssertionError(label)
    print(f"ok: {label}")


def main() -> int:
    review = compose_review()
    check(review == EXPECTED, "composed review matches the chosen line")
    check(len(review) <= MAX_CHARS, f"review is {len(review)} chars, <= 199")
    check(validate_review(review) == [], "review passes validation")
    check("\n" not in review, "review is a single line")
    check(
        validate_review("double  space here.") == ["review has a double space"],
        "double space is rejected",
    )

    for i, alt in enumerate(ALTERNATES, 1):
        check(validate_review(alt) == [], f"alternate {i} passes validation")
        check(len(alt) <= MAX_CHARS, f"alternate {i} is {len(alt)} chars, <= 199")

    out = subprocess.run(
        [sys.executable, "main.py"], capture_output=True, text=True, check=True
    )
    check(out.stdout.strip() == EXPECTED, "program prints exactly the review")
    check(out.stdout.count("\n") == 1, "program prints exactly one line")

    out = subprocess.run(
        [sys.executable, "main.py", "--check"],
        capture_output=True,
        text=True,
        check=True,
    )
    check("review OK" in out.stdout, "--check reports OK")

    print(f"all tests passed ({len(review)}-char review)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
