"""Exact L2452 loop, saving and minimum checks; run from the repository root.

Default and quick have identical scope. Expected runtime: a few seconds.
"""

from __future__ import annotations

from pathlib import Path
from runpy import run_path

from tools import evidence_parser


def main() -> int:
    """Run the shared exact verifier for the unbounded run dictionary."""
    evidence_parser(__doc__).parse_args()
    root = Path(__file__).resolve().parents[5]
    helper = (
        root
        / 'wiki/research/g0_cycles/integral_return_folding/evidence/util/finite_folds.py'
    )
    return run_path(str(helper))['verify']('minimum')


if __name__ == '__main__':
    raise SystemExit(main())
