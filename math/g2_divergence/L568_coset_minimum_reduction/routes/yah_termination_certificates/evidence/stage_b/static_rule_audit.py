#!/usr/bin/env python3
"""Mechanical syntactic audit for the arbitrary-string controller factorization."""
from __future__ import annotations
import argparse,json,re
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--rules',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();R=json.loads(a.rules.read_text())['rules']
def ctrl(t):
 return bool(re.fullmatch(r'(?:S[12]|B[12][12]|K[48]|H[48]_\d+_[01]|A[12][01]|[AS]\d+_[01]|BACK[12])',t))
fails=[];families={};controllers=set()
for i,r in enumerate(R):
 families[r['family']]=families.get(r['family'],0)+1
 lc=[x for x in r['lhs'] if ctrl(x)];rc=[x for x in r['rhs'] if ctrl(x)];controllers.update(lc+rc)
 if len(lc)!=1 or len(rc)!=1:fails.append({'rule':i,'kind':'controller_count','lhs':r['lhs'],'rhs':r['rhs'],'lc':lc,'rc':rc})
 for m in ('L','R','C','E'):
  if r['lhs'].count(m)!=r['rhs'].count(m):fails.append({'rule':i,'kind':'marker_count','marker':m,'lhs':r['lhs'],'rhs':r['rhs']})
 if lc and lc[0] in ('S1','S2') and r['family']!='depth_choice':fails.append({'rule':i,'kind':'S_leaves_wrong_family'})
 if rc and rc[0] in ('S1','S2') and r['family']!='round_handoff':fails.append({'rule':i,'kind':'S_created_wrong_family'})
 if r['family']=='depth_choice' and not (len(r['lhs'])==2 and r['lhs'][0]=='L' and r['lhs'][1] in ('S1','S2')):fails.append({'rule':i,'kind':'bad_depth_context'})
 if r['family']=='round_handoff' and not (r['lhs'][0]=='L' and r['rhs'][0]=='L'):fails.append({'rule':i,'kind':'bad_handoff_context'})
# Family-level registered movement/progress checks.
for i,r in enumerate(R):
 f=r['family'];lhs=r['lhs'];rhs=r['rhs']
 if f=='append_sweep' and not (ctrl(lhs[0]) and lhs[1] in '012' and rhs==[lhs[1],lhs[0]]):fails.append({'rule':i,'kind':'append_direction'})
 if f=='return_sweep' and not (lhs[0] in '012' and ctrl(lhs[1]) and rhs==[lhs[1],lhs[0]]):fails.append({'rule':i,'kind':'return_direction'})
 if f=='back_sweep' and not (ctrl(lhs[1]) and rhs==[lhs[1],lhs[0]]):fails.append({'rule':i,'kind':'back_direction'})
 if f in ('add_fixed','sub_fixed'):
  aidx=int(re.fullmatch(r'[AS](\d+)_[01]',lhs[0]).group(1));bidx=int(re.fullmatch(r'[AS](\d+)_[01]',rhs[1]).group(1))
  if bidx!=aidx+1:fails.append({'rule':i,'kind':'counter_index'})
ternary={'0','1','2'};counter={'c0','c1'}
if ternary&counter:fails.append({'kind':'alphabet_overlap'})
rec={'verdict':'STATIC-CONTROLLER-FACTORIZATION-PASS' if not fails else 'STATIC-CONTROLLER-FACTORIZATION-FAIL',
 'rules_checked':len(R),'failures':fails,'controller_symbols':len(controllers),'marker_counts_preserved':not any(x.get('kind')=='marker_count' for x in fails),
 'one_controller_each_side':not any(x.get('kind')=='controller_count' for x in fails),'families':families,
 'scope':'syntactic premises only; mathematical arbitrary-string factorization remains a proof obligation'}
a.output.write_text(json.dumps(rec,indent=2,sort_keys=True)+'\n');print(json.dumps({k:v for k,v in rec.items() if k!='failures'},indent=2,sort_keys=True));raise SystemExit(0 if not fails else 2)
