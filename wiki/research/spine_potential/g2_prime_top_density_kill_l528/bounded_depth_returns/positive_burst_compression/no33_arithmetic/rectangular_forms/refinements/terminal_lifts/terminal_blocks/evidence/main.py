"""Exact terminal-block, parity, full-price and repair evidence.

Run: uv run --no-sync python <this path>. Dependencies: Python exact integers
and Fractions, single-threaded python-flint, and tools.Checker. No external
assets or private inputs. Default: all 512 terminal words at n=3; fixed words
through n=24; 24 saturation comparisons; corner formula through n=96; Gaussian
weighted examples; the n=48 packet and both repairs; exact content and n=24
dual bounds; formal-system rank checks through n=32; all 3-adic graph rays
at n=32 for two words; exact pair identities at n=4,8; and native cycles.
Expected runtime below five minutes, memory below 4 GiB. --quick selects two
local n=3 words, fixed n=6, eight saturation comparisons, corners n=3,12,
Gaussian n=40, content through n=18, dual n=12 and rank n=4. It retains the
full packet failure/repairs and native controls. No finite check establishes
a cofinal height supplier. Checks remain active under python -O.
"""

from pathlib import Path
import sys
from tools import Checker, evidence_parser

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE / 'util'))
from checks import (
    parity_checks,
    initial_failures,
    saturation_checks,
    formula_checks,
    packet_checks,
    content_checks,
    dual_checks,
    structural_checks,
    native_controls,
    graph_ray_checks,
    pair_checks,
)


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    if args.quick:
        print('Reduced finite coverage: see the entry-point docstring.', flush=True)
    legs = [
        ('terminal parity and exact minors', lambda: parity_checks(args.quick)),
        ('adaptive-support excess counterexamples', initial_failures),
        ('full integral saturation against HNF', lambda: saturation_checks(args.quick)),
        (
            'explicit priced corner and weighted Gaussian formulas',
            lambda: formula_checks(args.quick),
        ),
        ('smallest-support packet failure and adaptive repairs', packet_checks),
        ('complete coordinate-content costs', lambda: content_checks(args.quick)),
        ('exact primal and twisted-dual bounds', lambda: dual_checks(args.quick)),
        (
            'Gaussian defect and formal-system controls',
            lambda: structural_checks(args.quick),
        ),
        ('full primitive 3-adic graph-ray price failures', graph_ray_checks),
        ('exact evaluated-pair tail polynomial', lambda: pair_checks(args.quick)),
        ('native signed and multiplier-five controls', native_controls),
    ]
    for name, run in legs:
        print('Checking ' + name, flush=True)
        try:
            run()
        except Exception as error:
            checker.check(name, False, str(error))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
