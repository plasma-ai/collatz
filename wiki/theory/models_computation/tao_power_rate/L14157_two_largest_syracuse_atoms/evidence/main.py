"""Certify the finite inequalities for the two largest Syracuse atoms.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14157_two_largest_syracuse_atoms/evidence/main.py
Allow one minute. Both modes run both certificates in full. The tables use
integers with rational bounds, first through depth 9 with gaps at most 48,
then through depth 11 with downward rounding. The tree cutoffs are excess
33 and 34. The induction and its reduction to these tests are on the proof
page. Only the repository tools and the standard library are required.
"""

from __future__ import annotations

from util import binary, truncated

from tools import Checker, evidence_parser


def main() -> int:
    """Run both finite proofs, including when called with --quick."""
    evidence_parser(__doc__ or 'Check the two largest Syracuse atoms.').parse_args()
    chk = Checker()
    truncated.verify(chk)
    binary.verify(chk)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
