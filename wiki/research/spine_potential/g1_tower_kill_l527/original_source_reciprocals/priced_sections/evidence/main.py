"""Regenerate full finite original-source section and Hankel evidence.

All arithmetic deciding verdicts is exact. Ten isolated probes check the
specified finite families, complete polynomial content, source values,
full norm minimization, defect faces, and literal parity prefixes. They do
not prove a cofinal H1 supplier. See the owning evidence page for coverage.
"""
from pathlib import Path
import json
import subprocess
import sys
from tools import Checker, evidence_parser

HERE=Path(__file__).resolve().parent
NAMES=['contact_projective_section', 'homogeneous_quadratic', 'quadratic_transport_section', 'matched_jet_hankel', 'positive_hankel', 'positive_hankel_growth', 'positive_sturm', 'positive_hankel_dyadic', 'positive_hankel_face', 'positive_hankel_prefix']

def main():
    args=evidence_parser(__doc__).parse_args()
    if args.quick:
        print('--quick retains the full finite suite; no reduced mathematical verdict.')
    out=HERE/'output';out.mkdir(exist_ok=True)
    checker=Checker()
    receipts=[]
    flags=['-O'] if sys.flags.optimize else []
    for name in NAMES:
        result=subprocess.run([sys.executable,*flags,str(HERE/'util'/(name+'.py'))],
                              capture_output=True,text=True,check=False)
        (out/(name+'.txt')).write_text(result.stdout+result.stderr)
        okay=result.returncode==0
        if not checker.check(name+' exact obligations',okay,result.stdout[-2000:]+result.stderr[-2000:]):
            return checker.finish()
        data=json.loads((out/(name+'.json')).read_text())
        count=data['checks']
        checker.check(name+' ran nonempty checks',isinstance(count,int) and count>0)
        receipts.append(dict(name=name,checks=count))
        print(name+': '+str(count)+' explicit internal checks',flush=True)
    (out/'summary.json').write_text(json.dumps(receipts,indent=2)+'\n')
    return checker.finish()

if __name__=='__main__':
    raise SystemExit(main())
