#!/usr/bin/env python3
"""Integrate the 91-rule binary counter into the complete typed arithmetic SRS."""
from __future__ import annotations
import argparse,hashlib,json,time
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--rows',type=Path,required=True);p.add_argument('--typed-arithmetic-rules',type=Path,required=True);p.add_argument('--counter-rules',type=Path,required=True);p.add_argument('--timeout-seconds',type=int,required=True);p.add_argument('--output',type=Path,required=True);p.add_argument('--rules',type=Path,required=True);a=p.parse_args();deadline=time.monotonic()+a.timeout_seconds
def guard():
 if time.monotonic()>deadline:raise TimeoutError
def digits3(n,L):
 z=[0]*L
 for i in range(L-1,-1,-1):z[i]=n%3;n//=3
 assert n==0;return [str(x) for x in z]
def val3(ds):
 n=0
 for x in ds:n=3*n+int(x)
 return n
def cbits(c):
 L=max(11,c.bit_length());return [f'c{(c>>i)&1}' for i in range(L)]
def cval(ds):return sum((x=='c1')<<i for i,x in enumerate(ds))
old=json.loads(a.typed_arithmetic_rules.read_text())['rules']
keep={'depth_choice','append_sweep','affine_append','return_sweep','initial_carry','division_digit','accept'}
R=[r for r in old if r['family'] in keep]
R += [{'lhs':['A21','C'],'rhs':['C','A0_0'],'family':'odd_to_binary_quota'},
      {'lhs':['A11','C'],'rhs':['C','S0_0'],'family':'odd_to_binary_quota'}]
R += json.loads(a.counter_rules.read_text())['rules']
for delta in (1,2):
 for z in ('0','1','2','R','C','c0','c1'):
  R.append({'lhs':[z,f'BACK{delta}'],'rhs':[f'BACK{delta}',z],'family':'back_sweep'})
 R.append({'lhs':['L',f'BACK{delta}'],'rhs':['L',f'S{delta}'],'family':'round_handoff'})
by={}
for r in R:by.setdefault(tuple(r['lhs']),[]).append(r)
def step(tok,delta,j):
 for i in range(len(tok)):
  for L in (2,1):
   opts=by.get(tuple(tok[i:i+L]),[])
   if not opts:continue
   key=tuple(tok[i:i+L])
   if len(key)==2 and key[0]=='L' and key[1] in ('S1','S2'):opts=[r for r in opts if r.get('choice')==delta]
   elif len(key)==2 and key[0]=='L' and key[1].startswith('K'):opts=[r for r in opts if r.get('choice')==j]
   assert len(opts)==1,(key,len(opts));r=opts[0];return tok[:i]+r['rhs']+tok[i+L:]
 return None
def run(row,c,cap=10000):
 b=int(row['input_b']);D=int(row['D_input']);d=int(row['d_current']);delta=int(row['d_next']);j=int(row['j'])
 tok=['L',f'S{d}']+digits3(b,D)+['R','C']+cbits(c)+['E']
 for n in range(cap):
  guard()
  if n and tok[:2]==['L',f'S{delta}']:return {'kind':'boundary','steps':n,'tokens':tok}
  nxt=step(tok,delta,j)
  if nxt is None:return {'kind':'stuck','steps':n,'tokens':tok}
  tok=nxt
 raise RuntimeError
rows=[json.loads(x) for x in a.rows.read_text().splitlines()];odd=even=blocked=0;steps=0;mx=0
for row in rows:
 delta=int(row['d_next']);parity=int(row['parity']);c=0 if delta==2 else 1419
 z=run(row,c);steps+=z['steps'];mx=max(mx,z['steps'])
 if parity:
  assert z['kind']=='boundary';tok=z['tokens'];ri=tok.index('R');ci=tok.index('C');assert val3(tok[2:ri])==int(row['output_b']);assert ri==2+int(row['D_output']);newc=cval(tok[ci+1:-1]);assert newc==(581 if delta==2 else 0);odd+=1
  if delta==1:
   zz=run(row,1418);assert zz['kind']=='stuck' and 'S11_1' in zz['tokens'];blocked+=1
 else:
  assert z['kind']=='stuck' and f'A{delta}0' in z['tokens'];even+=1
raw=json.dumps(R,sort_keys=True,separators=(',',':')).encode();a.rules.write_text(json.dumps({'count':len(R),'sha256':hashlib.sha256(raw).hexdigest(),'rules':R},indent=2)+'\n')
fam={}
for r in R:fam[r['family']]=fam.get(r['family'],0)+1
rec={'verdict':'COMPACT-TYPED-SRS-SMOKE-PASS','rules':len(R),'rule_reduction_from_unary':2133-len(R),'family_counts':fam,
 'rows_checked':len(rows),'odd_boundaries_recreated':odd,'even_fire_terminals':even,'insufficient_d1_blocks':blocked,
 'all_values_parities_capitals_match':True,'max_lhs_tokens':max(len(r['lhs']) for r in R),'max_rhs_tokens':max(len(r['rhs']) for r in R),
 'total_steps':steps,'max_steps_row':mx,'counter_tape_unbounded':True,'scope':'well-formed typed handoff; no termination interpretation',
 'elapsed_seconds':a.timeout_seconds-(deadline-time.monotonic())}
a.output.write_text(json.dumps(rec,indent=2,sort_keys=True)+'\n');print(json.dumps(rec,indent=2,sort_keys=True))
