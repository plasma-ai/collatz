"""Test the height repair on the retained near-count signed nonadmissions."""
import json
from fractions import Fraction as F
from math import gcd, prod
from pathlib import Path

from census import numerators, carry, period, need

HERE=Path(__file__).resolve().parents[1] / "output"
ROOT=next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").is_file())


def analyze(e,b,full=True):
    e=tuple(e)
    K,A=len(e),sum(e)
    D=(1<<A)-3**K
    E=D//gcd(D,b)
    ns=numerators(e)
    need(carry(e)%E==0,'literal source')
    j=ns.index(max(ns))
    e,ns=e[j:]+e[:j],ns[j:]+ns[:j]
    caps=[(ns[0]//n).bit_length()-1 for n in ns]
    H=max(caps)
    S=[0]
    for a in e[:-1]:S.append(S[-1]+a)
    w=[(1<<s)*3**(K-1-i) for i,s in enumerate(S)]
    r=[0]*K
    counts=dict(nonzero_profiles=0,source_integral=0,fullD_difference=0)
    best=None
    def check():
        nonlocal best
        if not any(r):return
        counts['nonzero_profiles']+=1
        Rnum=sum(a<<(H-h) for a,h in zip(w,r))
        need(Rnum%(1<<H)==0,'integer target carry')
        rt=Rnum>>H
        counts['fullD_difference']+=(rt-ns[0])%D==0
        if rt%E:return
        counts['source_integral']+=1
        v=tuple(e[i]+r[i]-r[(i+1)%K] for i in range(K))
        need(min(v)>0 and sum(v)==A,'positive decoded word')
        vs=numerators(v)
        need(vs[0]==rt and max(vs)<ns[0],'strict maximum decrease')
        ys=[F(b*n,D) for n in vs]
        need(all(y.denominator==1 and y>0 and int(y)%2 for y in ys),'all literal integer states')
        need(all(3*y+b==(1<<a)*z for y,a,z in zip(ys,v,ys[1:]+ys[:1])),'all forcing rows')
        p=period(v)
        if best is None or (p,max(vs))<(best['primitive_period'],best['max_carry']):
            best=dict(target=v,heights=list(r),primitive_period=p,max_carry=max(vs),
                      min_carry=min(vs),target_E=gcd(D,rt),
                      unitmin=str(F(min(vs),D)),unitmax=str(F(max(vs),D)),
                      q=sum(2*x<max(vs) for x in vs))
    def visit(i):
        if i==K:
            check();return
        top=caps[i] if i==0 else min(caps[i],e[i-1]+r[i-1]-1)
        for h in range(top+1):
            r[i]=h;visit(i+1)
    if full:
        need(prod(h+1 for h in caps)<=10000000,'bounded complete box')
        visit(0)
    else:
        r[:]=caps
        need(all(e[i]+r[i]-r[(i+1)%K]>0 for i in range(K)),'canonical profile admissible')
        check()
    return dict(K=K,A=A,b=b,E=E,source=e,unitmin=str(F(min(ns),D)),unitmax=str(F(max(ns),D)),
                q=sum(2*x<max(ns) for x in ns),raw_box=prod(h+1 for h in caps),
                complete=full,**counts,best=best)


if __name__=='__main__':
    inputs=json.loads((ROOT/'wiki/research/g0_cycles/trace_integrality/source_transport/evidence/assets/near_sources.json').read_text())
    allruns=[]
    for src in inputs:
        chain=[]
        e=src['e']
        for turn in range(20 if src['K']<100 else 1):
            row=analyze(e,src['b'],src['K']<100)
            chain.append(row)
            print(json.dumps({k:v for k,v in row.items() if k not in ['source','best']}
                            | dict(next=None if row['best'] is None else {k:v for k,v in row['best'].items() if k not in ['target','heights']})),flush=True)
            if row['best'] is None:break
            e=row['best']['target']
        allruns.append(dict(original=src,chain=chain))
    (HERE/'near_heights.json').write_text(json.dumps(allruns,indent=2)+'\n')
