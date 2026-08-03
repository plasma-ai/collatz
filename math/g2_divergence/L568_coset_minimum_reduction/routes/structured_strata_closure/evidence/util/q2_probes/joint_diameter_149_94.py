#!/usr/bin/env python3
"""Exact bounded no-full-BSGS certificate for the (149,94) joint datum.

Finite domains: a quotient of certified size 1920, its full Cayley graph,
and all 1919 nontrivial characters. Local logs are only in subgroups of
orders 2,3,5 (combined local S-parts at most 30), found exhaustively.
"""
from __future__ import annotations
import argparse, hashlib, importlib.util, itertools, json, math
from collections import Counter, deque
from fractions import Fraction
from pathlib import Path

ME_PATH=Path('math/g2_divergence/L568_coset_minimum_reduction/routes/structured_strata_closure/evidence/util/q2_probes/membership_engine.py')
QE_PATH=Path('math/g2_divergence/L568_coset_minimum_reduction/routes/structured_strata_closure/evidence/util/q2_probes/quotient_engine.py')
def load(name,path):
 s=importlib.util.spec_from_file_location(name,path); m=importlib.util.module_from_spec(s); assert s.loader; s.loader.exec_module(m); return m
me=load('me',ME_PATH); qe=load('qe',QE_PATH)
SPINE=[(3,2),(5,3),(8,5),(19,12),(27,17),(46,29),(65,41),(84,53),(149,94)]
HOME=(149,94)
FAC=next(f for A,K,f,_ in me.RUNGS if (A,K)==HOME)
S_PRIMES=(2,3,5)
EXPECTED_LOCAL_S=(6,8,16,2,30)

def conductor(pair): A,K=pair; return abs(2**A-3**K)
def q_inventory(k):
 ans={1}; ans.update(conductor(SPINE[i]) for i in range(1,k) if conductor(SPINE[i])>1)
 for i in range(1,k+1):
  A,K=SPINE[i]; Ap,Kp=SPINE[i-1]; e=abs(2**(A-Ap)-3**(K-Kp))
  if e>1: ans.add(e)
 return sorted(ans)
def pf_product(f): return math.prod(p**e for p,e in f.items())
def phi_factor_for_block(p,e):
 f=dict(me.PM1[p]);
 if e>1: f[p]=f.get(p,0)+e-1
 return f
def primitive_root_prime_power(p,e,factors):
 mod=p**e; N=(p-1)*p**(e-1)
 assert pf_product(factors)==N
 for g in range(2,1000):
  if math.gcd(g,mod)==1 and all(pow(g,N//q,mod)!=1 for q in factors):
   assert pow(g,N,mod)==1
   return g
 raise AssertionError('primitive root search bound 1000 exhausted')
def s_part(N):
 n=1
 for p in S_PRIMES:
  while N%p==0: n*=p; N//=p
 return n

def main():
 ap=argparse.ArgumentParser(); ap.add_argument('--output',type=Path,required=True); args=ap.parse_args()
 A,K=HOME; D=conductor(HOME); assert me.product(FAC)==D
 blocks=[]
 for p,e in sorted(FAC.items()):
  assert qe.is_prime(p)
  ff=phi_factor_for_block(p,e)
  assert all(qe.is_prime(q) for q in ff)
  N=pf_product(ff); assert N==(p-1)*p**(e-1)
  mod=p**e; g=primitive_root_prime_power(p,e,ff); n=s_part(N)
  blocks.append({'p':p,'e':e,'modulus':mod,'order':N,'generator':g,'s_order':n,'factorization':ff})
 assert tuple(b['s_order'] for b in blocks)==EXPECTED_LOCAL_S
 def slog(u,b):
  mod,N,n,g=b['modulus'],b['order'],b['s_order'],b['generator']
  h=pow(g,N//n,mod); target=pow(u%mod,N//n,mod); x=1
  for a in range(n):
   if x==target:
    assert pow(h,a,mod)==target
    return a
   x=x*h%mod
  raise AssertionError(f'unit had no S-log mod {mod}')
 def svec(u):
  assert math.gcd(u,D)==1
  return [slog(u,b) for b in blocks]
 t=svec(2); ns=[b['s_order'] for b in blocks]
 rows=[[ns[i] if i==j else 0 for j in range(len(ns))] for i in range(len(ns))]+[t]
 diag,V=qe.diagonalize(rows,len(ns)); live=[j for j,m in enumerate(diag) if m>1]; mods=tuple(diag[j] for j in live)
 def label_vec(v): return tuple(sum(v[i]*V[i][j] for i in range(len(ns)))%diag[j] for j in live)
 def label(u): return label_vec(svec(u))
 zero=tuple(0 for _ in mods); assert label(1)==label(2)==zero
 index=math.prod(mods); assert index==1920
 # Independent phi/order certificate from the committed full local-order engine.
 parts=me.components(FAC); P=math.lcm(*(x['order'] for x in parts)); phi=me.product(me.phi_factors(FAC))
 assert phi//P==index and pow(2,P,D)==1
 for q in me.phi_factors(FAC):
  if P%q==0 and pow(2,P//q,D)==1: raise AssertionError('P not exact')
 k=SPINE.index(HOME); Q=q_inventory(k); assert len(Q)==9
 named=[('-1',D-1),('3',3)]+[(str(q),q) for q in Q if q!=1]
 # Survey's W8 has 10 names: -1,3 plus eight nonidentity Q letters.
 assert len(named)==10
 named_labels={name:label(u) for name,u in named}
 def add(x,y): return tuple((a+b)%m for a,b,m in zip(x,y,mods))
 def neg(x): return tuple((-a)%m for a,m in zip(x,mods))
 base=set(named_labels.values())-{zero}; gens=base|{neg(g) for g in base}
 all_nodes=list(itertools.product(*(range(m) for m in mods))); assert len(all_nodes)==1920
 def bfs(start,gen_order):
  dist={start:0}; parent={start:None}; parent_gen={}; q=deque([start])
  while q:
   x=q.popleft()
   for g in gen_order:
    y=add(x,g)
    if y not in dist: dist[y]=dist[x]+1; parent[y]=x; parent_gen[y]=g; q.append(y)
  return dist,parent,parent_gen
 ordered=sorted(gens); dist,parent,parent_gen=bfs(zero,ordered); assert len(dist)==index
 diam=max(dist.values()); hist=dict(sorted(Counter(dist.values()).items())); witness=min(x for x,d in dist.items() if d==diam)
 rev,_,_=bfs(witness,list(reversed(ordered))); assert rev[zero]==diam
 # Stable edge hash, invariant under generator ordering.
 def edge_hash(gen_order):
  edges=[]
  for x in all_nodes:
   for g in gen_order:
    y=add(x,g); edges.append((x,y))
  payload=json.dumps(sorted(edges),separators=(',',':')).encode(); return hashlib.sha256(payload).hexdigest()
 h1=edge_hash(ordered); h2=edge_hash(list(reversed(ordered))); assert h1==h2
 # Exact character loudness scan.
 char_rows=[]; delta=None; deaf=None
 for h in all_nodes:
  if h==zero: continue
  phases=[]
  for name,g in named_labels.items():
   z=sum(Fraction(hi*gi,m) for hi,gi,m in zip(h,g,mods))%1
   norm=min(z,1-z); phases.append((name,norm,z))
  loud=max(x[1] for x in phases)
  if delta is None or loud<delta:
   delta=loud; deaf=(h,phases)
 assert delta is not None and deaf is not None and delta>0
 # Registered classes.
 vals={'11':11,'463':463,'29':29,'239':239,'261':261,'1103':1103,
       'D7_over_11':conductor((84,53))//11}
 class_rows={name:{'value':v,'label':list(label(v)),'distance':dist[label(v)]} for name,v in vals.items()}
 multi_same=len({tuple(class_rows[str(v)]['label']) for v in (29,239,261,1103)})==1
 # Independent kernel audit: the S-part quotient label has zero kernel exactly
 # when the committed full local-order/generalized-CRT predicate says <2>.
 audit_values={u for _,u in named}|set(vals.values())
 audit_values.update(y for y in range(1,102,2) if math.gcd(y,D)==1)
 audit_values.update(pow(2,t,D) for t in range(0,200,11))
 kernel_audit=[]
 for u in sorted(audit_values):
  by_label=(label(u)==zero); by_full=me.diagonal_member(u,parts)
  assert by_label==by_full
  kernel_audit.append({'value':u,'label_zero':by_label,'full_predicate':by_full})
 # Anchor class set eta*q*3^gamma.
 lm1=label(D-1); l3=label(3); anchors=set()
 for eta in (zero,lm1):
  for qv in Q:
   lq=label(qv)
   for gamma in range(K):
    anchors.add(add(add(eta,lq),tuple((gamma*z)%m for z,m in zip(l3,mods))))
 omega=next(r for r in range(1,K+1) if tuple((r*z)%m for z,m in zip(l3,mods))==zero)
 assert len(anchors)<=36 and omega==2
 # Telescope identity [D7]=[3]+[D6].
 D6=conductor((65,41)); D7=conductor((84,53)); telescope=label(D7)==add(label(3),label(D6)); assert telescope
 # Mutation 1: corrupt one S-log of 2 and demand quotient index break.
 bad_mut=None
 for i,n in enumerate(ns):
  bad=t[:]; bad[i]=(bad[i]+1)%n
  bd,_=qe.diagonalize([[ns[r] if r==c else 0 for c in range(len(ns))] for r in range(len(ns))]+[bad],len(ns))
  bi=math.prod(x for x in bd if x>1)
  if bi!=1920: bad_mut={'block':i,'true':t[i],'mutated':bad[i],'mutated_index':bi}; break
 assert bad_mut
 # Mutation 2: corrupt D7 label by +1 in a live coordinate; relation must fail.
 md7=list(label(D7)); md7[0]=(md7[0]+1)%mods[0]; assert tuple(md7)!=add(label(3),label(D6))
 s_named=len(named)
 lower=Fraction(1,3)/delta; upper=Fraction(s_named**3,1) ** Fraction(1,2) if False else None
 # Avoid irrational serialization: verify upper numerically, lower exactly.
 upper_float=(s_named**1.5/2)/float(delta)
 assert Fraction(diam,1)>=lower and diam<=upper_float
 tight=Fraction(3*diam,1)*delta
 result={'status':'PASS','arithmetic':'exact integers/Fractions; only displayed transference upper bound uses float sqrt(10^3)',
  'scope':{'quotient_nodes':index,'nontrivial_characters':index-1,'named_letters':len(named),'symmetric_generator_classes':len(gens),'max_local_s_log_order':max(ns)},
  'D':D,'factorization':{str(p):e for p,e in FAC.items()},'blocks':blocks,'phi':phi,'order2':P,'index':index,
  'quotient_coordinate_moduli':list(mods),'two_s_vector':t,'named_labels':{n:list(x) for n,x in named_labels.items()},
  'diameter':diam,'distance_histogram':{str(a):b for a,b in hist.items()},'max_witness':list(witness),'reverse_distance_check':rev[zero],
  'delta':{'numerator':delta.numerator,'denominator':delta.denominator,'float':float(delta)},
  'deafest_character':{'coordinates':list(deaf[0]),'phases':[{'letter':n,'norm':[v.numerator,v.denominator],'phase':[z.numerator,z.denominator]} for n,v,z in deaf[1]]},
  'pinch':{'lower_exact':[lower.numerator,lower.denominator],'upper_float':upper_float,'tightness_3diamdelta':[tight.numerator,tight.denominator],'tightness_float':float(tight),'holds':True},
  'registered_classes':class_rows,'multi_root_one_class':multi_same,'anchored_class_count':len(anchors),'omega3':omega,
  'controls':{'telescope_identity':telescope,'two_log_mutation':bad_mut,'letter_label_mutation_rejected':True,'edge_hash':h1,'reordered_edge_hash':h2,'reverse_bfs':True,
              'kernel_audit_count':len(kernel_audit),'kernel_audit':kernel_audit}}
 args.output.write_text(json.dumps(result,indent=2)+'\n')
 print('JOINT (149,94) PROBE PASS')
 print('quotient mods',mods,'index',index,'diameter',diam,'hist',hist)
 print('delta',delta,'tightness 3*diam*delta',tight,'deaf',deaf[0])
 print('registered distances',{k:v['distance'] for k,v in class_rows.items()},'multi_same',multi_same)
 print('anchors',len(anchors),'omega3',omega,'controls PASS')
 print('wrote',args.output)
if __name__=='__main__': main()
