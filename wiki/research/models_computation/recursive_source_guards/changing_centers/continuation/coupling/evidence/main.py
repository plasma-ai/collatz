"""Exact evidence for scoped affine coupling and native payment results.

From the repository root: uv run --no-sync python <this path>.
Uses exact Python integers and fractions, compact retained witnesses and two
reconstructed inverse-cut encodings. Expected runtime: a few minutes. No
unseeded randomness, scratch inputs, paper files, Lean or independent-review claim.
The qualitative Haar proof and all-depth cut extension remain prose arguments;
these checks do not establish payment for every original or any block exclusion.
"""
from tools import evidence_parser

from util import blocks, certificates, cut, digits, forward, recurrence
from util.common import CHECKER


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    forward.main()
    recurrence.main()
    cut.main()
    blocks.main()
    certificates.main()
    digits.main()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
