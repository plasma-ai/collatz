"""Reproduce exploratory full-price diagnostics; no Haar bound is certified.

Run from the repository root with --probe NAME. Output stays in output/.
Each process sets numerical libraries to one thread. Use an external memory
ceiling for larger probes. Dependencies run first, only when their output
is missing; --fresh repeats them. Finite cached output proves nothing.
"""

from __future__ import annotations

import argparse
import runpy
import sys
from pathlib import Path

PROBES = (
    'arithmetic_tests',
    'stencil_grams',
    'augmented_stencils',
    'harmonic_weights',
    'harmonic_returns',
    'normalizer_residues',
    'log_coboundaries',
    'transfer_overlap',
    'invariant_returns',
    'conditional_prices',
    'conditional_return_balance',
)
DEPENDENCIES = {
    'harmonic_returns': ['harmonic_weights'],
    'conditional_prices': ['invariant_returns'],
    'conditional_return_balance': ['invariant_returns'],
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--probe', choices=PROBES, required=True)
    parser.add_argument('--fresh', action='store_true')
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    sys.path.insert(0, str(here / 'util'))

    def run(name):
        for dependency in DEPENDENCIES.get(name, []):
            if args.fresh or not (here / 'output' / (dependency + '.json')).exists():
                run(dependency)
        runpy.run_path(str(here / 'util' / (name + '.py')), run_name='__main__')

    run(args.probe)


if __name__ == '__main__':
    main()
