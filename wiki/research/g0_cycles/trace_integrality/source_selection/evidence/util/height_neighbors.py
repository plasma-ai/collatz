"""First-test adjacent height powers and certify the natural-unit cone barrier."""

import json
from pathlib import Path

from sympy import Matrix, Rational

from binomial import require
from cofactor_ideals import mm
from normalizer import binomial_supplier

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE / "output"
ASSETS = HERE / "assets"
ROOT.mkdir(parents=True, exist_ok=True)


def cone_checks():
    count=0
    for K in range(3,65):
        for r in range(K//2+1,K):
            pi=[1]*r+[-1]*(K-r)
            for s in range(1,K):
                if s <= K-r:
                    indices,weights=(0,s,r),(2,1,3)
                elif s <= r:
                    indices,weights=(0,s+r-K,r),(1,3,4)
                else:
                    indices,weights=(0,r),(1,1)
                first=sum(w*pi[i] for i,w in zip(indices,weights))
                second=sum(w*pi[(i-s)%K]*(2 if i<s else 1)
                           for i,w in zip(indices,weights))
                require(first==second==0,"positive separating certificate")
                require(all(w>0 for w in weights),"positive weights")
                count+=1
    return dict(degrees=list(range(3,65)),certificates=count)


def run():
    output=[]
    for source in json.loads((ROOT/"unit_height.json").read_text()):
        e,m,b=tuple(source["e"]),source["m"],source["b"]
        hits={}
        tested=0
        records=[]
        for ray in source["rays"]:
            U=mm(Matrix([Rational(x) for x in ray["unit"]]))
            current=Matrix([Rational(x) for x in ray["pi"]])
            for offset,pi in ((-1,U.inv(method="DM")*current),(0,current),(1,U*current)):
                rec=binomial_supplier(e,pi,m,b)
                tested+=1
                records.append(dict(unit=ray["unit"],power=ray["power"]+offset,
                                    offset=offset,images=rec["images"],
                                    descents=rec["descents"]))
                for hit in rec["descents"]:
                    v=tuple(hit["v"])
                    key=min(v[j:]+v[:j] for j in range(len(e)))
                    if key not in hits:
                        hits[key]=dict(**hit,unit=ray["unit"],power=ray["power"]+offset,
                                       offset=offset)
        output.append(dict(e=e,m=m,b=b,J=source["J"],trials=tested,
                           descents=list(hits.values()),rays=records))
        print("adjacent",len(e),m,b,source["J"],tested,len(hits),flush=True)
    cone=cone_checks()
    (ROOT/"height_neighbors.json").write_text(json.dumps(dict(sources=output,cone=cone),indent=2,default=str)+"\n")
    print("cone",cone["certificates"],flush=True)


if __name__=="__main__":
    run()
