#!/usr/bin/env python3
import itertools
from pathlib import Path
STEPS=2000; LO=3001; HI=6001

def v2(n):return (n&-n).bit_length()-1
def data(seed):
 x=seed;xs=[]
 for _ in range(STEPS):
  xs.append(x);x=(3*x+1)//2 if x&1 else x//2
 assert xs[-1] in (1,2),(seed,xs[-1])
 a=[v2(x+1) for x in xs]
 A=[(r,a[r]) for r in range(STEPS) if a[r]>=1 and (r==0 or a[r-1]==0)]
 return xs,A
fails=[];windows=interior=0;pdcount=0
for seed in range(LO,HI):
 xs,A=data(seed); S=[3*d-2*r for r,d in A]
 suf=[0]*len(S);m=-10**30
 for i in range(len(S)-1,-1,-1):m=max(m,S[i]);suf[i]=m
 pd=[None]*len(A)
 for i,(r,d) in enumerate(A):
  if r<STEPS//2:pd[i]=S[i]>=(suf[i+1] if i+1<len(A) else -10**30)
 inds=[i for i,x in enumerate(pd) if x];pdcount+=len(inds)
 for u,v in zip(inds,inds[1:]):
  if any(pd[j] is None for j in range(u,v+1)):continue
  windows+=1
  if S[v]>S[u]:fails.append(('W1',seed,u,v))
  for j in range(u+1,v):
   interior+=1
   if S[j]>=S[v]:fails.append(('W2',seed,u,j,v))
  r,d=A[u];e=r+d;direct=0
  for rr,dd in A:
   if rr>e:direct=max(direct,3*dd-2*(rr-e))
  rr,dd=A[v];uval=3*dd-2*(rr-e)
  if direct!=max(0,uval):fails.append(('NF2',seed,u,v,direct,uval))
  if direct>5*d:fails.append(('E',seed,u,direct,5*d))
assert not fails,fails[:10]
# Gadget: connect targets n_i+1 by monotone unit/stationary depth walk, gaps 1.
def walk(vals):
 ds=[vals[0]+1]
 marks=[0]
 for val in vals[1:]:
  target=val+1;cur=ds[-1]
  step=1 if target>cur else -1 if target<cur else 0
  if step==0:ds.append(cur)
  else:
   while cur!=target:cur+=step;ds.append(cur)
  marks.append(len(ds)-1)
 return ds,marks
gadgets=0
for L in range(1,6):
 for vals in itertools.product(range(6),repeat=L):
  ds,marks=walk(vals);r=[0]
  for d in ds[:-1]:r.append(r[-1]+d+1)
  S=[3*d-2*x for d,x in zip(ds,r)]
  assert all(S[i+1]<S[i] for i in range(len(S)-1))
  u=[3*ds[i+1]-2 for i in range(len(ds)-1)]
  assert all(u[i]==3*ds[i+1]-2 for i in range(len(u)))
  # Connector minima are endpoint minima, so tail target minima are preserved.
  for j in range(L):
   assert min(ds[marks[j]:])==min(v+1 for v in vals[j:])
  gadgets+=1
print(f'NF corpus seeds=[{LO},{HI}) steps={STEPS} pd={pdcount} windows={windows} interior={interior} failures=0')
print(f'gadget exhaustive tuples={gadgets} (length<=5, entries 0..5); all scores strictly decrease; tail minima preserved')
print('RESULT NF1_NF2_AND_GADGET_ARITHMETIC_SURVIVE')
Path(__file__).with_name('counts.tsv').write_text(f'seeds\tsteps\tpd\twindows\tinterior\tgadgets\n{HI-LO}\t{STEPS}\t{pdcount}\t{windows}\t{interior}\t{gadgets}\n')
