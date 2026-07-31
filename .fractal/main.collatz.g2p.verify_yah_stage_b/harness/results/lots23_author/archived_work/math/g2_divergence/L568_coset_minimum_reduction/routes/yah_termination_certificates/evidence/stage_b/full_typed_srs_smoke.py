#!/usr/bin/env python3
"""Generate and execute the complete well-formed typed P-3 SRS handoff."""
from __future__ import annotations
import argparse,hashlib,json,time
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--rows',type=Path,required=True);p.add_argument('--timeout-seconds',type=int,required=True);p.add_argument('--output',type=Path,required=True);p.add_argument('--rules',type=Path,required=True);a=p.parse_args();deadline=time.monotonic()+a.timeout_seconds
def guard():
 if time.monotonic()>deadline:raise TimeoutError('whole-run guard')
def digits3(n,L):
 z=[0]*L
 for i in range(L-1,-1,-1):z[i]=n%3;n//=3
 assert n==0;return [str(x) for x in z]
def val(ds):
 n=0
 for x in ds:n=3*n+int(x)
 return n

def catalogue():
 R=[]
 # dynamic next-depth choice
 for d in (1,2):
  for delta in (1,2):R.append({'lhs':['L',f'S{d}'],'rhs':['L',f'B{d}{delta}'],'family':'depth_choice','choice':delta})
 for d in (1,2):
  for delta in (1,2):
   B=f'B{d}{delta}';q=1<<(1+delta)
   for z in '012':R.append({'lhs':[B,z],'rhs':[z,B],'family':'append_sweep'})
   R.append({'lhs':[B,'R'],'rhs':[f'K{q}']+(['1'] if d==1 else ['0','1'])+['R'],'family':'affine_append'})
 for q,delta in ((4,1),(8,2)):
  for z in '012':R.append({'lhs':[z,f'K{q}'],'rhs':[f'K{q}',z],'family':'return_sweep'})
  for j in range(q):R.append({'lhs':['L',f'K{q}'],'rhs':['L',f'H{q}_{j}_0'],'family':'initial_carry','choice':j})
  for r in range(q):
   for p0 in (0,1):
    for z in range(3):
     y,rp=divmod(3*r+z,q);pp=p0^(y&1)
     R.append({'lhs':[f'H{q}_{r}_{p0}',str(z)],'rhs':[str(y),f'H{q}_{rp}_{pp}'],'family':'division_digit'})
  for p0 in (0,1):R.append({'lhs':[f'H{q}_0_{p0}','R'],'rhs':['R',f'A{delta}{p0}'],'family':'accept'})
 # Even A10/A20 deliberately have no rules: parity fire terminates.
 R.append({'lhs':['A21','C'],'rhs':['C','I0'],'family':'odd_to_quota'})
 R.append({'lhs':['A11','C'],'rhs':['C','J0'],'family':'odd_to_quota'})
 R.append({'lhs':['I0','u'],'rhs':['u','I0'],'family':'quota_inc_seek'})
 R.append({'lhs':['I0','E'],'rhs':['u','I1','E'],'family':'quota_inc'})
 for k in range(1,581):R.append({'lhs':[f'I{k}','E'],'rhs':['u',f'I{k+1}','E'],'family':'quota_inc'})
 R.append({'lhs':['I581','E'],'rhs':['BACK2','E'],'family':'quota_inc_finish'})
 for k in range(1419):R.append({'lhs':[f'J{k}','u'],'rhs':[f'J{k+1}'],'family':'quota_dec'})
 R.append({'lhs':['J1419'],'rhs':['BACK1'],'family':'quota_dec_finish'})
 for delta in (1,2):
  back=f'BACK{delta}'
  for z in ('0','1','2','R','C','u'):R.append({'lhs':[z,back],'rhs':[back,z],'family':'back_sweep'})
  R.append({'lhs':['L',back],'rhs':['L',f'S{delta}'],'family':'round_handoff'})
 return R
RULES=catalogue();by={}
for r in RULES:by.setdefault(tuple(r['lhs']),[]).append(r)
def step(tok,delta,j):
 for i in range(len(tok)):
  for L in (2,1):
   key=tuple(tok[i:i+L]);opts=by.get(key,[])
   if not opts:continue
   if key[0]=='L' and key[1].startswith('S'):
    opts=[r for r in opts if r.get('choice')==delta]
   elif key[0]=='L' and key[1].startswith('K'):
    opts=[r for r in opts if r.get('choice')==j]
   assert len(opts)==1,(key,len(opts),delta,j)
   r=opts[0];return tok[:i]+r['rhs']+tok[i+L:]
 return None

def run(row,c,cap=200000):
 b=int(row['input_b']);D=int(row['D_input']);d=int(row['d_current']);delta=int(row['d_next']);j=int(row['j'])
 tok=['L',f'S{d}']+digits3(b,D)+['R','C']+['u']*c+['E'];initial=list(tok)
 for n in range(cap):
  guard()
  # A new boundary after at least one rewrite.
  if n and len(tok)>2 and tok[0]=='L' and tok[1]==f'S{delta}':return {'kind':'boundary','steps':n,'tokens':tok}
  # even terminal or insufficient-counter stuck
  nxt=step(tok,delta,j)
  if nxt is None:return {'kind':'stuck','steps':n,'tokens':tok,'initial':initial}
  tok=nxt
 raise RuntimeError('step cap')

rows=[json.loads(x) for x in a.rows.read_text().splitlines()];odd=even=blocked=0;steps=0;mx=0;first=[]
for row in rows:
 delta=int(row['d_next']);parity=int(row['parity']);c=0 if delta==2 else 1419
 z=run(row,c);steps+=z['steps'];mx=max(mx,z['steps'])
 if parity:
  assert z['kind']=='boundary',z['tokens'][-5:]
  tok=z['tokens'];ri=tok.index('R');ci=tok.index('C');
  out=tok[2:ri];assert val(out)==int(row['output_b'])
  assert tok[1]==f'S{delta}' and ri==2+int(row['D_output'])
  newc=tok[ci+1:-1].count('u');assert newc==(581 if delta==2 else 0)
  odd+=1
  if delta==1:
   zz=run(row,1418);assert zz['kind']=='stuck' and 'J1418' in zz['tokens'];blocked+=1
 else:
  assert z['kind']=='stuck' and f'A{delta}0' in z['tokens'];even+=1
 if len(first)<8:first.append({'word_index':row['word_index'],'transition_index':row['transition_index'],'parity':parity,'delta':delta,'kind':z['kind'],'steps':z['steps']})
raw=json.dumps(RULES,sort_keys=True,separators=(',',':')).encode();a.rules.write_text(json.dumps({'count':len(RULES),'sha256':hashlib.sha256(raw).hexdigest(),'rules':RULES},indent=2)+'\n')
fam={}
for r in RULES:fam[r['family']]=fam.get(r['family'],0)+1
rec={'verdict':'TYPED-HANDOFF-SMOKE-PASS','rows_checked':len(rows),'odd_boundaries_recreated':odd,'even_fire_terminals':even,
 'insufficient_d1_boundaries_blocked':blocked,'rules':len(RULES),'family_counts':fam,
 'max_lhs_tokens':max(map(lambda r:len(r['lhs']),RULES)),'max_rhs_tokens':max(map(lambda r:len(r['rhs']),RULES)),
 'total_steps_passing_rows':steps,'max_steps_passing_row':mx,'well_formed_type_preserved_on_all_odd_rows':True,
 'scope':'complete handoff on well-formed rows; malformed-string type introduction and dynamic termination unproved',
 'first':first,'elapsed_seconds':a.timeout_seconds-(deadline-time.monotonic())}
a.output.write_text(json.dumps(rec,indent=2,sort_keys=True)+'\n');print(json.dumps({k:v for k,v in rec.items() if k!='first'},indent=2,sort_keys=True))
