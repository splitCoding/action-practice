#!/usr/bin/env python3
"""Terminal D-day counter CLI.

Given a target date (YYYY-MM-DD), prints how many days remain until it,
have passed since it, or whether it's today.

Examples:
    python dday.py 2026-12-25   # D-155 (future date)
    python dday.py 2020-01-01   # D+N  (past date)
    python dday.py 2026-07-23   # D-DAY (today)
"""

import argparse
import sys
from datetime import date, datetime


def parse_date(text):
    """Parse a 'YYYY-MM-DD' string into a date object."""
    return datetime.strptime(text, "%Y-%m-%d").date()


def format_dday(target):
    """Format the day difference between today and `target` as D-N/D+N/D-DAY."""
    diff = (target - date.today()).days
    if diff > 0:
        return f"D-{diff}"
    if diff < 0:
        return f"D+{-diff}"
    return "D-DAY"


def build_parser():
    parser = argparse.ArgumentParser(
        prog="dday.py",
        description="터미널 D-day 카운터",
    )
    parser.add_argument(
        "target_date",
        help="목표 날짜 (형식: YYYY-MM-DD)",
    )
    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    try:
        target = parse_date(args.target_date)
    except ValueError:
        print(
            f"오류: '{args.target_date}'는 올바른 날짜 형식이 아닙니다. YYYY-MM-DD 형식으로 입력하세요. "
            "예: python dday.py 2026-12-25",
            file=sys.stderr,
        )
        return

    print(format_dday(target))


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n중단됨")
        sys.exit(130)
