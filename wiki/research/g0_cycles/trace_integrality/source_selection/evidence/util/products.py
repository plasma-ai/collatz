"""Two dyadic binomial factors with unrestricted intermediate coefficients.

Work in the full K-dimensional algebra, including noncoprime counts. Test
Gamma=(1+eps*2^p*T^r)(1+eta*2^q*T^s), p,q in [-2,2], 1<=r,s<K.
The intermediate vector need not be a word or even positive. Targets are
decoded and tested using all positive letters, exact original rank and every
literal row. This is a bounded first test, not a uniform supplier theorem.
"""

import itertools
import json
import math
from pathlib import Path

from binomial import require, rho, states
from normalizer import period

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE / "output"
ASSETS = HERE / "assets"
ROOT.mkdir(parents=True, exist_ok=True)


def basis(e):
    K,A = len(e),sum(e)
    d = math.gcd(K,A)
    j = next(j for j in range(1,K) if math.gcd(j,K)==1 and (A*j-d)%K==0)
    h = (A*j-d)//K
    S = [0]
    for a in e:
        S.append(S[-1]+a)
    exps = [S[K-1-(j*i%K)]+h*i-A*(j*i//K) for i in range(K)]
    shift = min(exps)
    return [1 << (x-shift) for x in exps],(K,A,d,j,h)


def rotate(c,r,d):
    K = len(c)
    return [c[(i-r)%K] << (d if i<r else 0) for i in range(K)]


def apply(c,rot,sign,p):
    left,right = max(-p,0),max(p,0)
    return [(x << left)+sign*(y << right) for x,y in zip(c,rot)]


def decode(c,data):
    K,A,d,j,h = data
    if c[0] < 0:
        c = [-x for x in c]
    if any(x <= 0 or x & (x-1) for x in c):
        return None
    S = [0]*K
    for i,x in enumerate(c):
        S[K-1-(j*i%K)] = x.bit_length()-1 + A*(j*i//K)-h*i
    origin = S[0]
    S = [s-origin for s in S]+[A]
    e = tuple(S[i+1]-S[i] for i in range(K))
    if min(e)<=0:
        return None
    check,_ = basis(e)
    cmin = min(c)
    require(all(x//cmin==y for x,y in zip(c,check)),"full-coordinate decode")
    return e


def run_source(e,m,b):
    c,data = basis(e)
    K,A,d,j,h = data
    x = states(e,m,b)
    require(all(t.denominator==1 for t in x),"source integral")
    oldrank = (period(e),max(abs(t) for t in x))
    descriptors = list(itertools.product(range(1,K),(-1,1),range(-2,3)))
    firsts = []
    for r,sign,p in descriptors:
        firsts.append(apply(c,rotate(c,r,d),sign,p))
    images,hits = {},{}
    trials = 0
    for index,(first,desc1) in enumerate(zip(firsts,descriptors)):
        rotated = [rotate(first,s,d) for s in range(1,K)]
        for s,sign,q in descriptors[index:]:
            out = apply(first,rotated[s-1],sign,q)
            trials += 1
            v = decode(out,data)
            if v is None:
                continue
            canonical = min(v[i:]+v[:i] for i in range(K))
            if canonical in images:
                continue
            y = states(v,m,b)
            require(all(t.denominator==1 for t in y),"dyadic admission")
            require(all(m*y[i]+b==2**v[i]*y[(i+1)%K] for i in range(K)),
                    "full literal closure")
            rank = (period(v),max(abs(t) for t in y))
            rec = dict(v=v,rank=rank,factors=(desc1,(s,sign,q)),y=y)
            images[canonical] = rec
            if rank < oldrank and period(v)>1:
                hits[canonical] = rec
    return dict(e=e,m=m,b=b,gcd=d,source_rank=oldrank,trials=trials,
                decoded=len(images),descents=list(hits.values()))


def run():
    sources = json.loads((ASSETS/"near_sources.json").read_text())
    todo = []
    for row in sources:
        if row["q"]==3 and row["two_letter"]:
            e = tuple(row["e"])
            todo.append((e,3,(2**sum(e)-3**len(e))//row["G"]))
    todo += [((1,2),3,-1),((1,1,1,2,1,1,4),3,-1),
             ((1,2),3,1),((1,1,1,2,1,1,4),3,1),
             ((1,4),5,1),((1,3,3),5,1),((1,1,5),5,1),
             ((1,1,1,2,1,1,4)*3,3,-1),((1,1,5)*2,5,1)]
    least = json.loads((HERE.parents[1] / "ordinary_cofactor/evidence/assets/least_sources.json").read_text())
    todo += [(tuple(x["word"]),3,x["b"]) for x in least]
    results = []
    for e,m,b in todo:
        rec = run_source(e,m,b)
        results.append(rec)
        print(len(e),m,b,"gcd",rec["gcd"],"decoded",rec["decoded"],
              "descents",len(rec["descents"]),flush=True)
        (ROOT/"products.json").write_text(json.dumps(results,indent=2,default=str)+"\n")
    witness = (1,1,2,2,2,1,2,1,2,2,2)
    require(any(tuple(r["e"])==witness and r["descents"] for r in results),
            "retained four-term dyadic repair")


if __name__=="__main__":
    run()
