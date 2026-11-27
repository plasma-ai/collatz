"""Exact evidence for difference forms, equal-slope digits and positive cones.

Domain: all binary normal-form words through length 15; five complete originals
and their saturated kernels; 1014 short mixed blocks; two-word stress families
k=3,8,16,24,32,48,64,96 and three buffered unpaid originals; four fixed length-64
originals at six Padé orders; all binary initial-one prefixes at r=1..4;
the specified rational recurrence fits at r=5..8; 18 polynomial module bases;
and same-base enlarged-alphabet controls through r=16. Both CLI modes retain
this full domain. The older arithmetic owner supplies exact source construction.

Arithmetic: integers, Fraction, SymPy rational matrices and polynomials. The
entry point reconstructs retained witnesses, checks every stated predicate and
compares mathematical fields with assets. No cached success is a premise.
Runtime: about two minutes, under 2 GiB. Infinite claims require the written
proofs; this evidence gives no all-height cone norm or full occupation bound.

Run from the repository root:
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/selection/main.py
"""
from contextlib import redirect_stdout
import importlib
import io
import json
from pathlib import Path
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/'arithmetic'/'util'))
sys.path.insert(0, str(HERE/'util'))
import mixed


def mathematical(value):
    if isinstance(value, dict):
        return {k: mathematical(v) for k,v in value.items()
                if k not in ('checks', 'seconds', 'log2_per_step')}
    if isinstance(value, list):
        return [mathematical(v) for v in value]
    return value


def main():
    evidence_parser(__doc__).parse_args()
    sys.set_int_max_str_digits(0)
    checker = Checker(quiet=True)
    mixed.CHECKER = checker
    (HERE/'output').mkdir(exist_ok=True)
    held = json.loads((HERE/'assets/witnesses.json').read_text())
    for name in ('minimizers','kernel_transfer','equal_families','family_stress',
                 'positive_cone','cone_exhaust','rational_prefix','cone_module'):
        module = importlib.import_module(name)
        mixed.SEEN.clear()
        mixed.CHECKS = 0
        with redirect_stdout(io.StringIO()):
            (module.run if name == 'minimizers' else module.main)()
        actual = mathematical(json.loads((HERE/'output'/f'{name}.json').read_text()))
        mixed.require(actual == held[name], f'{name}: retained exact mathematical witnesses reconstructed')
        print(f'{name}: exact clauses and retained witnesses passed', flush=True)
    print('Scope: author arithmetic lemmas and finite controls; quantitative cone selection and full positive transport remain open.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
