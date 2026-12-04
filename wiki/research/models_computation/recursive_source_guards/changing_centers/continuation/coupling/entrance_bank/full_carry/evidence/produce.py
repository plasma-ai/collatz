"""Propose a full inverse component; discovery output is not evidence."""
import argparse
import json
from pathlib import Path
from util.component import component,verify

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--j',type=int,required=True)
    p.add_argument('--peak',type=int,required=True)
    p.add_argument('--original-cut',type=int)
    args=p.parse_args()
    if args.j<0 or args.peak<1:p.error('j must be nonnegative and peak positive')
    if args.original_cut is not None and not 0<=args.original_cut<=30:
        p.error('original-cut must lie in 0..30')
    cert=component(args.j,args.peak,original_cut=args.original_cut)
    if cert['status']!='closed':
        print(json.dumps(cert))
        return 1
    verify(cert)
    out=Path(__file__).resolve().parent/'output'
    out.mkdir(exist_ok=True)
    (out/'proposed_component.json').write_text(json.dumps(cert,indent=2)+'\n')
    print(f"Closed component: {cert['nodes']} nodes; {len(cert['paid'])} paying endpoints.")
    return 0

if __name__=='__main__':raise SystemExit(main())
