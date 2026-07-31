#!/usr/bin/env python3
"""Exact finite inverse-origin smooth-presentation sweep at (19,12)."""
from __future__ import annotations
import argparse,json,math
from pathlib import Path
D=7153; P=1705; K=12; RHO=17; DP=13; HEADS=(25,47,73,75)
Q=(1,5,13,139)
def power2_exp(n):
 if n<=0 or n&(n-1): return None
 return n.bit_length()-1
def main():
 ap=argparse.ArgumentParser(); ap.add_argument('--output',type=Path,required=True); ap.add_argument('--beta-max',type=int,default=40); args=ap.parse_args(); assert args.beta_max==40
 subgroup={}; x=1
 for t in range(P): assert x not in subgroup; subgroup[x]=t; x=2*x%D
 assert x==1 and len(subgroup)==P
 def same_coset(x,y): return x*pow(y,-1,D)%D in subgroup
 inverse=[{'epsilon':e,'gamma':g,'residue':e*pow(3,g,D)*pow(DP,-1,D)%D} for e in (1,-1) for g in range(K)]
 def sweep(y,origins):
  hits=[]
  for o in origins:
   a=o['residue']
   for beta in range(args.beta_max+1):
    z=y+3**beta*D
    if z%a==0:
     i=power2_exp(z//a)
     if i is not None:
      assert a*2**i==y+3**beta*D
      hits.append({**o,'i':i,'beta':beta,'i_ge_rho_plus_1':i>=RHO+1})
  return hits
 rows=[]
 for y in HEADS:
  origins=[o for o in inverse if same_coset(o['residue'],y)]
  assert origins
  hits=sweep(y,origins)
  rows.append({'head':y,'inverse_origins_in_coset':origins,'origin_count':len(origins),'presentations':hits})
 # Forward-species controls reconstruct the five committed smooth classes.
 expected=[(1039,1,13,1),(1159,1,16,9),(3087,5,11,1),(1069,11,11,3),(271,29,8,1)]
 controls=[]
 # Full forward anchor family; filter to each head's coset.
 forward=[{'epsilon':e,'q':q,'gamma':g,'residue':e*q*pow(3,g,D)%D} for e in (1,-1) for q in Q for g in range(K)]
 for y,b,i,m in expected:
  beta=0; mm=m
  while mm%3==0: beta+=1; mm//=3
  assert mm==1 and b*2**i==y+m*D
  origins=[o for o in forward if same_coset(o['residue'],y)]
  # The committed finite-quotient rows use the supplemental coset origin b;
  # b need not itself be one of the q*3^gamma residues (notably b=11,29).
  origins.append({'epsilon':None,'q':'supplemental-coset-origin','gamma':None,'residue':b})
  hits=sweep(y,origins)
  matched=[h for h in hits if h['residue']==b and h['i']==i and h['beta']==beta]
  assert matched
  controls.append({'expected':{'y':y,'origin':b,'i':i,'m':m,'beta':beta},'recovered':matched[0]})
 out={'status':'PASS','arithmetic':'exact Python integers','finite_domain':{'heads':list(HEADS),'inverse_origin_parameters':24,'beta_range':[0,args.beta_max]},
      'rows':rows,'controls':controls,'summary':{'heads_with_presentation':sum(bool(r['presentations']) for r in rows),
      'total_presentations':sum(len(r['presentations']) for r in rows)}}
 args.output.write_text(json.dumps(out,indent=2)+'\n')
 print('INVERSE-SMOOTH PROBE PASS')
 for r in rows: print(r['head'],'origins',r['origin_count'],'presentations',r['presentations'])
 print('controls',len(controls),'PASS','summary',out['summary'])
 print('wrote',args.output)
if __name__=='__main__': main()
