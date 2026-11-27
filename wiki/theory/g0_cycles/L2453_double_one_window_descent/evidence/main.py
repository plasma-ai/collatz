"""Exact L2453 rows, exits and minimum checks; run from the repository root.

Default and quick have identical scope. Expected runtime: a few seconds.
"""

from __future__ import annotations

from pathlib import Path
from runpy import run_path

from tools import evidence_parser


def main() -> int:
    """Run the complete double-O dictionary certificate."""
    evidence_parser(__doc__).parse_args()
    helper = Path(__file__).resolve().parents[5] / (
        'wiki/research/g0_cycles/integral_return_folding/evidence/util/context_folds.py'
    )
    return run_path(str(helper))['verify']('pooq')


if __name__ == '__main__':
    raise SystemExit(main())
