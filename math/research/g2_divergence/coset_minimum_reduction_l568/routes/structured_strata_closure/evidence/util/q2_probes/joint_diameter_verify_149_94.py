#!/usr/bin/env python3
"""Independent verifier for probe_joint.py using ambient-orbit quotienting.

It does not use Smith/diagonal reduction. It enumerates all 46,080 tuples in
the local {2,3,5}-primary product, quotients them by the 24-element orbit of
<2>, BFSes the 1,920 canonical orbits, and enumerates the 1,920 annihilating
ambient characters directly.
"""
from __future__ import annotations
import argparse,itertools,json,math
from collections import Counter,deque,defaultdict
from fractions import Fraction
from pathlib import Path
SPINE=[(3,2),(5,3),(8,5),(19,12),(27,17),(46,29),(65,41),(84,53),(149,94)]
def D(pair): a,k=pair; return abs(2**a-3**k)
def q_inventory(k):
 ans={1}; ans.update(D(SPINE[i]) for i in range(1,k) if D(SPINE[i])>1)
 for i in range(1,k+1):
  a,n=SPINE[i]; ap,np=SPINE[i-1]; e=abs(2**(a-ap)-3**(n-np))
  if e>1: ans.add(e)
 return sorted(ans)
def main():
 ap=argparse.ArgumentParser(); ap.add_argument('--primary',type=Path,required=True); ap.add_argument('--output',type=Path,required=True); args=ap.parse_args()
 primary=json.loads(args.primary.read_text()); blocks=primary['blocks']; ns=tuple(b['s_order'] for b in blocks); t=tuple(primary['two_s_vector']); mod=primary['D']
 def slog(u,b):
  N,n,g,m=b['order'],b['s_order'],b['generator'],b['modulus']; h=pow(g,N//n,m); z=pow(u%m,N//n,m); x=1
  for a in range(n):
   if x==z: return a
   x=x*h%m
  raise AssertionError
 def vec(u): return tuple(slog(u,b) for b in blocks)
 ordt=math.lcm(*(n//math.gcd(n,x) for n,x in zip(ns,t))); assert ordt==24
 def addraw(x,y): return tuple((a+b)%n for a,b,n in zip(x,y,ns))
 def negraw(x): return tuple((-a)%n for a,n in zip(x,ns))
 def canon(x): return min(tuple((a+r*b)%n for a,b,n in zip(x,t,ns)) for r in range(ordt))
 ambient=list(itertools.product(*(range(n) for n in ns))); nodes={canon(x) for x in ambient}; assert len(nodes)==1920
 k=8; Q=q_inventory(k); named=[('-1',mod-1),('3',3)]+[(str(q),q) for q in Q if q!=1]; assert len(named)==10
 raw={name:vec(u) for name,u in named}; classes={name:canon(x) for name,x in raw.items()}; zero=canon((0,)*len(ns))
 tokenmap=defaultdict(list)
 for name,c in classes.items():
  if c!=zero:
   tokenmap[c].append(name); tokenmap[canon(negraw(raw[name]))].append(name+'^-1')
 gens=sorted(tokenmap)
 def qadd(x,y): return canon(addraw(x,y))
 dist={zero:0}; par={zero:None}; ptok={}; q=deque([zero])
 while q:
  x=q.popleft()
  for g in gens:
   y=qadd(x,g)
   if y not in dist: dist[y]=dist[x]+1; par[y]=x; ptok[y]=tokenmap[g][0]; q.append(y)
 assert set(dist)==nodes
 diam=max(dist.values()); hist=dict(sorted(Counter(dist.values()).items())); witness=min(x for x,d in dist.items() if d==diam)
 def word(c):
  out=[]
  while par[c] is not None: out.append(ptok[c]); c=par[c]
  return list(reversed(out))
 vals={'11':11,'463':463,'29':29,'239':239,'261':261,'1103':1103,'D7_over_11':D((84,53))//11}
 distances={name:{'distance':dist[canon(vec(v))],'word':word(canon(vec(v))),'class':list(canon(vec(v)))} for name,v in vals.items()}
 # Direct dual enumeration: h annihilates t iff its exact phase is integral.
 chars=[]; delta=None; deaf=None
 for h in ambient:
  phase_t=sum(Fraction(a*b,n) for a,b,n in zip(h,t,ns))%1
  if phase_t: continue
  if all(a==0 for a in h): continue
  phases=[]
  for name,x in raw.items():
   z=sum(Fraction(a*b,n) for a,b,n in zip(h,x,ns))%1; phases.append((name,min(z,1-z),z))
  loud=max(v for _,v,_ in phases); chars.append(h)
  if delta is None or loud<delta: delta=loud; deaf=(h,phases)
 assert len(chars)==1919 and delta==Fraction(1,5)
 # Anchor collision census at the only potentially distinct gamma classes 0,1.
 lm1=vec(mod-1); l3=vec(3); buckets=defaultdict(list)
 for eps in (1,-1):
  evec=(0,)*len(ns) if eps==1 else lm1
  for qv in Q:
   qvvec=vec(qv)
   for gamma in (0,1):
    c=canon(addraw(addraw(evec,qvvec),tuple((gamma*z)%n for z,n in zip(l3,ns))))
    buckets[c].append({'epsilon':eps,'q':qv,'gamma_mod_2':gamma})
 assert len(buckets)==32
 collisions=[{'class':list(c),'parameters':ps} for c,ps in buckets.items() if len(ps)>1]
 # Compare every advertised primary datum without using its coordinate labels.
 assert diam==primary['diameter']==5
 assert {str(k):v for k,v in hist.items()}==primary['distance_histogram']
 assert {k:v['distance'] for k,v in distances.items()}=={k:v['distance'] for k,v in primary['registered_classes'].items()}
 assert len(buckets)==primary['anchored_class_count'] and primary['omega3']==2
 result={'status':'PASS','method':'ambient 46080-tuple orbit quotient; no diagonalization','ambient_size':len(ambient),'orbit_order_2':ordt,'quotient_size':len(nodes),
  'diameter':diam,'histogram':{str(k):v for k,v in hist.items()},'max_witness':{'class':list(witness),'word':word(witness)},
  'registered':distances,'annihilating_nontrivial_characters':len(chars),'delta':[delta.numerator,delta.denominator],
  'deafest':{'ambient_dual':list(deaf[0]),'phases':[{'letter':n,'norm':[v.numerator,v.denominator],'phase':[z.numerator,z.denominator]} for n,v,z in deaf[1]]},
  'anchor_classes':len(buckets),'anchor_collisions':collisions,'primary_comparison':'all advertised datum checks pass'}
 args.output.write_text(json.dumps(result,indent=2)+'\n')
 print('INDEPENDENT ORBIT-QUOTIENT VERIFY PASS')
 print('ambient',len(ambient),'orbit',ordt,'quotient',len(nodes),'diam',diam,'hist',hist,'delta',delta)
 print('distances',{k:v['distance'] for k,v in distances.items()})
 print('max word',word(witness),'anchor classes',len(buckets),'collision buckets',len(collisions))
 print('wrote',args.output)
if __name__=='__main__': main()
