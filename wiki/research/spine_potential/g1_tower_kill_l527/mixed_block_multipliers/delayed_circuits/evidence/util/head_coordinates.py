"""Exact bounded enumeration after the symbolic bounds in L11128.

Classifies native head triples with equally spaced head indices i,i+2,i+4
whose full timed phases obey eta_i eta_(i+4)=w^r eta_(i+2)^2.
The initial depth a is derived from integrality, not bounded by a search cap.
"""
from fractions import Fraction as F
import json

def depth(n): return (n & -n).bit_length()-1

def trial(a,b,c,d,m):
    v=2**a*m; source=v-1
    if source<=0:return None
    states=[]; heads=[]; x=source;t=0
    for dep in (a,b,c,d):
        if depth(x+1)!=dep:return None
        heads.append((t,x,dep,(x+1)//2**dep))
        for _ in range(dep):
            if x%2!=1:return None
            states.append(x);x=(3*x+1)//2;t+=1
        if x%2:return None
        states.append(x);x//=2;t+=1
    heads.append((t,x,depth(x+1),(x+1)//2**depth(x+1)))
    i,j,k=heads[0],heads[2],heads[4]
    r=i[0]+k[0]-2*j[0]
    if F((i[1]+1)*(k[1]+1),(j[1]+1)**2)!=F(3,2)**r:
        raise ValueError('timed head relation failed')
    return {'n':source,'depths':[a,b,c,d,heads[4][2]],'head_times':[h[0] for h in heads],'head_states':[h[1] for h in heads],'r':r,'all_states_distinct':len(set(states+[x]))==len(states)+1}

out=[]; rational_candidates=0
for b in range(7):
 for c in range(7-b):
  q=3**b+2**(b+1)
  for d in range(16):
   den=(3**d+2**(d+1))*2**(b+c+2)-q*3**(c+d)
   if den<=0:continue
   R=F(q*q*3**(c+d),3**b*den)
   if R.denominator!=1 or R.numerator%2==0:continue
   rational_candidates+=1
   rem=R.numerator;a=0
   while True:
    row=trial(a,b,c,d,rem)
    if row:out.append(row)
    if rem%3:break
    rem//=3;a+=1
if {r['n'] for r in out} != {1,2,97,146}:
    raise AssertionError('head-form classification changed')
print(json.dumps({'b_plus_c_bound':6,'d_bound':15,'integral_odd_R_candidates':rational_candidates,'valid':out},indent=2))
