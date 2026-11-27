"""Exact evidence for changing-height reconstruction and its scope.

Run from the repository root:
uv run --no-sync python wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/evidence/main.py
"""

from pathlib import Path
from runpy import run_path

from tools import evidence_parser


def main() -> int:
    evidence_parser(__doc__, quick=False).parse_args()
    namespace = run_path(str(Path(__file__).parent / 'util/checks.py'))
    return namespace['run_checks']()


if __name__ == '__main__':
    raise SystemExit(main())
