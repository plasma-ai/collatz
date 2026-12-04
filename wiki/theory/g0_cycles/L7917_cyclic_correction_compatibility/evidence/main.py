"""Exact author evidence for L7917; no open supplier is assumed."""
from pathlib import Path
import sys
from tools import Checker, evidence_parser

ROOT = Path(__file__).resolve().parents[5]
OWNER = ROOT / 'wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence'
sys.path.insert(0, str(OWNER))
from util.cyclic_compatibility import check_cyclic_compatibility
from util.packet_repairs import check_packet_repairs

def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    for label, name in [('cyclic_compatibility', 'check_cyclic_compatibility'), ('packet_repairs', 'check_packet_repairs')]:
        try:
            globals()[name]()
        except Exception as exc:
            checker.check(label, False, f'{type(exc).__name__}: {exc}')
        else:
            checker.check(label, True)
    return checker.finish()

if __name__ == '__main__':
    raise SystemExit(main())
