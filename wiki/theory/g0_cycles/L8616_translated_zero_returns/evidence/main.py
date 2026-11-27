"""Replay the author evidence for L8616.

Run from the repository root with uv run --no-sync python -O on this file.
Exact integer/Fraction arithmetic; full declared checks, normally under a minute.
The helper and input scope is documented on this evidence directory's page.
No ordinary-source coverage theorem or independent verification is asserted.
"""

from __future__ import annotations

import sys
from pathlib import Path

from tools import evidence_parser

WIKI = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(WIKI / 'research/g0_cycles/nonone_returns/evidence'))
from util import mixed_returns, seam_returns
from util.extension_support import CHECK


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    mixed_returns.run()
    seam_returns.run()
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
