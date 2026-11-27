"""Replay finite saturated quadratic and selected normal-order certificates.

Command: uv run --no-sync python wiki/theory/g1_tower/L12571_saturated_update_certificates/evidence/main.py
Uses Python integers/Fraction and python-flint exact rank/HNF; one thread.
The full finite domain is the one declared in the owning proof. Both default
and --quick check it all. Expected runtime under two minutes. Weighted prices,
full contact, all integer lifts, factor-fiber saturation, tangent failure and
fixed-pool exhaustion are checked; floating displays and search optimality are
not premises. No asymptotic H1 estimate is inferred. Checks survive python -O.
"""
from __future__ import annotations

from flint import ctx
from util import rows, updates
from util.arithmetic import CHECK

from tools import evidence_parser


def main():
    evidence_parser(__doc__).parse_args()
    ctx.threads = 1
    rows.replay_basis()
    rows.replay_products()
    updates.main()
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
