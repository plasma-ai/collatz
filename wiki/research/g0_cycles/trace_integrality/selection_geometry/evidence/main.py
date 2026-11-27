"""Exact evidence for maximum cones, discrete selection and finite controls.

From the repository root run:
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/selection_geometry/evidence/main.py

Default covers all stated finite domains, with exact Python integers and
fractions. Allow ten minutes and four GiB. No quick mode or network input.
The written cone proof is separate; these checks do not prove an ordinary
selector or constitute independent review. Every consumed output is rebuilt.
"""
import json
from pathlib import Path
import subprocess
import sys
from tools import Checker, evidence_parser

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/'util'))
from expectations import project


def main():
    evidence_parser(__doc__,quick=False).parse_args()
    out=HERE/'output';out.mkdir(exist_ok=True)
    expected=json.loads((HERE/'assets/finite_expectations.json').read_text())
    checker=Checker()
    stages=[('census',['heights'],'heights'),('signed_rank',[],'signed_rank'),
            ('near_heights',[],'near_heights'),('sink_repairs',[],'sink_repairs'),
            ('census',['windows'],'windows'),('census',['primes'],'primes'),
            ('census',['near_primes'],'near_primes'),('strata',[],'strata'),
            ('minimum_windows',[],'minimum_windows'),('geometry',[],'geometry'),
            ('least_control',[],'least_control')]
    for module,args,name in stages:
        log=out/(name+'.log')
        with log.open('w') as stream:
            result=subprocess.run([sys.executable,'-O',str(HERE/'util'/(module+'.py')),*args],
                                  stdout=stream,stderr=subprocess.STDOUT,check=False)
        if not checker.check(name+' mathematical checks',result.returncode==0):
            print(log.read_text()[-8000:]);return checker.finish()
        data=json.loads((out/(name+'.json')).read_text())
        if not checker.check(name+' complete finite expectations',project(data)==expected[name]):
            return checker.finish()
        print('Completed',name,flush=True)
    return checker.finish()

if __name__=='__main__':
    raise SystemExit(main())
