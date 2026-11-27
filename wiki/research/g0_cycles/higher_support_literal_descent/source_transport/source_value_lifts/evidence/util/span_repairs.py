"""First tests of nonformal lifts, formal lifts followed by monotone paths,
coverage scaling, and an exact direction diagnostic. All bounds are explicit.
"""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from math import gcd
import json
import random
import sys
import time

from span_search import cd, phases, canon, ck, search, lines, NAMED

HERE = Path(__file__).resolve().parents[1] / "output"
HERE.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'evidence' / 'util'))
from block_normalform import normalform


def spread(w):
    K, A = len(w), sum(w)
    s = 0
    h = []
    for i, e in enumerate(w):
        h.append(K*s-A*i)
        s += e
    return max(h)-min(h)


def nonformal(name, seq, m=3, b=1, R=6):
    w = sum(seq, ())
    ts = tuple(sorted(set(seq)))
    ck(len(ts) <= 4, 'declared type bound')
    c, D = cd(w, m)
    qs = [F(d, c) for c, d in (cd(t,m) for t in ts)]
    formal = {x[0] for x in lines(tuple(qs),R)}
    mx = max(abs(x) for x in phases(w,m,b))
    seen = set()
    rows = []
    count = 0
    for ds in product(range(-R,R+1),repeat=len(ts)-1):
        dl = (0,)+ds
        dt = dict(zip(ts,dl))
        hs = [dt[t] for t in seq for _ in t]
        v = tuple(w[i]+hs[(i+1)%len(w)]-hs[i] for i in range(len(w)))
        if min(v)<1 or canon(v)==canon(w) or canon(v) in seen:
            continue
        seen.add(canon(v))
        count += 1
        cv, _ = cd(v,m)
        ys = phases(v,m,b)
        rows.append(dict(word=v,delta=dl,formal=dl in formal,Q=ys[0].denominator,
                         p_cancel=ys[0].denominator % 186793 != 0,
                         native=ys[0].denominator==1,full_D=cv%abs(D)==0,
                         lower=max(abs(y) for y in ys)<mx,
                         max=str(max(abs(y) for y in ys)),source_C=c,target_C=cv))
    return dict(name=name,word=w,blocks=ts,seq=seq,m=m,b=b,D=D,R=R,
                targets=count,outputs=rows)


def run_repairs():
    tests = [
        ('retained', ((1,),)*12+((2,),(3,),(7,)),3,1),
        ('offset59', ((1,),(2,),(1,2),(1,3)),3,59),
        ('negative17', ((1,1),(1,),(2,),(1,1),(4,)),3,1),
        ('minus17', ((1,1),(1,),(2,),(1,1),(4,)),3,-1),
        ('five13', ((1,),(1,),(5,)),5,1),
        ('five17', ((1,),(3,),(3,)),5,1),
        ('c281', ((5,),(1,),(2,),(3,)),3,281),
    ]
    nf = [nonformal(*t) for t in tests]
    for r in nf:
        os = r['outputs']
        print('nonformal', r['name'], r['targets'], 'native-lower',
              sum(x['native'] and x['lower'] for x in os),'p-cancel',
              sum(x['p_cancel'] for x in os) if r['name']=='retained' else '-',flush=True)
    data = json.loads((HERE/'span_search.json').read_text())
    detours=[]
    disagreements=[]
    for name in ('offset59','c281','c233'):
        z=data[name]
        src=tuple(z['word'])
        srcmax=F(z['source_max'])
        for j,r in enumerate(z['outputs']):
            w=tuple(r['word'])
            if r['lower'] and spread(w)>=spread(src):
                disagreements.append(dict(name=name,index=j,source=src,target=w,
                                          source_spread=spread(src),target_spread=spread(w)))
            if not r['integral']:
                continue
            chain=normalform(w,z['m'],z['b'])
            good=[s for s in chain['steps'] if s['admitted'] and F(s['max'])<srcmax]
            detours.append(dict(name=name,lift=r['word'],liftmax=r['maximum'],
                                lifted_up=F(r['maximum'])>srcmax,
                                successful=good,chain=chain))
    print('up-down',len(detours),'successes',sum(bool(x['successful']) for x in detours),
          'strict-up successes',sum(x['lifted_up'] and bool(x['successful']) for x in detours),flush=True)
    return dict(nonformal=nf,detours=detours,direction_counterexamples=disagreements)


def coverage():
    rng=random.Random(230172)
    out=[]
    for K in (10,20,30,40):
        for mode in ('near','wide'):
            for j in range(3):
                A=next(a for a in range(K,2*K) if 2**a>3**K) if mode=='near' else (7*K)//4
                cuts=sorted(rng.sample(range(1,A),K-1))
                w=tuple(y-x for x,y in zip([0]+cuts,cuts+[A]))
                t=time.monotonic()
                r=search(w,L=10,R=6,maxtypes=4,cap=20000)
                r['mode']=mode
                r['index']=j
                out.append(r)
                print('coverage',K,mode,j,'partitions',r['partitions'],'capped',r['truncated'],
                      'targets',len(r['outputs']),'lower',sum(s['lower'] for s in r['outputs']),
                      'seconds',round(time.monotonic()-t,2),flush=True)
                (HERE/'coverage.json').write_text(json.dumps(out,indent=2))
                lines.cache_clear()
    return out


if __name__=='__main__':
    if '--coverage' in sys.argv:
        coverage()
    else:
        (HERE/'span_repairs.json').write_text(json.dumps(run_repairs(),indent=2))
