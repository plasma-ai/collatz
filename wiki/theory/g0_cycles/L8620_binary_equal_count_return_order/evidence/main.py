"""Replay the stated author evidence for L8620.

Run from the repository root with uv run --no-sync python -O on this file.
Integer/Fraction arithmetic, normally under a few minutes. The owning page
states the exact finite scope; no uniform paired-order proof is claimed.
"""

from __future__ import annotations

import sys
from pathlib import Path

from tools import evidence_parser

WIKI = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(WIKI / 'research/g0_cycles/nonone_returns/evidence'))
from util import return_order_checks
from util.order_witnesses import CHECK


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    return_order_checks.witnesses()
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
