#!/usr/bin/env python3
"""Faithfulness smoke test for RULE_SCHEMA.md on the fresh stage-(a) rows."""
from __future__ import annotations
import argparse,json,time
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--rows',type=Path,required=True);p.add_argument('--timeout-seconds',type=int,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
deadline=time.monotonic()+a.timeout_seconds
def guard():
 if time.monotonic()>deadline: raise TimeoutError('whole-run guard hit')
def digits3(n,length):
 ds=[0]*length
 for i in range(length-1,-1,-1): ds[i]=n%3;n//=3
 assert n==0
 return ds
def value3(ds):
 n=0
 for x in ds:n=3*n+x
 return n
def division(ds,q,j):
 r=j;p=0;out=[]
 for digit in ds:
  u=3*r+digit;y,r=divmod(u,q)
  assert 0<=y<=2
  out.append(y);p^=y&1
 return out,r,p

def accepted(ds,q):
 acc=[]
 for j in range(q):
  out,r,p=division(ds,q,j)
  if r==0:acc.append((j,out,p))
 return acc

# Exhaust the finite digit-rule table described on paper.
rule_table=[]
for q in (4,8):
 for r in range(q):
  for parity in (0,1):
   for digit in (0,1,2):
    u=3*r+digit;y,rp=divmod(u,q);pp=parity^(y&1)
    assert y in (0,1,2) and 0<=rp<q
    rule_table.append((q,r,parity,digit,y,rp,pp))
assert len(rule_table)==72

rows=[json.loads(line) for line in a.rows.read_text().splitlines()]
checks=0; plus_mutations=0; unique=0; first=[]
for row in rows:
 guard()
 b=int(row['input_b']);D0=int(row['D_input']);D1=int(row['D_output'])
 d=int(row['d_current']);delta=int(row['d_next']);q=1<<(1+delta)
 inp=digits3(b,D0)
 appended=inp+([1] if d==1 else [0,1])
 assert len(appended)==D1
 A=value3(appended)
 assert A==3**d*b+1==int(row['A']) and 0<A<3**D1
 acc=accepted(appended,q)
 assert len(acc)==1
 j,out,parity=acc[0]; unique+=1
 b1=value3(out)
 assert j==int(row['j'])
 assert b1==int(row['output_b'])==int(row['direct_output_b'])
 assert parity==int(row['parity'])==b1%2
 assert 0<b1<3**D1
 # Deleting +1: append d zeros, then take its unique canonical branch.
 mut=inp+[0]*d
 macc=accepted(mut,q); assert len(macc)==1
 mb=value3(macc[0][1])
 if mb!=b1: plus_mutations+=1
 if len(first)<8:first.append({'word_index':row['word_index'],'transition_index':row['transition_index'],
   'D0':D0,'D1':D1,'d':d,'delta':delta,'q':q,'j':j,'input_b':str(b),'output_b':str(b1),
   'parity':parity,'ternary_input':''.join(map(str,inp)),'ternary_output':''.join(map(str,out))})
 checks+=1

# Exact unbounded-counter interface smoke (finite values only; tape capacity is not capped).
def quota_step(c,delta):
 if delta==2:return c+581
 return None if c<1419 else c-1419
assert quota_step(1418,1) is None
assert quota_step(1419,1)==0
assert quota_step(0,2)==581
c=0; partial=[]
for delta in (2,2,2,1):
 c=quota_step(c,delta); assert c is not None; partial.append(c)
assert partial==[581,1162,1743,324]
assert c*5==1620

all_ok=(checks==2360 and unique==checks and plus_mutations==checks)
verdict='SCHEMA-DRAFTED-FENCE-LEGAL' if all_ok else 'INCOMPLETE'
record={'verdict':verdict,'registered_rows':len(rows),'rows_checked':checks,
 'finite_digit_transition_rules':len(rule_table),'unique_accepting_carry_rows':unique,
 'deleted_plus_one_output_mismatches':plus_mutations,
 'all_output_values_and_parities_match':all_ok,
 'quota_smoke':{'insufficient_1418_blocks':True,'exact_1419_to_zero':True,
                'pattern_2221_partial_scaled_credit':partial,'pattern_net_raw_credit':c*5},
 'fence':{'stores_modulus_as_ternary_word_length':True,'constructs_binary_3_power':False,
          'carry_states_max':7,'quota_tape_bounded':False},
 'scope':'one-round schema faithfulness on registered stage-a domain; no SAT or termination certificate',
 'first_rows':first,'elapsed_seconds':a.timeout_seconds-(deadline-time.monotonic())}
a.output.write_text(json.dumps(record,indent=2,sort_keys=True)+'\n')
print(json.dumps({k:v for k,v in record.items() if k!='first_rows'},indent=2,sort_keys=True))
raise SystemExit(0 if verdict=='SCHEMA-DRAFTED-FENCE-LEGAL' else 2)
