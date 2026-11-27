"""First test: project an arc's fixed point, decode, and refine the return word.

This is a finite discovery experiment, not a universal supplier. All seeds use
the source conductor lattice. Every success replays every literal row.
"""
from fractions import Fraction as F
from math import gcd
import json
from word_order import numerators


def odd_step(x,m,b):
    z=m*x+b
    if z <= 0:
        return None,None
    h=z.numerator
    a=(h & -h).bit_length()-1
    return z/2**a,a


def decode(x,d,m,b):
    xs=[]; w=[]; y=x
    for i in range(d):
        xs.append(y)
        y,a=odd_step(y,m,b)
        if y is None or a == 0:
            return None,None,None
        w.append(a)
    return y,tuple(w),xs


def project(z,q):
    h=(z*q).__floor__()
    if h%2 == 0:
        h-=1
    cand=[F(j,q) for j in [h,h+2] if j>0]
    return min(cand,key=lambda v:(abs(v-z),v)) if cand else None


def refine(seed,d,m,b,cap=40):
    x=seed; seen={}; path=[]
    for t in range(cap):
        if x in seen:
            return dict(outcome='refinement_cycle',path=[str(v) for v in path],entry=seen[x])
        if x>10**10:
            return dict(outcome='height_cap',path=[str(v) for v in path])
        seen[x]=t; path.append(x)
        y,w,xs=decode(x,d,m,b)
        if y is None:
            return dict(outcome='nonpositive_or_not_odd',path=[str(v) for v in path])
        if y == x:
            primitive=next((j for j in range(1,d) if xs[j]==x),d)
            return dict(outcome='return' if primitive>1 else 'fixed_point',
                        word=w[:primitive],values=[str(v) for v in xs[:primitive]],
                        path=[str(v) for v in path])
        D,ns=numerators(w,m)
        z=F(b*ns[0],D)
        if z <= 0:
            return dict(outcome='wrong_sign_root',path=[str(v) for v in path],word=w)
        q=gcd(x.denominator,abs(D))
        new=project(z,q)
        if new == x:
            if b>0:
                raise AssertionError('nonclosing fixed refinement state for positive forcing')
            return dict(outcome='projection_fixed_nonreturn',path=[str(v) for v in path],
                        word=w,root=str(z),endpoint=str(y))
        if new is None:
            return dict(outcome='no_positive_projection',path=[str(v) for v in path])
        x=new
    return dict(outcome='iteration_cap',path=[str(v) for v in path])


def source_test(w,m,b):
    D,ns=numerators(w,m)
    source=[F(b*n,D) for n in ns]
    q=source[0].denominator
    seeds=set(); outcomes={}; successes={}; failures={}
    for d in range(2,len(w)):
        for i in range(len(w)):
            u=tuple(w[(i+j)%len(w)] for j in range(d))
            du,nu=numerators(u,m)
            z=F(b*nu[0],du)
            if z<=0:
                continue
            n=project(z,gcd(q,abs(du)))
            if n is None or (n,d) in seeds:
                continue
            seeds.add((n,d))
            r=refine(n,d,m,b)
            kind=r['outcome'];outcomes[kind]=outcomes.get(kind,0)+1
            if kind=='return':
                target=tuple(map(F,r['values']))
                if len(target)>=len(w):
                    raise AssertionError('rank')
                key=min(target[j:]+target[:j] for j in range(len(target)))
                successes[str(key)]=dict(seed=str(n),length=d,arc=u,root=str(z),**r)
            elif kind not in failures:
                failures[kind]=dict(seed=str(n),length=d,arc=u,root=str(z),**r)
    return dict(word=w,m=m,b=b,conductor=q,seeds=len(seeds),outcomes=outcomes,
                successes=list(successes.values()),failures=failures)


def main():
    cases=[('retained',(1,)*12+(2,3,7),3,1),
           ('minus5',(1,2),3,-1),('minus17',(1,1,1,2,1,1,4),3,-1),
           ('five13',(1,1,5),5,1),('five17',(1,3,3),5,1),
           ('offset59',(1,3,2,1,1,2,5,1,1,4,7),3,59),
           ('monotone_offset5',(1,1,1,1,1,2,1,1,2,1,2,3,2,1,1,1,5),3,5)]
    rows={name:source_test(w,m,b) for name,w,m,b in cases}
    # This range tests whether refinement has a cycle or escape obstruction
    # even before a source-conditioned trapping argument is supplied.
    two_cycles=[]
    for m,b in [(3,1),(3,-1),(5,1),(3,59)]:
        found=None
        for d in range(2,15):
            for n in range(1,300,2):
                r=refine(F(n),d,m,b)
                if r['outcome']=='refinement_cycle':
                    found=dict(m=m,b=b,length=d,seed=n,**r)
                    break
            if found:
                break
        if found:
            two_cycles.append(found)
    print(json.dumps(dict(sources=rows,refinement_cycles=two_cycles),indent=2))
