"""Stop at the first counterexample to the stated three-phase supplier."""
from itertools import combinations, combinations_with_replacement
from math import gcd
from pathlib import Path
import json
from phase_seeds import source, decode, rank, rots
from checks import primitive

HERE = Path(__file__).resolve().parents[1] / "output"

def trial(w):
    k,a=len(w),sum(w)
    d,g,c,x=source(w)
    original=rank(w,g)
    cache={}
    rows=[]
    returns=[]
    for i,j in combinations_with_replacement(range(k),2):
        for h in range(k):
            seed=x[i]+x[j]-x[h]
            if seed<=0:
                continue
            if seed not in cache:
                cache[seed]=decode(seed,c,3,k,a)
            result=cache[seed]
            if result is not None:
                t,ys,r=result
                returns.append({'indices':(i,j,h),'seed':seed,'target':t,'rank':r})
                if r<original:
                    return True, None
    return False, {'source':w,'D':d,'G':g,'c':c,'states':x,'rank':original,
                   'positive_distinct_seeds':len(cache),'all_return_certificates':returns}

def run():
    checked=0
    for k in range(3,19):
        for b in range(1,k):
            a=k+b
            if 2**a<=3**k:
                continue
            for indices in combinations(range(k),b):
                w=[1]*k
                for j in indices:w[j]=2
                w=tuple(w)
                if not primitive(w) or w!=min(rots(w)):
                    continue
                checked+=1
                ok, cert=trial(w)
                if not ok:
                    ans={'checked':checked,'first_failure':cert}
                    (HERE/'first_failure.json').write_text(json.dumps(ans,indent=2)+'\n')
                    print(json.dumps({'checked':checked, **{q:cert[q] for q in ('source','D','G','c','rank','positive_distinct_seeds')}},indent=2))
                    return
    raise RuntimeError('no counterexample in declared finite test')

if __name__=='__main__':run()
