"""Optional insertion-language search; a stopped search proves no exclusion."""
import argparse
import json
from pathlib import Path
from util import intercalation

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--j',default='fixed')
    p.add_argument('--odd',type=int,default=12)
    p.add_argument('--even',type=int,default=6)
    p.add_argument('--maxstates',type=int,default=150000)
    p.add_argument('--outdir',type=Path,default=Path(__file__).resolve().parent/'output')
    a=p.parse_args()
    if min(a.odd,a.even)<0 or a.maxstates<1:
        p.error('counts must be nonnegative and maxstates positive')
    j=intercalation.f['j'] if a.j=='fixed' else int(a.j)
    if j<0:
        p.error('j must be nonnegative')
    result=intercalation.search(j,a.odd,a.even,a.maxstates)
    a.outdir.mkdir(parents=True,exist_ok=True)
    (a.outdir/'intercalation.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='levels'},indent=2))
    return 0 if result['complete'] or result['hit'] is not None else 2

if __name__=='__main__':
    raise SystemExit(main())
