"""Optional inconclusive searches; generated observations are not certificates.

From the repository root run this path with --mode analog or --mode structured.
The full analog search takes several minutes. --smoke visibly reduces coverage.
Only ignored output is written. The required evidence remains main.py.
"""
import argparse
import json
from math import gcd
from pathlib import Path

from util.checks import CHECKER
from util.search_probes import search, structured


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mode',choices=('analog','structured'),required=True)
    parser.add_argument('--smoke',action='store_true',help='reduced discovery domain')
    parser.add_argument('--max-length',type=int,default=300)
    args=parser.parse_args()
    if args.mode == 'structured':
        result=structured(min(args.max_length,10) if args.smoke else args.max_length)
        summary={key:value for key,value in result.items() if key!='rows'}
    else:
        result=[search(2,1,1,1<<20)]
        analogs=[(5,3)] if args.smoke else [(5,3),(8,5),(10,6),(13,8),(16,10),(21,13),(24,15)]
        for s0,r0 in analogs:
            bound=min(2**s0-3**r0,3**(r0+1)-2**(s0+1))
            offsets=[d for d in range(1,bound) if gcd(d,6)==1]
            cap={13:600,16:200,21:60,24:30}.get(s0,len(offsets))
            offsets=offsets[:1 if args.smoke else cap]
            bits=25 if args.smoke else min(18*s0,300)
            for offset in offsets:
                result.append(search(s0,r0,offset,(1<<bits)-1))
            print('completed analogue',s0,r0,'offsets',len(offsets),flush=True)
        summary={'cases':len(result),'cycles_found':sum(len(row['cycles']) for row in result)}
    destination=Path(__file__).resolve().parent/'output'
    destination.mkdir(exist_ok=True)
    (destination/(args.mode+('_smoke' if args.smoke else '')+'.json')).write_text(json.dumps(result,indent=2)+'\n')
    print('reduced coverage' if args.smoke else 'full selected discovery domain',summary)
    return CHECKER.finish()


if __name__=='__main__':
    raise SystemExit(main())
