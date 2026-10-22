"""Exact author evidence for L908's fixed-endpoint inverse transfer.

Use uv run --no-sync python and this repository-relative path. Default
and --quick agree. Integer and rational checks compare independent
literal and inverse constructions; seconds, no output files. The
universal transfer rests on the proof, not a finite spectral estimate.
"""

from __future__ import annotations

from pathlib import Path
from runpy import run_path

from tools import Checker, evidence_parser


def main() -> int:
    """Recompute the original-weight endpoint and inverse path controls."""
    evidence_parser(__doc__).parse_args()
    wiki = Path(__file__).resolve().parents[4]
    helper = (wiki / 'research/spine_potential/no_nontrivial_t_cycles_l526'
              / 'routes/balanced_phase_exclusion/evidence/util/compact_phase_checks.py')
    functions = run_path(str(helper))
    checks = Checker()
    for label, passed in functions['inverse_transfer_checks']().items():
        checks.check(label, passed)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
