"""Check complete-prefix cones, fixed divisors, lattice switches and finite content.
Exact integers/rationals; fixed inputs reconstructed from formulas.
Default and --quick have identical coverage; expected runtime under one minute.
Run from the repository root with uv run --no-sync python on this main.py.
Finite checks do not prove H1 irrationality. Dependencies: tools, python-flint,
and the retained L3987 fast source evaluator. Products are disposable.
"""
import runpy
import sys
from pathlib import Path
from tools import evidence_parser
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/'util'))
from proof_checks import checker

def main():
    evidence_parser(__doc__).parse_args()
    import content_bound
    for n in (4,6,10,18,34):
        content_bound.run_order(n)
    for name in ('exact_attacks','verify_content','backward_cone',
                 'verify_backward_cone','cone_other_words','lattice_dynamics',
                 'bezout_and_controls'):
        runpy.run_path(str(HERE/'util'/f'{name}.py'),run_name='__main__')
    return checker.finish()

if __name__=='__main__':
    raise SystemExit(main())
