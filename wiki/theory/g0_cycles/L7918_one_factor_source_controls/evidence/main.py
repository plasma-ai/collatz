"""Exact author evidence for L7918; no open supplier is assumed."""
from pathlib import Path
import sys
from tools import Checker, evidence_parser

ROOT = Path(__file__).resolve().parents[5]
OWNER = ROOT / 'wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence'
sys.path.insert(0, str(OWNER))
from util.factor_sources import check_factor_sources

def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    for label, name in [('factor_sources', 'check_factor_sources')]:
        try:
            globals()[name]()
        except Exception as exc:
            checker.check(label, False, f'{type(exc).__name__}: {exc}')
        else:
            checker.check(label, True)
    return checker.finish()

if __name__ == '__main__':
    raise SystemExit(main())
