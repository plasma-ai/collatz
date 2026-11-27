"""Check the complete lower-target support on two fixed singular (8,12) inputs."""
from pathlib import Path
from itertools import combinations
from fractions import Fraction as F
import json
import sys
import sympy as sp

HERE=Path(__file__).resolve().parents[1]
OUTPUT=HERE / "output"
OUTPUT.mkdir(parents=True, exist_ok=True)
sys.path.insert(0,str(HERE / "util"))
from cancellation import basis, states, period, require, matrix


def main():
    T=sp.Symbol('T')
    results=[]
    for e,b,G in [((1,1,1,2,1,2,2,2),-85,29),((1,1,2,1,2,2,1,2),-145,17)]:
        f,data=basis(e)
        k,a,d,_,_=data
        pol=sum(z*T**i for i,z in enumerate(f))
        common=sp.gcd(pol,T**k-2**d)
        sr=(period(e),max(states(e,3,b)))
        lower=[]
        for cut in combinations(range(1,a),k-1):
            points=(0,)+cut+(a,)
            v=tuple(points[i+1]-points[i] for i in range(k))
            if v != min(v[i:]+v[:i] for i in range(k)):
                continue
            y=states(v,3,b)
            nr=(period(v),max(y))
            if not all(z.denominator==1 for z in y) or not (nr < sr and period(v)>1):
                continue
            fv,_=basis(v)
            vp=sum(z*T**i for i,z in enumerate(fv))
            remainder=sp.rem(vp,common,T)
            mat=matrix(f,d)
            require((mat.row_join(sp.Matrix(fv)).rank() == mat.rank()) == (remainder == 0),
                    'polynomial and full-matrix support criteria agree')
            lower.append(dict(v=v,rank=nr,states=y,remainder=str(remainder),
                              rationally_reachable=remainder==0))
        require(len(lower)==(3 if G==29 else 1),'retained admitted lower counts')
        results.append(dict(e=e,b=b,G=G,source_rank=sr,common_factor=str(common),lower=lower))
    (OUTPUT/'support.json').write_text(json.dumps(results,indent=2,default=str)+'\n')
    print(json.dumps(results,indent=2,default=str))
    require(results[1]['lower'][0]['rationally_reachable'],
            'G17 imprimitive target retains the zero source modes')
    require(all(w['rationally_reachable'] for w in results[0]['lower']),
            'G29 lower targets all retain the zero source modes')


if __name__=='__main__':
    main()
