"""Best repair after greedy entry failure: all profitable bounded inverse prefixes.

Every candidate has the literal equal-odd suffix derived in entry_states.
At most 24 extra odd steps are allowed. The remaining price cap is derived
from the strict full inequality, so even very long inverse exponents are
included whenever they can possibly win within this odd-count budget.
"""
from fractions import Fraction as F
from time import monotonic
import json
from entry_states import BLOCKS, CASES, states, literal, fails

def search(y,threshold,depth=24):
    # 3^depth/2^B>threshold iff 2^B < 3^depth*threshold.den/threshold.num.
    num=3**depth*threshold.denominator;den=threshold.numerator
    max_cost=((num-1)//den).bit_length()-1
    stack=[(y,0,0,())];nodes=0;best=None
    while stack:
        x,k,A,rev=stack.pop();nodes+=1
        if 3**k*threshold.denominator>2**A*threshold.numerator:
            q=F(3**k,2**A)
            if best is None or q>best[0]:best=(q,x,rev)
        if k==depth or x%3==0:continue
        b0=1 if x%3==2 else 2
        cap=max_cost-A-(depth-k-1)
        for b in range(b0,cap+1,2):
            z=(2**b*x-1)//3
            if z<=0:continue
            if z%2!=1:raise RuntimeError('inverse exponent not literal')
            stack.append((z,k+1,A+b,rev+(b,)))
    return best,nodes

def main():
    rows=[];start=monotonic()
    for K,m0,baseline in CASES:
        x0=36*m0+31;m=m0;es=[]
        for _ in range(K):
            e=0 if m%128==18 else 1;es.append(e);m=(243*m+106+e)//128
        a=tuple(v for e in es for v in BLOCKS[e]);st,_=states(a)
        total=0;wins=[]
        original=[x0]
        for e in a:original.append((3*original[-1]+1)//2**e)
        original_pos={v:i for i,v in enumerate(original)}
        for (s,d),rev in st.items():
            y=2**s*x0+d
            best,nodes=search(y,baseline*2**s);total+=nodes
            if best is None:continue
            q,z,pref=best;word=tuple(reversed(pref))+tuple(reversed(rev))
            if literal(z,word)!=original[-1]:raise RuntimeError('complete merger failed')
            R=q/2**s
            if F(3**len(word),2**sum(word))/F(243,128)**K!=R:
                raise RuntimeError('whole original price mismatch')
            path=[z]
            for e in word:path.append((3*path[-1]+1)//2**e)
            first=next((i,original_pos[v]) for i,v in enumerate(path) if v in original_pos)
            wins.append(dict(s=s,d=d,ratio=str(R),baseline=str(baseline),
                             over_baseline=str(R/baseline),source=z,
                             extra_odd_exponents=list(reversed(pref)),
                             first_common_odd_clocks=first,
                             suffix=list(reversed(rev))))
        rows.append(dict(K=K,states=len(st),nodes=total,wins=wins))
        print(json.dumps(rows[-1]),flush=True)
    print(json.dumps(dict(seconds=monotonic()-start,depth=24,scale_cap=10,failures=fails)))
    raise SystemExit(bool(fails))

if __name__ == "__main__":
    main()
