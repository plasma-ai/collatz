#!/usr/bin/env python3
"""Independent exact replay of the first registered P-2 display witness."""
from pathlib import Path
import json
base=Path(__file__).resolve().parent
r=json.loads((base/'verdict.json').read_text())
w=r['first_failure']['witness']; j=r['first_failure']['j']; x=w['exit']
lo,hi=1<<j,1<<(j+1)
def v2(n): return (n & -n).bit_length()-1
cur=x; vals=[]; letters=[]
for step in range(1,100001):
    t=3*cur+1; v=v2(t); cur=t>>v
    vals.append(cur); letters.append(v)
    if cur>=lo: break
    assert cur!=1
else: raise AssertionError('step cap')
levels=[z.bit_length()-1 for z in vals]
segments=1+sum(a!=b for a,b in zip(levels,levels[1:]))
E=sum(letters); g=len(letters)
checks={
 'return_in_Bj':lo<=cur<hi,
 'gap_matches':g==w['gap'],
 'E_matches':E==w['E'],
 'chain_matches':segments==w['chain_runs'],
 'pin':(1<<(E+1))>3**g,
 'slope_A_beyond':10000*g>6637*j,
 'display_plus1_fails':100*segments>66*j+100,
}
assert all(checks.values()),checks
out=base/'first_failure_replay.txt'
with out.open('w') as f:
    f.write(f'j={j} exit={x} return={cur} gap={g} E={E} chain_runs={segments}\n')
    f.write(f'levels_after_exit={levels}\nvaluations={letters}\nvalues_after_exit={vals}\n')
    for k,v in checks.items(): f.write(f'{k}={v}\n')
print(out.read_text())
