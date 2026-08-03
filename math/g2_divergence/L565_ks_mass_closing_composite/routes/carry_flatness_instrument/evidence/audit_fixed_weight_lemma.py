#!/usr/bin/env python3
from __future__ import annotations
import argparse,csv,json,math,time
from pathlib import Path

def Ecanon(g):return (3**g).bit_length()

def arrays(g,E):
 lower=[0]+[Ecanon(t) for t in range(1,g)]+[E]
 F=[[0]*(E+1) for _ in range(g+1)];F[0][0]=1
 for t in range(1,g+1):
  lo=E if t==g else lower[t];hi=E-(g-t);run=0;pref=[0]
  for z in F[t-1]:run+=z;pref.append(run)
  for V in range(lo,hi+1):F[t][V]=pref[V]
 Q=[[0]*(E+1) for _ in range(g+1)];Q[g][E]=1
 tails=[[0]*(E+2) for _ in range(g+1)];tails[g][E]=1
 for V in range(E-1,-1,-1):tails[g][V]=tails[g][V+1]+Q[g][V]
 for t in range(g-1,-1,-1):
  nt=t+1;bar=E if nt==g else lower[nt];hi=E-(g-nt)
  for V in range(E+1):
   lo=max(V+1,bar);Q[t][V]=tails[nt][lo] if lo<=hi else 0
  run=0
  for V in range(E,-1,-1):run+=Q[t][V];tails[t][V]=run
 return lower,F,Q,tails

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--max-g',type=int,default=200);ap.add_argument('--crosscheck',required=True);ap.add_argument('--max-seconds',type=float,default=300);a=ap.parse_args();assert a.max_g==200
 start=time.monotonic();fail=[];cells=0;max_compression=[];computed={}
 for g in range(2,a.max_g+1):
  E=Ecanon(g);lower,F,Q,tails=arrays(g,E);gmax=(0,None)
  for d in range(2,E+1):
   n=d-2
   for k in range(0,min(g-1,n)+1):
    nt=k+1;bar=E if nt==g else lower[nt];hi=E-(g-nt);lo=max(d,bar)
    b=tails[nt][lo] if lo<=hi else 0
    Fdk=sum(F[k][V] for V in range(0,d)) if b else 0
    if not Fdk:continue
    B=math.comb(n,k);K=Fdk*b;P=Fdk*b*b;cells+=1
    if P*Fdk!=K*K:fail.append({'kind':'uniform_identity','g':g,'d':d,'k':k})
    factor=n-k+1
    if Fdk*factor<B:fail.append({'kind':'rotation_lower_bound','g':g,'d':d,'k':k,'F':Fdk,'B':B,'factor':factor})
    if P*B>factor*K*K:fail.append({'kind':'collision_upper_bound','g':g,'d':d,'k':k})
    comp=B/Fdk
    if comp>gmax[0]:gmax=(comp,{'d':d,'k':k,'B':B,'F':Fdk,'factor_bound':factor})
    if 13<=g<=22:computed[(g,d,k)]={'Kdk':K,'Pdk':P,'feasible_codes':Fdk,'binomial_codes':B}
  max_compression.append({'g':g,'max_B_over_F':gmax[0],**(gmax[1] or {})})
  if time.monotonic()-start>a.max_seconds:fail.append({'kind':'timeout','after_g':g});break
 # Cross-check the earlier independent table byte-for-field on exact integers.
 with open(a.crosscheck) as f:
  for r in csv.DictReader(f,delimiter='\t'):
   key=(int(r['g']),int(r['d']),int(r['k']));z=computed.get(key)
   if z is None:fail.append({'kind':'missing_crosscheck_cell','key':key});continue
   for name in ['Kdk','Pdk','feasible_codes','binomial_codes']:
    if z[name]!=int(r[name]):fail.append({'kind':'crosscheck_mismatch','key':key,'field':name,'new':z[name],'old':int(r[name])})
 # Proof metadata records the exact argument the machine identities audit.
 result={'candidate_lemma_survived':not fail,'max_g':a.max_g,'cells_checked':cells,
         'uniform_occupancy_identity':not any(x['kind']=='uniform_identity' for x in fail),
         'rotation_support_bound':not any(x['kind']=='rotation_lower_bound' for x in fail),
         'collision_bound':not any(x['kind']=='collision_upper_bound' for x in fail),
         'crosscheck_ok':not any('crosscheck' in x['kind'] for x in fail),
         'max_compression_by_g':max_compression,'failures':fail,
         'memo':'For fixed (d,k), continuation count is code-independent because the next cumulative sum starts at max(d,ceil(alpha(k+1))); endpoint-d-1 prefixes plus the cycle-minimum rotation give F>=binom(n,k)/(n-k+1). This is polynomial conditional flatness only; the cross-weight Hamming tail remains.',
         'elapsed_seconds':time.monotonic()-start}
 here=Path(__file__).resolve().parent;(here/'lemma_verdict.json').write_text(json.dumps(result,indent=2)+'\n')
 with (here/'compression_table.txt').open('w') as f:
  f.write('g max_B_over_F d k B F factor_bound\n')
  for z in max_compression:
   f.write(f"{z['g']} {z['max_B_over_F']:.12f} {z.get('d')} {z.get('k')} {z.get('B')} {z.get('F')} {z.get('factor_bound')}\n")
 print(json.dumps({k:result[k] for k in ['candidate_lemma_survived','max_g','cells_checked','uniform_occupancy_identity','rotation_support_bound','collision_bound','crosscheck_ok','failures','memo','elapsed_seconds']},indent=2))
if __name__=='__main__':main()
