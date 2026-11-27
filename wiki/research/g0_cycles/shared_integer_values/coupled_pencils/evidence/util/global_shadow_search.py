"""Refute a possible unrestricted three-state exact-content extrapolation.

The target is equality with true content, not the strictness supplier.  A
finite modular witness suffices and no huge multivariate determinant is used.
"""
from pathlib import Path
import sys
import json
from random import Random
from math import gcd

HERE=Path(__file__).resolve().parent
OUT = HERE.parent / "output"
OUT.mkdir(exist_ok=True)
sys.path.insert(0,str(HERE))
from lane_carries import A,L,require


def main():
    rng=Random(631)
    found=None
    eligible=0
    for trial in range(1,50001):
        k,total=17,27
        cuts=[0]+sorted(rng.sample(range(1,total),k-1))+[total]
        word=[b-a for a,b in zip(cuts,cuts[1:])]
        word,eps,ff=A.normalize(word)
        if not A.primitive(word):continue
        dd,ns=A.numerators(word)
        if min(ns)<3*dd or ns[0]%5==0:continue
        eligible+=1
        hh,_=A.stabilize(ff,eps)
        states=[]
        residues=[]
        for j in range(3):
            residue=L.evaluate(hh,eps,-3,5)
            if residue:break
            states.append(hh)
            residues.append(residue)
            hh,_=A.stabilize([2*v for v in hh],eps)
        if len(states)!=3:continue
        require((pow(-3,k+1,5)-3*pow(2,total,5))%5==0,'common upper anchor root')
        require(gcd(dd,ns[0])%5!=0,'five not in true content')
        further=[]
        for j in range(3,8):
            further.append(L.evaluate(hh,eps,-3,5))
            hh,_=A.stabilize([2*v for v in hh],eps)
        found=dict(trial=trial,word=word,eps=eps,forcing=ff,D=dd,g=gcd(dd,ns[0]),
                   minimum_numerator=min(ns),true_numerator=ns[0],
                   stable_states=states,root=-3,prime=5,root_residues=residues,
                   later_residues=further)
        break
    result=dict(seed=631,eligible=eligible,refutation=found,
                target='three-state upper pencil content always has D-part exactly g')
    (OUT/'global_shadow_search.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2),flush=True)

    return result


if __name__=='__main__':
    main()
