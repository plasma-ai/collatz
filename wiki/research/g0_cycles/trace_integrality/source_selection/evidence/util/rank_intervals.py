"""Source-conditioned largest admissible dyadic subtraction.

Choose the subtraction from the complete actual integer source and the box
1 <= y_i <= M-2, then test the literal word. No target list is used.
"""

import json
from fractions import Fraction as F
from pathlib import Path

from binomial import require, states
from normalizer import period
from products import apply, basis, decode, rotate

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE / "output"
ASSETS = HERE / "assets"
ROOT.mkdir(parents=True, exist_ok=True)


def interval(Fv, Uv, Fr, Ur, M):
    lo,hi = F(0),min(F(x,y) for x,y in zip(Fv,Fr))
    lo_open,hi_open = True,True
    P = [x-y for x,y in zip(Uv,Fv)]
    Pr = [x-y for x,y in zip(Ur,Fr)]
    Q = [(M-2)*y-x for x,y in zip(Uv,Fv)]
    Qr = [(M-2)*y-x for x,y in zip(Ur,Fr)]
    for a,b in zip(P+Q,Pr+Qr):
        if b==0:
            if a<0:
                return None
            continue
        val=F(a,b)
        if b>0 and val<hi:
            hi,hi_open=val,False
        if b<0 and val>lo:
            lo,lo_open=val,False
    if lo>hi or (lo==hi and (lo_open or hi_open)) or hi<=0:
        return None
    return lo,hi,lo_open,hi_open


def max_power(bounds):
    if bounds is None:
        return None
    lo,hi,lo_open,hi_open=bounds
    k=hi.numerator.bit_length()-hi.denominator.bit_length()
    val=F(2)**k
    if val>hi or (val==hi and hi_open):
        k-=1
        val/=2
    if val<lo or (val==lo and lo_open):
        return None
    return k


def run_source(e,m,b):
    f,data=basis(e)
    K,A,d,j,h=data
    x=states(e,m,b)
    require(all(t.denominator==1 for t in x),"integer source")
    M=int(max(abs(t) for t in x))
    oldrank=(period(e),M)
    g=[int(abs(x[K-1-(j*i%K)]))*f[i] for i in range(K)]
    feasible,powers,words=0,0,0
    hits={}
    samples=[]
    for r in range(1,K):
        for p in range(-2,3):
            Fv=apply(f,rotate(f,r,d),1,p)
            Uv=apply(g,rotate(g,r,d),1,p)
            for s in range(1,K):
                Fr,Ur=rotate(Fv,s,d),rotate(Uv,s,d)
                bounds=interval(Fv,Uv,Fr,Ur,M)
                feasible+=bounds is not None
                q=max_power(bounds)
                if q is None:
                    continue
                powers+=1
                out=apply(Fv,Fr,-1,q)
                valout=apply(Uv,Ur,-1,q)
                require(all(z>0 and z<=u<=(M-2)*z for z,u in zip(out,valout)),
                        "source rank interval")
                v=decode(out,data)
                if v is None:
                    if len(samples)<2:
                        samples.append(dict(r=r,p=p,s=s,q=q,interval=bounds,
                                            coefficients=out))
                    continue
                words+=1
                y=states(v,m,b)
                require(all(t.denominator==1 for t in y),"dyadic admission")
                require(max(abs(t) for t in y)<=M-2,"original maximum bound")
                rank=(period(v),max(abs(t) for t in y))
                if rank<oldrank and period(v)>1:
                    key=min(v[i:]+v[:i] for i in range(K))
                    hits[key]=dict(v=v,y=y,rank=rank,r=r,p=p,s=s,q=q,interval=bounds)
    return dict(e=e,m=m,b=b,source_rank=oldrank,feasible_intervals=feasible,
                power_choices=powers,word_choices=words,descents=list(hits.values()),
                nonword_examples=samples)


def run():
    inputs=json.loads((ROOT/"products.json").read_text())
    out=[]
    for row in inputs:
        ans=run_source(tuple(row["e"]),row["m"],row["b"])
        out.append(ans)
        print(len(row["e"]),row["m"],row["b"],ans["feasible_intervals"],
              ans["power_choices"],ans["word_choices"],len(ans["descents"]),flush=True)
        (ROOT/"rank_intervals.json").write_text(json.dumps(out,indent=2,default=str)+"\n")


if __name__=="__main__":
    run()
