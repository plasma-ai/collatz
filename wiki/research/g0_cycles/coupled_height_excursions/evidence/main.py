"""Replay all coupled-excursion claims, controls, and the bounded integer-return test."""

from pathlib import Path
from runpy import run_path

from tools import evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    helper = Path(__file__).resolve().parent / 'util/checks.py'
    return run_path(str(helper))['run_checks']()


if __name__ == '__main__':
    raise SystemExit(main())
