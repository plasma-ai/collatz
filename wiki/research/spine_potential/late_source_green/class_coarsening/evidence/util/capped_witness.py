"""Exact witness: positive class deviation with no atom above five means.

N=615, H_20, all nonempty R-run image classes. Integer fourth-root
enclosures certify every inequality. This refutes only a zero-allowance
heavy-tail-only bound, not the coarsening supplier with its positive slack.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
from pathlib import Path
import json

S=1<<100
N=615
clock=20
def check(v,msg):
    if not v: raise ArithmeticError(msg)
def T(x): return (3*x+1)//2 if x&1 else x//2
def run(x): return ((x+1)&-(x+1)).bit_length()-1
@lru_cache(None)
def root(o,t,p=3):
    z=isqrt(isqrt(p**o*S**4//2**t))
    check(z**4*2**t<=p**o*S**4<(z+1)**4*2**t,'root enclosure')
    return z
@lru_cache(None)
def Hlo(x):
    total=0;o=0
    for t in range(clock):
        total+=root(o,t);o+=x&1;x=T(x)
    return total
def ceil(x): return -((-x.numerator)//x.denominator)

groups={}
for x in range(N-1,2*N-1):
    if not x&1: continue
    M=run(x);v=(x+1)>>M
    if 3**M*v%4!=3:continue
    groups.setdefault(M,[]).append((3**M*v-1)//2)

Slo=F(0);Shi=F(0);base_lo=F(0);base_hi=F(0);rows=[]
for M,images in sorted(groups.items()):
    c=F(3,2)**M;P=(c*N+1)/2
    lo=ceil(P-1);hi=ceil(2*P-1)
    pool=list(range(lo+(lo%2==0),hi,2))
    check(set(images)<=set(pool),'same positive image atoms retained')
    Dlo=sum(map(Hlo,pool));Dhi=Dlo+len(pool)*clock
    Alo=sum(map(Hlo,images));Ahi=Alo+len(images)*clock
    check(max(Hlo(y)+clock for y in pool)*len(pool)<5*Dlo,'no heavy atom in comparison pool')
    h=1+1/(c*N)
    wlo=F(root(M,M),S*2**M)*h
    whi=F(root(M,M)+1,S*2**M)*h
    Slo+=wlo*3**M*Alo/Dhi;Shi+=whi*3**M*Ahi/Dlo
    base_lo+=wlo;base_hi+=whi
    rows.append({'M':M,'source_count':len(images),'pool_count':len(pool),
                 'max_over_mean_upper':str(F(max(Hlo(y)+clock for y in pool)*len(pool),Dlo))})
delta_lo=Slo-base_hi;delta_hi=Shi-base_lo
check(delta_lo>F(1,20),'strict positive deviation despite zero heavy tail')
blo=F(root(1,1),S);bhi=F(root(1,1)+1,S)
infinite_base_hi=bhi/(2-bhi)+bhi/(3-bhi)/N
infinite_base_lo=blo/(2-blo)+blo/(3-blo)/N
check(Slo-infinite_base_hi>F(39,1000),'positive deviation from full geometric baseline')
check(Shi-infinite_base_lo<F(41,1000),'full geometric deviation upper')
check(Shi<F(27,20),'witness does not refute conditional coarsening threshold')
check(F(12797,10000)<Slo<Shi<F(12798,10000),'coarsening interval')
check(F(5083,100000)<delta_lo<delta_hi<F(5084,100000),'deviation interval')

# Native arithmetic controls. Exact cycles, no killed future.
minus=lambda x:(3*x-1)//2 if x&1 else x//2
check([minus(x) for x in (5,7,10)]==[7,10,5],'native minus cycle')
check(F(9,8)>1,'native minus expanding multiplier')
check(root(0,1)+root(1,1,5)>2*S,'five quarter-moment expansion')
check(root(0,1)+root(1,1)+2<2*S,'plus quarter-moment contraction')
result={'N':N,'clock':clock,'active_runs':sorted(groups),'rows':rows,
        'S_interval':['12797/10000','12798/10000'],
        'signed_deviation_interval':['5083/100000','5084/100000'],
        'full_geometric_deviation_interval':['39/1000','41/1000'],
        'heavy_tail':0,'threshold':'27/20','native_controls':'checked'}
path=Path(__file__).resolve().parent.parent/'output'/'capped_witness.json'
path.parent.mkdir(exist_ok=True)
path.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
