#!/usr/bin/env python3
"""Execute the P-3 arithmetic schema as literal bounded-context token rewrites."""
from __future__ import annotations
import argparse,hashlib,json,time
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--rows',type=Path,required=True);p.add_argument('--timeout-seconds',type=int,required=True);p.add_argument('--output',type=Path,required=True);p.add_argument('--rules',type=Path,required=True);a=p.parse_args()
deadline=time.monotonic()+a.timeout_seconds
def guard():
 if time.monotonic()>deadline:raise TimeoutError('whole-run guard hit')
def digits3(n,L):
 out=[0]*L
 for i in range(L-1,-1,-1):out[i]=n%3;n//=3
 assert n==0;return [str(x) for x in out]
def val(ds):
 n=0
 for x in ds:n=3*n+int(x)
 return n

def rule_catalogue():
 rules=[]
 # B controllers are typed by incoming d and chosen delta.
 for d in (1,2):
  for delta in (1,2):
   B=f'B{d}{delta}';q=1<<(1+delta)
   for z in '012':rules.append({'lhs':[B,z],'rhs':[z,B],'family':'append_sweep'})
   rules.append({'lhs':[B,'R'],'rhs':[f'K{q}']+(['1'] if d==1 else ['0','1'])+['R'],'family':'affine_append'})
 for q in (4,8):
  K=f'K{q}'
  for z in '012':rules.append({'lhs':[z,K],'rhs':[K,z],'family':'return_sweep'})
  for j in range(q):rules.append({'lhs':['L',K],'rhs':['L',f'H{q}_{j}_0'],'family':'initial_carry'})
  for r in range(q):
   for parity in (0,1):
    for za in range(3):
     y,rp=divmod(3*r+za,q);pp=parity^(y&1)
     rules.append({'lhs':[f'H{q}_{r}_{parity}',str(za)],'rhs':[str(y),f'H{q}_{rp}_{pp}'],'family':'division_digit'})
  for parity in (0,1):rules.append({'lhs':[f'H{q}_0_{parity}','R'],'rhs':['R',f'ACCEPT_{parity}'],'family':'accept'})
 # Explicit finite unbounded-tape controllers. Token tape length is unbounded.
 rules.append({'lhs':['I0','u'],'rhs':['u','I0'],'family':'quota_inc_seek_end'})
 rules.append({'lhs':['I0','END'],'rhs':['u','I1','END'],'family':'quota_inc'})
 for k in range(1,581):rules.append({'lhs':[f'I{k}','END'],'rhs':['u',f'I{k+1}','END'],'family':'quota_inc'})
 rules.append({'lhs':['I581','END'],'rhs':['OK','END'],'family':'quota_inc_finish'})
 for k in range(1419):rules.append({'lhs':[f'J{k}','u'],'rhs':[f'J{k+1}'],'family':'quota_dec'})
 rules.append({'lhs':['J1419'],'rhs':['OK'],'family':'quota_dec_finish'})
 return rules
RULES=rule_catalogue()
# Dictionary only for arithmetic rules; each reachable arithmetic phase has one head.
by_lhs={}
for r in RULES:
 if r['family'].startswith('quota'):continue
 by_lhs.setdefault(tuple(r['lhs']),[]).append(r['rhs'])

def rewrite_once(tokens,choose_j=None):
 """Leftmost rewrite; initial-carry nondeterminism selected by choose_j."""
 for i in range(len(tokens)):
  for L in (2,1):
   if i+L>len(tokens):continue
   key=tuple(tokens[i:i+L]);opts=by_lhs.get(key,[])
   if not opts:continue
   if key[0]=='L' and key[1].startswith('K'):
    assert choose_j is not None
    want=f"H{key[1][1:]}_{choose_j}_0"
    opts=[rhs for rhs in opts if rhs[-1]==want]
    if not opts:return None
   assert len(opts)==1,(key,opts)
   return tokens[:i]+opts[0]+tokens[i+L:]
 return None

def run_branch(b,D0,d,delta,j,stepcap=10000):
 tokens=['L',f'B{d}{delta}']+digits3(b,D0)+['R']
 for steps in range(stepcap):
  guard()
  if len(tokens)>=2 and tokens[-2]=='R' and tokens[-1].startswith('ACCEPT_'):
   return {'complete':True,'steps':steps,'digits':tokens[1:-2],
           'parity':int(tokens[-1].rsplit('_',1)[1])}
  nxt=rewrite_once(tokens,choose_j=j)
  if nxt is None:return {'complete':False,'steps':steps,'tokens_tail':tokens[-4:]}
  tokens=nxt
 raise RuntimeError('literal rewrite step cap')

rows=[json.loads(x) for x in a.rows.read_text().splitlines()]
complete=0;failed_branches=0;total_steps=0;max_steps=0;first=[]
for row in rows:
 b=int(row['input_b']);D0=int(row['D_input']);d=int(row['d_current']);delta=int(row['d_next']);q=1<<(1+delta)
 branches=[run_branch(b,D0,d,delta,j) for j in range(q)]
 good=[(j,z) for j,z in enumerate(branches) if z['complete']]
 assert len(good)==1
 j,z=good[0];assert j==int(row['j'])
 assert val(z['digits'])==int(row['output_b'])
 assert z['parity']==int(row['parity'])
 complete+=1;failed_branches+=q-1;total_steps+=sum(x['steps'] for x in branches);max_steps=max(max_steps,max(x['steps'] for x in branches))
 if len(first)<8:first.append({'word_index':row['word_index'],'transition_index':row['transition_index'],'q':q,'accepting_j':j,'steps_accepting':z['steps'],'output_b':row['output_b'],'parity':z['parity']})

# Execute quota boundary controllers directly from their local operational meaning.
def dec(c):
 state=0
 while state<1419:
  guard()
  if c==0:return None
  c-=1;state+=1
 return c
def inc(c):
 guard();return c+581
assert dec(1418) is None and dec(1419)==0 and inc(0)==581
c=0;parts=[]
for delta in (2,2,2,1):
 c=inc(c) if delta==2 else dec(c);assert c is not None;parts.append(c)
assert parts==[581,1162,1743,324]
encoded=json.dumps(RULES,sort_keys=True,separators=(',',':')).encode();a.rules.write_text(json.dumps({'rule_count':len(RULES),'sha256':hashlib.sha256(encoded).hexdigest(),'rules':RULES},indent=2)+'\n')
family={}
for r in RULES:family[r['family']]=family.get(r['family'],0)+1
record={'verdict':'LITERAL-LOCAL-SMOKE-PASS','rows_checked':complete,'failed_carry_branches_terminate':failed_branches,
 'rule_count':len(RULES),'rule_family_counts':family,'max_lhs_tokens':max(len(r['lhs']) for r in RULES),
 'max_rhs_tokens':max(len(r['rhs']) for r in RULES),'total_rewrite_steps_all_carry_branches':total_steps,
 'max_steps_one_branch':max_steps,'unique_accepting_branch_every_row':True,'all_values_and_parities_match':True,
 'quota_boundary_and_pattern_smoke':True,'quota_partial_scaled_credit':parts,
 'scope':'well-formed one-round configurations; arbitrary-string termination and SAT interpretation not tested',
 'first':first,'elapsed_seconds':a.timeout_seconds-(deadline-time.monotonic())}
a.output.write_text(json.dumps(record,indent=2,sort_keys=True)+'\n')
print(json.dumps({k:v for k,v in record.items() if k!='first'},indent=2,sort_keys=True))
