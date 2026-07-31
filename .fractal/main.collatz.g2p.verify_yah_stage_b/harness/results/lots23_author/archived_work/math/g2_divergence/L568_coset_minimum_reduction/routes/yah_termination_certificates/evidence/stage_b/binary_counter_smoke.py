#!/usr/bin/env python3
"""Literal local transducers for +581 and conditional -1419 on an unbounded binary tape."""
from __future__ import annotations
import argparse,hashlib,json,random,time
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--timeout-seconds',type=int,required=True);p.add_argument('--output',type=Path,required=True);p.add_argument('--rules',type=Path,required=True);a=p.parse_args();deadline=time.monotonic()+a.timeout_seconds
def guard():
 if time.monotonic()>deadline:raise TimeoutError

def rules_for(op,k,prefix,back):
 bits=[(k>>i)&1 for i in range(k.bit_length())];R=[]
 for i,kb in enumerate(bits):
  for carry in (0,1):
   for xb in (0,1):
    if op=='add':
     s=xb+kb+carry;yb=s&1;co=s>>1
    else:
     s=xb-kb-carry;yb=s&1;co=1 if s<0 else 0
    R.append({'lhs':[f'{prefix}{i}_{carry}',f'c{xb}'],'rhs':[f'c{yb}',f'{prefix}{i+1}_{co}'],'family':op+'_fixed'})
 n=len(bits)
 # constant exhausted
 R.append({'lhs':[f'{prefix}{n}_0'],'rhs':[back],'family':op+'_finish'})
 if op=='add':
  R.append({'lhs':[f'{prefix}{n}_1','c0'],'rhs':['c1',back],'family':'add_carry_clear'})
  R.append({'lhs':[f'{prefix}{n}_1','c1'],'rhs':['c0',f'{prefix}{n}_1'],'family':'add_carry_propagate'})
  R.append({'lhs':[f'{prefix}{n}_1','E'],'rhs':['c1',back,'E'],'family':'add_extend'})
 else:
  R.append({'lhs':[f'{prefix}{n}_1','c1'],'rhs':['c0',back],'family':'sub_borrow_clear'})
  R.append({'lhs':[f'{prefix}{n}_1','c0'],'rhs':['c1',f'{prefix}{n}_1'],'family':'sub_borrow_propagate'})
  # no rule at E with borrow 1: exact underflow block
 return R
R=rules_for('add',581,'A','BACK2')+rules_for('sub',1419,'S','BACK1')
by={tuple(r['lhs']):r['rhs'] for r in R}
def bits(c):
 L=max(11,c.bit_length());return [f'c{(c>>i)&1}' for i in range(L)]
def number(tok):
 bs=[x for x in tok if x in ('c0','c1')]
 return sum((1 if x=='c1' else 0)<<i for i,x in enumerate(bs))
def run(c,op):
 tok=[('A0_0' if op=='add' else 'S0_0')]+bits(c)+['E']
 for st in range(10000):
  guard()
  if 'BACK1' in tok or 'BACK2' in tok:return {'accept':True,'value':number(tok),'steps':st}
  nxt=None
  for i in range(len(tok)):
   for L in (2,1):
    rhs=by.get(tuple(tok[i:i+L]))
    if rhs is not None:nxt=tok[:i]+rhs+tok[i+L:];break
   if nxt is not None:break
  if nxt is None:return {'accept':False,'value':None,'steps':st,'tail':tok[-4:]}
  tok=nxt
 raise RuntimeError
checked=0;maxsteps=0
controls=list(range(20001));rng=random.Random(20260731);controls += [rng.getrandbits(256) for _ in range(200)]
for c in controls:
 z=run(c,'add');assert z['accept'] and z['value']==c+581
 y=run(c,'sub');assert y['accept']==(c>=1419)
 if y['accept']:assert y['value']==c-1419
 checked+=1;maxsteps=max(maxsteps,z['steps'],y['steps'])
raw=json.dumps(R,sort_keys=True,separators=(',',':')).encode();a.rules.write_text(json.dumps({'count':len(R),'sha256':hashlib.sha256(raw).hexdigest(),'rules':R},indent=2)+'\n')
rec={'verdict':'BINARY-COUNTER-COMPRESSION-PASS','rules':len(R),'fixed_constants':{'add':581,'conditional_subtract':1419},
 'counter_values_checked':checked,'exhaustive_range':[0,20000],'large_256_bit_controls':200,'max_steps':maxsteps,
 'subtraction_accepts_iff_ge_1419':True,'tape_unbounded':True,'max_lhs_tokens':max(len(r['lhs']) for r in R),
 'max_rhs_tokens':max(len(r['rhs']) for r in R),'elapsed_seconds':a.timeout_seconds-(deadline-time.monotonic())}
a.output.write_text(json.dumps(rec,indent=2,sort_keys=True)+'\n');print(json.dumps(rec,indent=2,sort_keys=True))
