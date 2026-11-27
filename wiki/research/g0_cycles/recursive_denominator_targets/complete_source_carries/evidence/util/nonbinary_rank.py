"""Complete same-cell counterexample to rational rank descent, two enumerations."""
from pathlib import Path
from fractions import Fraction as F
from math import gcd
import json
import sys

HERE = Path(__file__).resolve().parents[1]/'output'
ROOT = next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file())
sys.path.insert(0,str(ROOT/'wiki/research/g0_cycles/recursive_denominator_targets/cyclic_anchors/evidence/util'))
sys.path.insert(0,str(Path(__file__).resolve().parent))
from exact import data,root,values,compositions,require,rotations
from source_intervals import exact_targets

w=(1,1,1,1,1,1,3,2,4)
k,a,n,d=data(w)
g=gcd(n,d)
delta=d//g
rank0=(a-k,sum(e>1 for e in w),min(values(w)))
require((k,a,n,d,g,delta)==(9,15,22115,13085,5,2617),'fixed counterexample data')
require(root(w)==w and rank0==(6,3,F(4423,2617)),'original primitive rank')
rotations(w,g)
total=admitted=lower=0
necklaces=set()
for t in compositions(k,a):
    total+=1
    kt,at,nt,dt=data(t)
    if nt%g:
        continue
    admitted+=1
    rr=root(t)
    rank=(sum(rr)-len(rr),sum(e>1 for e in rr),min(values(rr)))
    if rank<rank0:
        lower+=1
    necklaces.add(min(t[i:]+t[:i] for i in range(k)))
require(lower==0,'no primitive excess/block/minimum descent even with denominator dividing delta')
limit, targets=exact_targets(k,a,delta)
oracle_necklaces={min(tuple(t['word'][i:]+t['word'][:i]) for i in range(k)) for t in targets}
require(necklaces==oracle_necklaces,'independent word and minimum enumerations agree')
_,unit=exact_targets(2,4,1)
require(len(unit)==1 and unit[0]['word']==[2,2],'word22 boundary retained')
out={'source':w,'N':n,'D':d,'G':g,'delta':delta,'rank':[6,3,str(rank0[2])],
     'all_compositions':total,'admitted_presentations':admitted,'admitted_cycles':len(necklaces),
     'lower_rank_targets':lower,'minimum_interval_limit':limit,'unit_22_retained':True}
(HERE/'nonbinary_rank.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
