"""Optional exact-rational discovery; output is not an acceptance record.

Examples: produce.py tm 80 50; produce.py burst 170 106.
May take several minutes on the larger instances. main.py instead checks
the retained certificates without simplex or lattice reduction.
"""

# ruff: noqa: E402
from pathlib import Path
import argparse
import sys

HERE = Path(__file__).resolve().parent
(HERE / 'output').mkdir(exist_ok=True)
sys.path.insert(0, str(HERE / 'util'))

from exact_checks import CHECKS
from contact_simplex import run


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('family', choices=('tm', 'burst', 'seed27', 'seed16063'))
    parser.add_argument('N', type=int)
    parser.add_argument('D', type=int)
    args = parser.parse_args()
    if not args.N//2 <= args.D < args.N-1:
        parser.error('the contact solver requires N/2 <= D < N-1')
    run(args.family, args.N, args.D)
    return CHECKS.finish()


if __name__ == '__main__':
    raise SystemExit(main())
