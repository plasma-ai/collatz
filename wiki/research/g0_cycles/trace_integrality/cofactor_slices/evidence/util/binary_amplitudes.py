"""Exact source-conditioned binary-amplitude returns and their repetitions."""

from itertools import product
from pathlib import Path
from fractions import Fraction as Q
import json

from cut_amplitudes import data, partial, check

HERE = Path(__file__).resolve().parents[1]
OUTPUT = HERE / "output"
OUTPUT.mkdir(parents=True, exist_ok=True)


def returns(m,b,word,x0,max_bound,reps=1):
    out={}
    for initial in range(x0+1):
        current=initial
        forcing=[]
        states=[]
        for e in word*reps:
            eps=current%2
            states.append(current)
            forcing.append(eps)
            n=m*current+b*eps
            if n% (1 << e):
                break
            current=n//(1 << e)
            if not 0 <= current <= max_bound:
                break
        else:
            if current==initial:
                out[initial]=dict(states=states,forcing=forcing)
    return out


def main():
    inputs=json.loads((HERE/'assets/inputs.json').read_text())
    inputs += [dict(m=3,b=1,e=[2])]
    results=[]
    for source in inputs:
        m,b,word=source['m'],source['b'],source['e']
        _,_,xs=data(m,b,word)
        sigma=1 if xs[0]>0 else -1
        b*=sigma
        xs=[int(sigma*x) for x in xs]
        max_bound=max(xs)
        base=returns(m,b,word,xs[0],max_bound)
        direct={}
        for bits in product((0,1),repeat=len(word)):
            ks=partial(m,b,word,bits)
            if all(k.denominator==1 for k in ks):
                direct[int(ks[0])]=dict(states=list(map(int,ks)),forcing=list(bits))
        check(base==direct,'deterministic return equals all exact integral subsets')
        repcounts=[]
        first_new=None
        for r in (2,3):
            repeated=returns(m,b,word,xs[0],max_bound,r)
            repcounts.append(len(repeated))
            if abs(b)==1:
                check(set(repeated)==set(base),'unit-forcing repetition gives no new split')
            new=set(repeated)-set(base)
            if new and first_new is None:
                i=min(new)
                first_new=dict(repetition=r,initial=i,**repeated[i])
        results.append(dict(m=m,b=b,e=word,return_count=len(base),
                            repetitions_2_3=repcounts,first_new=first_new))
        print(m,b,word,len(base),repcounts,'new',first_new,flush=True)
    # A proposed one-row rounding supplier fails on an actual ordinary row.
    x,xnext,e=5,1,4
    k,kp=(x-1)//2,(xnext-1)//2
    delta=(1 << e)*kp-3*k
    check(delta==-6 and delta not in (0,1),'ordinary halving-rounding failure')
    (OUTPUT/'binary_amplitudes.json').write_text(json.dumps(dict(sources=results,
        rounding_counterexample=dict(x=x,xnext=xnext,e=e,k=k,kp=kp,forcing=delta)),indent=2)+'\n')


if __name__ == "__main__":
    main()
