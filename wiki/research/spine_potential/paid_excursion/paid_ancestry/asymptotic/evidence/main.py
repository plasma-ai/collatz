"""Exact arithmetic-continuation tests, including all retained finite controls.

From the repository root run uv run --no-sync python -O and this path.
Full and --quick have identical coverage. Runtime is under a minute; all
decisions use integer or Fraction arithmetic. No output files are needed.
The adjacent claim proofs, not the finite tests, supply infinite assertions.
"""

from pathlib import Path
import sys

from tools import evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent/'util'))
from suite import run


def main():
    evidence_parser(__doc__).parse_args()
    return run()


if __name__ == '__main__':
    raise SystemExit(main())
