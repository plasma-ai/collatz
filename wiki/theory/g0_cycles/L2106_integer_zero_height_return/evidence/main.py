"""Check finite integer-return instances and the discrete zero-height invariant."""

from pathlib import Path
from runpy import run_path

from tools import evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    helper = Path(__file__).resolve().parents[4] / 'research/g0_cycles/coupled_height_excursions/evidence/util/checks.py'
    return run_path(str(helper))['run_checks'](['L2106'])


if __name__ == '__main__':
    raise SystemExit(main())
