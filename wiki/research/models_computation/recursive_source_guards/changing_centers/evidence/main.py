"""Finite first tests for pointwise unblocking, with complete native controls."""
import json
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser

CHECKER=Checker(quiet=True)


def block_time(y,cap):
    z,h=(y-10)%(1 << cap),9
    for t in range(cap):
        if z&1:
            h*=3
            z=(3*z+1)//2
        else:
            h-=1 << t
            z//=2
        if h<=0:
            return t+1
    return None


def sweep(r):
    mod=1 << r['cap']
    y,factor=pow(3,r['a0'],mod),pow(3,r['da'],mod)
    histogram={}
    failures=[]
    bound_failures=[]
    maximum=0
    first_max=None
    for j in range(r['count']):
        a=r['a0']+r['da']*j
        b=block_time(y,r['cap'])
        if b is None:
            failures.append((j,a))
        else:
            histogram[b]=histogram.get(b,0)+1
            if 2**b>a**32:
                bound_failures.append((j,a,b))
            if b>maximum:
                maximum,first_max=b,a
        y=y*factor%mod
    CHECKER.check(r['label']+' all cross within cap', not failures)
    CHECKER.check(r['label']+' candidate bound on finite domain',not bound_failures)
    CHECKER.check(r['label']+' complete input accounting',sum(histogram.values())+len(failures)==r['count'])
    CHECKER.check(r['label']+' exact maximum',(maximum,first_max)==(r['max_b'],r['first_max_a']))
    tails={str(t):sum(n for b,n in histogram.items() if b>t)+len(failures) for t in (30,60,120,240,480,960)}
    CHECKER.check(r['label']+' exact tail counts',tails==r['tails'])
    print(f"{r['label']}: {r['count']} inputs, maximum b={maximum} at A={first_max}",flush=True)


def controls():
    cases=((3,-1,1,[1]),(3,-1,5,[5,7,10]),
           (3,-1,17,[17,25,37,55,82,41,61,91,136,68,34]),
           (5,1,1,[1,3,8,4,2]),(5,1,13,[13,33,83,208,104,52,26]),
           (5,1,17,[17,43,108,54,27,68,34]))
    for a,c,start,expected in cases:
        gamma=F(c,a-2)
        x,o,s=start,0,F(0)
        points=[]
        for t in range(len(expected)+1):
            CHECKER.check('control shifted identity',2**t*(x+gamma)==a**o*(start+gamma+gamma*s))
            if t==len(expected):
                break
            points.append(x)
            if x&1:
                o+=1
                x=(a*x+c)//2
            else:
                s+=F(2**t,a**o)
                x//=2
        CHECKER.check('complete positive control cycle',points==expected and x==start)
        lam=F(a**o,2**len(expected))
        if a==3 and start in (5,17):
            CHECKER.check('minus cycle convergent E-sum',s/(1-1/lam)==(4 if start==5 else 16))
        if a==5 and start in (13,17):
            CHECKER.check('five nontrivial cycle multiplier',lam==F(125,128))


def main():
    evidence_parser(__doc__,quick=False).parse_args()
    panels=json.loads((Path(__file__).parent/'assets/panels.json').read_text())
    CHECKER.check('three exact finite domains',[(p['a0'],p['da'],p['count'],p['cap']) for p in panels]==
                  [(6,4,262143,1024),(121033243190,125524238436,65536,2048),(1048578,4,786432,2048)])
    for r in panels:
        sweep(r)
    controls()
    return CHECKER.finish()


if __name__=='__main__':
    raise SystemExit(main())
