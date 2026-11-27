"""Regenerate complete-tail and homogeneous parameter certificates.

Default and --quick both run the complete stated finite scope. General
theorems are proved in the linked pages; only their stated finite witnesses
and the bounded-order certificate reductions are decided here.
"""
from pathlib import Path
import json
import os
import subprocess
import sys
from tools import Checker, evidence_parser

HERE=Path(__file__).resolve().parent
NAMES=['tail_reciprocal_pencils', 'polynomial_tail_weights', 'ternary_tail_weights', 'tail_guard_checks', 'parameter_ideal', 'parameter_content_tree', 'parameter_source_roots', 'parameter_joint_lifts', 'parameter_certificate_checks']

def main():
    args=evidence_parser(__doc__).parse_args()
    if args.quick:
        print('--quick retains the full finite certificate scope.')
    print('evidence process pid',os.getpid(),flush=True)
    out=HERE/'output';out.mkdir(exist_ok=True)
    checker=Checker();receipts=[]
    flags=['-O'] if sys.flags.optimize else []
    for name in NAMES:
        result=subprocess.run([sys.executable,*flags,str(HERE/'util'/(name+'.py'))],
                              capture_output=True,text=True,check=False)
        (out/(name+'.txt')).write_text(result.stdout+result.stderr)
        if not checker.check(name+' exact obligations',result.returncode==0,
                             result.stdout[-2000:]+result.stderr[-2000:]):
            return checker.finish()
        data=json.loads((out/(name+'.json')).read_text());count=data['checks']
        checker.check(name+' executed checks',isinstance(count,int) and count>0)
        receipts.append(dict(name=name,checks=count))
        print(name+': '+str(count)+' explicit predicates',flush=True)
    (out/'summary.json').write_text(json.dumps(receipts,indent=2)+'\n')
    return checker.finish()

if __name__=='__main__':
    raise SystemExit(main())
