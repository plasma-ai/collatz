"""Optional discovery searches; outputs are proposals, not certificates.

Use a fixture mode to reproduce its declared finite search, or 'beam' for the
ordered support calibration. A full fixture sweep can take several minutes.
The evidence entry point independently replays accepted asset parameters.
"""

import argparse
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
import coupled
import residue_prices


def main():
    parser = argparse.ArgumentParser(__doc__)
    parser.add_argument(
        'mode', choices=['fixtures', 'early', 'completed', 'completed_early', 'beam']
    )
    parser.add_argument('--signed', action='store_true')
    args = parser.parse_args()
    if args.mode == 'beam':
        result = residue_prices.beam(32, 31, args.signed)
        coupled.write(f'beam_{int(args.signed)}', result)
    else:
        coupled.write(args.mode, coupled.coupled_checks(args.mode))


if __name__ == '__main__':
    main()
