"""Exact head-clock collision reduction and its minimal hard instance."""
from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path
import json

OUT=Path(__file__).resolve().parents[1] / 'output'

def require(t,m):
    if not t: raise RuntimeError(m)

def run(n,N):
    xs=[n]
    for _ in range(N+1):
        x=xs[-1];xs.append((3*x+1)//2 if x%2 else x//2)
    starts=[0]+[t+1 for t,x in enumerate(xs[:N]) if x%2==0]
    starts=[t for t in starts if t<N]
    depths=[((xs[t]+1)&-(xs[t]+1)).bit_length()-1 for t in starts]
    Ys=[Q(2**t*(xs[t]+1),3**(t-j)) for j,t in enumerate(starts)]
    even_values=[Q(3,2)**d*(xs[t]+1) for t,d in zip(starts,depths)]
    require(all(z.denominator==1 for z in even_values),'integral even exit')
    for j in range(len(starts)-1):
        require(Ys[j+1]/Ys[j]==1+1/even_values[j],'one-block product identity')
    relations=[]
    for ell in range(1,len(starts)):
        buckets=defaultdict(list)
        for i in range(len(starts)-ell):
            coefficient=Q(1);odd=0
            for k in range(1,ell):
                odd+=depths[i+k]
                coefficient+=Q(2**(k+odd),3**odd)
            require(Ys[i+ell]/Ys[i]==1+coefficient/even_values[i],'finite positive toll formula')
            buckets[Ys[i+ell]/Ys[i]].append(i)
        for ratio,inds in buckets.items():
            if len(inds)>1:
                require(ell>1,'distinct exits forbid lag-one collisions')
                for i in inds:
                    for j in inds:
                        require(i==j or depths[i+1:i+ell]!=depths[j+1:j+ell],
                                'same depth word cannot repeat a ratio on a distinct orbit')
                relations.append(dict(lag=ell,head_indices=inds,
                                      head_times=[[starts[i],starts[i+ell]] for i in inds],
                                      ratio=str(ratio),
                                      intervening_depths=[depths[i+1:i+ell] for i in inds]))
    return dict(n=n,N=N,heads=len(starts),relations=relations,
                strict_frozen_range_all_tail_pairs=[j for j in range(len(Ys)) if (Ys[-1]/Ys[j])**2<3])

def main():
    # Pre-cycle prefixes only.  The actual source 97 tests the surviving
    # lag-two alternative, rather than falsely extending lag-one exclusion.
    rows=[run(97,14),run(97,75),run(871,84),run(871,113)]
    require(any(x['lag']==2 for x in rows[0]['relations']),'known actual lag-two circuit')
    (OUT/'head_clock.json').write_text(json.dumps(rows,indent=2)+'\n')
    print(json.dumps(rows,indent=1))

if __name__=='__main__':main()
