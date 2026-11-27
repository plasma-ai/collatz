"""Finite author evidence for coupled suffix selection.

Run from the repository root:
  uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/coupled_suffix_selection/main.py

Complete scopes: the two repaired lift panels on three fixed packet sources,
and every canonical 2<R<=10^6 for the first-merger comparison. Arithmetic
is exact; precision and trajectory cap exhaustion raise. Expected runtime
about three minutes. The default is the full check, with no output files.
These finite checks do not prove pointwise or universal packet acquisition.
"""
from pathlib import Path
import importlib.util
from tools import Checker,evidence_parser

HERE=Path(__file__).resolve().parent

def load(name):
    spec=importlib.util.spec_from_file_location('coupled_'+name,HERE/'util'/f'{name}.py')
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def main():
    evidence_parser(__doc__,quick=False).parse_args()
    ck=Checker()
    p=load('pointwise')
    for name,j,a,b,n in [('base',p.JSTAR,3000,200,37652),
                         ('shift256',p.JSTAR+2**256,3000,200,37652),
                         ('shift1160',p.JSTAR+2**1160,1000,3,2267)]:
        row=p.run(j,a,b)
        ck.check('complete_lift_panel_'+name,not row['A']['payers'] and
                 not row['B']['payers'] and row['B']['cases']==n)
        print(name, 'first valuation ceiling',row['B']['Ustar'],
              'maximum depths',row['A']['max_depth'],row['B']['max_depth'],flush=True)
    data=load('merger_descent').run()
    counts=data['counts']
    ck.check('finite_merger_comparison',counts==dict(canonical_ranks=333333,
          strictly_before=110356,at_descent=147304,after_descent=75673,
          cut_zero=67637,positive_cut_before=42719))
    ck.check('literal_early_example',any(r['R']==16 and r['Q']==8 and
             r['s']==6 and r['t']==5 and r['meeting']==20 and
             r['first_descent']==7 for r in data['examples']))
    return ck.finish()

if __name__=='__main__':
    raise SystemExit(main())
