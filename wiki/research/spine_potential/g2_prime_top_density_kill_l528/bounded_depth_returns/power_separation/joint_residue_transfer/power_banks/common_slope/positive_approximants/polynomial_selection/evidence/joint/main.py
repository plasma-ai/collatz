"""Finite exact joint interpolation checks, full deterministic replay.

Run: uv run --no-sync python at this path from the repository root.
Uses the existing positive_pairs.json fixtures and integer/Fraction arithmetic
with python-flint. Expected runtime: several minutes, one CPU. No quick subset.
Checks saturated kernels, exact evaluations, source congruences, finite trees,
shared-prefix valuations and Newton image indices. No infinite exclusion,
optimal coefficient bound or independent verification is claimed.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from util import joint_checks

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    try:
        result = joint_checks.main()
        checker.check('joint interpolation and literal controls', True, str(result))
    except (Exception, SystemExit) as error:
        checker.check(
            'joint interpolation and literal controls',
            False,
            f'{type(error).__name__}: {error}',
        )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
