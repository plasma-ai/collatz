"""Optional floating discovery probes; none certify an infinite supplier.

Use --probe finite_clocks, ancestry_probe, tail_cone, joint_tail or
paid_band_probe. Only ignored output/ receives results. Numerical probes
use installed numpy/scipy and run single threaded. The separate optional
assets/heavy_atoms.cpp source reconstructs the bounded full-Green table.
"""

import argparse
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--probe', required=True,
                        choices=['finite_clocks', 'ancestry_probe', 'tail_cone',
                                 'joint_tail', 'paid_band_probe'])
    args = parser.parse_args()
    (HERE / 'output').mkdir(exist_ok=True)
    return subprocess.call([sys.executable, str(HERE / 'util' / (args.probe + '.py'))])


if __name__ == '__main__':
    sys.exit(main())
