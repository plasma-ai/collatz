"""Check regular invariants, separator witnesses, exact balances and failed ranks.

Run: uv run --no-sync python wiki/research/models_computation/automatic_order_compatibility/invariants_and_budgets/evidence/main.py
Full and --quick cover the same obligations. Python integers and fractions,
plus three exact linear-integer Z3 infeasibility checks; normally under one
minute. The proofs supply infinite reductions. Solver infeasibility is author
recorded and has no separately checked proof object. No global descent follows.
"""
import json
import subprocess
import sys
from pathlib import Path
from tools import Checker, evidence_parser
HERE=Path(__file__).resolve().parent

def main():
    evidence_parser(__doc__).parse_args()
    output=HERE/'output';output.mkdir(exist_ok=True)
    checker=Checker()
    tasks=[('structural_replay.py',[]),('level_witnesses.py',[]),('dense_replay.py',[])]
    for name,args in tasks:
        result=subprocess.run([sys.executable,str(HERE/'util'/name),*args],capture_output=True,text=True,timeout=120)
        checker.check(name,result.returncode==0,result.stderr[-2000:] or result.stdout[-500:])
    for name,extra in [('weighted_core',[]),('weighted_zero',['--zero-costs']),('weighted_zero_41',['--zero-costs','--anchor','41','--pay-anchor'])]:
        dest=output/(name+'.json')
        result=subprocess.run([sys.executable,str(HERE/'util/weighted_search.py'),'--sources',str(HERE/'assets'/(name+'_sources.json')),'--output',str(dest),*extra],capture_output=True,text=True,timeout=90)
        ok=result.returncode==0 and dest.exists() and json.loads(dest.read_text())[0]['verdict']=='unsat'
        checker.check(name,ok,result.stderr[-2000:] or result.stdout[-500:])
    return checker.finish()

if __name__=='__main__':
    raise SystemExit(main())
