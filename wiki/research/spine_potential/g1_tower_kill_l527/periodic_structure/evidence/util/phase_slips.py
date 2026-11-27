"""First test of one adjacent exponent transfer from a balanced word.

This selects the first three coprime (N,t) product-window candidates with N
nearest to t log2 Q, t<=20000, and tests a candidate only if t<=1500.
Every window, perturbation and integrality check uses integers. This is a
thin parametric first test, not an orbit catalogue or an absence theorem.
"""
from math import gcd
from fractions import Fraction
import json
from pathlib import Path


from checks import check


def sd(w,q):
    s,a=0,0
    for k in w:
        s=q*s+(1<<a)
        a+=k
    return s,(1<<a)-q**len(w)


def balanced(n,t):
    return tuple((i+1)*n//t-i*n//t for i in range(t))


def windows(q,sign):
    qp,up=1,1
    out=[]
    for t in range(1,20001):
        qp*=q;up*=q+sign
        n=qp.bit_length()-(1 if sign==-1 else 0)
        x=1<<n
        if (sign==1 and qp<x<=up) or (sign==-1 and up<=x<qp):
            if gcd(n,t)==1:
                out.append((n,t))
                if len(out)==3:
                    break
    return out


records=[]
hits=[]
for base,sign in ((3,1),(3,-1),(5,1)):
    for depth in range(1,13):
        q=base**depth
        cases=[]
        for n,t in windows(q,sign):
            if t>1500:
                cases.append(dict(N=n,t=t,skipped=True))
                continue
            w=balanced(n,t)
            s,delta=sd(w,q)
            check(sign*delta>0,'Wrong sign window')
            count=0;largest=1
            if t>=2:
                power=q**(t-2);a=w[0]
                for i in range(t):
                    j=(i+1)%t
                    for e in (-1,1):
                        if w[i]+e<1 or w[j]-e<1:
                            continue
                        if i<t-1:
                            term=power*(1<<a)
                            ss=s+term if e==1 else s-term//2
                        else:
                            tail=s-q**(t-1)
                            ss=q**(t-1)+(tail//2 if e==1 else 2*tail)
                        gg=gcd(ss,delta)
                        count+=1;largest=max(largest,gg)
                        if t<=20:
                            wp=list(w);wp[i]+=e;wp[j]-=e
                            check(sd(wp,q)==(ss,delta),'Defect formula mismatch')
                        if ss%delta==0:
                            wp=list(w);wp[i]+=e;wp[j]-=e
                            point=sign*ss//delta
                            m=point
                            for k in wp:
                                v=q*m+sign
                                check((v&-v).bit_length()-1==k,'Valuation mismatch')
                                m=v>>k
                            check(m==point,'No integer return')
                            hits.append(dict(base=base,sign=sign,depth=depth,
                                             N=n,t=t,word=wp,bank=point))
                    if i<t-2:
                        power//=q;a+=w[i+1]
            cases.append(dict(N=n,t=t,changes=count,delta_bits=abs(delta).bit_length(),
                              largest_gcd_bits=largest.bit_length(),floor=max(1,min(w)-1)))
        rec=dict(base=base,sign=sign,depth=depth,candidates=cases)
        records.append(rec)
        print(rec,flush=True)

check(any(z['base']==5 and z['depth']==1 and z['t']==3 and
          z['word']==[1,3,3] for z in hits),'Lost 5x+1 defect control')
print('Integer closures:',hits,flush=True)

root = Path(__file__).resolve().parents[1]
expected = json.loads((root / "assets" / "clocks.json").read_text())["records"]
actual = [{"base": r["base"], "depth": r["depth"], "sign": r["sign"],
           "candidates": [{"N": c["N"], "t": c["t"]} for c in r["candidates"]]}
          for r in records]
check(actual == expected, "Exact nearest-clock selection reproduces retained inputs")
out = root / "output" / "phase_slips.json"
out.write_text(json.dumps(dict(scope=__doc__,records=records,hits=hits),indent=2)+'\n')
