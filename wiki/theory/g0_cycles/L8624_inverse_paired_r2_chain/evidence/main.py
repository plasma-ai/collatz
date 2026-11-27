"""Replay exact paired crossing-seed witnesses and inverse reductions.

Run from the repository root with uv run --no-sync python -O on this file.
The optional --extended census exhausts four million terminal-gap components
and all crossing seeds through debt 18; it normally takes several minutes.
"""

from __future__ import annotations

import sys
from pathlib import Path

from tools import Checker, evidence_parser

WIKI = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(WIKI / 'research/g0_cycles/nonone_returns/evidence'))


def main() -> int:
    """Return the shared checker's status for the selected exact domain."""
    from util import seed_checks

    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--extended', action='store_true')
    args = parser.parse_args()
    check = Checker(quiet=True)
    seed_checks.run(check, exhaustive=args.extended)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
