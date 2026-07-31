#!/usr/bin/env python3
"""Exact finite combinatorial audit of the local marked-point move in Lemma AS."""
from fractions import Fraction
from itertools import permutations,product
import json
from pathlib import Path
HERE=Path(__file__).resolve().parent

def labels(fracs,ints):
 pts=sorted({Fraction(0),Fraction(1),*fracs})
 tests=[]
 for a,b in zip(pts,pts[1:]):
  if a<b:tests.append((a+b)/2)
 # t in (0, first) and (last,1) already included by endpoints 0,1
 return {tuple(m+(1 if f>t else 0) for m,f in zip(ints,fracs)) for t in tests}
checks=0;worst=0;bad=[]
for q in range(1,7):
 base=[Fraction(2*i+2,2*q+3) for i in range(q)]
 for perm in permutations(range(q)):
  fs=[None]*q
  for rank,idx in enumerate(perm):fs[idx]=base[rank]
  # Integer parts 0 suffice for internal crossings: translating coordinates
  # is a bijection of label sets. Check every adjacent transposition.
  ints=[0]*q;S=labels(fs,ints)
  for rank in range(q-1):
   a,b=perm[rank],perm[rank+1];mid=(fs[a]+fs[b])/2;eps=Fraction(1,10*(2*q+3))
   gs=list(fs);gs[a]=mid+eps;gs[b]=mid-eps
   T=labels(gs,ints);new=len(T-S);checks+=1;worst=max(worst,new)
   if new>1:bad.append(('internal',q,perm,rank,new))
  # Wrap each coordinate downward through the integer: f: eps -> 1-eps,
  # m -> m-1. Other point order is frozen away from 0.
  for idx in range(q):
   others=[f for j,f in enumerate(fs) if j!=idx]
   eps=Fraction(1,10*(2*q+3));fb=list(fs);fa=list(fs)
   fb[idx]=eps;fa[idx]=1-eps
   ib=[0]*q;ia=[0]*q;ia[idx]=-1
   B=labels(fb,ib);A=labels(fa,ia);new=len(A-B);checks+=1;worst=max(worst,new)
   if new>1:bad.append(('wrap',q,perm,idx,new))
res={'q_max':6,'exact_transition_checks':checks,'max_new_labels_per_single_pair_event':worst,'bad':bad}
(HERE/'arc_transition.json').write_text(json.dumps(res,indent=2)+'\n')
print(json.dumps(res,indent=2));raise SystemExit(1 if bad else 0)
