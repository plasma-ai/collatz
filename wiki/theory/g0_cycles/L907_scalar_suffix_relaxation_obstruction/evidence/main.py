"""Exact author evidence for L907's scalar suffix relaxation obstruction.

Use uv run --no-sync python and this repository-relative path. Default
and --quick agree. Rational constant certificates and finite controls
use the declared research helper and tools.Checker; seconds, no output
files. The infinite fake-suffix family rests on the written proof.
"""

from __future__ import annotations

from pathlib import Path
from runpy import run_path

from tools import Checker, evidence_parser


def main() -> int:
    """Recompute exact family constants and its finite scope controls."""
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
