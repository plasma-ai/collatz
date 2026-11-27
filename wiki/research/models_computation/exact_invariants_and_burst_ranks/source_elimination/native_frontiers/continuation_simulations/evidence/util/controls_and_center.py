"""Native control cycles and the denominator cost of moving the center."""
import json
from fractions import Fraction as Q
from pathlib import Path
from simulation_core import need
OUT=Path(__file__).resolve().parents[1]/"output"
OUT.mkdir(exist_ok=True)


def future(x,a,c):
    seen=[]
    while x not in seen:
        need(len(seen)<1000,'unresolved control future')
        seen.append(x)
        x=(a*x+c)//2 if x%2 else x//2
    return seen,seen[seen.index(x):]


rows=[];checks=0
for a,c,starts in [(3,-1,[5,17]),(5,1,[13,17])]:
    for x in starts:
        walk,cyc=future(x,a,c)
        need(x in cyc,'named positive control cycle')
        rows.append({'multiplier':a,'offset':c,'start':x,'cycle':cyc})
        checks+=1
for a,c in [(3,-1),(5,1)]:
    orbit,_=future(5,a,c)
    smaller={z for q in range(1,5) for z in future(q,a,c)[0]}
    need(set(orbit).isdisjoint(smaller),'original5 remains unpaid by smaller starts')
    checks+=1

center_rows=[]
for a,c in [(3,1),(3,-1),(5,1)]:
    for v in [1,3,9,25,33,101]:
        source=1+v
        center=Q(1)
        odds=0
        for length in range(1,81):
            odd=source%2
            if odd:
                source=(a*source+c)//2
                center=(a*center+c)/2
                odds+=1
            else:
                source//=2;center/=2
            delta=source-center
            need(delta==Q(a**odds*v,2**length),'exact transported displacement')
            need(delta.denominator==2**length,'full binary denominator, odd v')
            need(delta.numerator==a**odds*v>=v,'clearing price has no strict decrease')
            checks+=3
        center_rows.append({'multiplier':a,'offset':c,'v':v,'length':80,'odds':odds,
                            'charged_numerator':str(delta.numerator)})
out={'checks':checks,'cycles':rows,'moving_center':center_rows,
     'scope':'Actual finite control orbits and exact moving-center formula. Universal denominator obstruction is the elementary written identity.'}
(OUT/'controls_and_center.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'checks':checks,'cycles':rows,'moving_center_cases':len(center_rows)}))
