"""Exact window-selector, source and arithmetic-control evidence.

Finite domain: seven lacunary parameter tuples; twelve reduced binary bases
and three enlarged-alphabet bases; field words of degrees 2 through 7;
four unchanged complete originals of 59 or 60 pairs and one periodic
56-pair original; saved carry and affine certificates at widths 8,16,32,48;
the primitive evaluated-independence counterexample, persistent carry,
constant-weight obstructions, same-constant controls and native cycles.
Both modes run the complete domain. Expected runtime: under one minute.

Required inputs are the repository assets. Integer/Fraction arithmetic,
python-flint, SymPy and the adjacent arithmetic source decoder are used.
No cached verdict or floating point decision is accepted. These finite
checks do not prove the open uniform selector or full positive exit bound.

Run from the repository root:
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/windows/main.py
"""
from pathlib import Path
import importlib
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
sys.path.insert(0, str(HERE.parent / 'arithmetic' / 'util'))


def main():
    evidence_parser(__doc__).parse_args()
    sys.set_int_max_str_digits(0)
    checker = Checker(quiet=True)
    common = importlib.import_module('common')
    common.CHECKER = checker
    mixed = importlib.import_module('mixed')
    mixed.CHECKER = checker
    for name in ('selector_checks', 'relative_checks', 'field_checks',
                 'detector_checks', 'source_replay'):
        importlib.import_module(name)
    print('Scope: finite certificates and original-source replay; L8078 remains open.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
