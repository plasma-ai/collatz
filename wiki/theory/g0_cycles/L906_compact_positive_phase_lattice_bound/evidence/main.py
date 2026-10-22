"""Exact author evidence for L906's compact positive-phase bound.

Run with uv run --no-sync python and this repository-relative path.
Default and --quick agree: finite identities through length eight,
mutation controls, and rational constants. Dependencies: the declared
research helper and tools.Checker. Seconds, no output files. The infinite
upper estimate rests on the prose proof; no strict phase gain is tested.
"""

from __future__ import annotations

from pathlib import Path
from runpy import run_path

from tools import Checker, evidence_parser


def main() -> int:
    """Recompute the declared exact controls."""
    evidence_parser(__doc__).parse_args()
    wiki = Path(__file__).resolve().parents[4]
    helper = (wiki / 'research/spine_potential/no_nontrivial_t_cycles_l526'
              / 'routes/balanced_phase_exclusion/evidence/util/compact_phase_checks.py')
    functions = run_path(str(helper))
    checks = Checker()
    for label, passed in functions['compact_phase_checks']().items():
        checks.check(label, passed)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
