"""Scalar, one-vertex height refinement, and exact boundary-walk controls."""
from checks import require
import json
from pathlib import Path
BASE = Path(__file__).resolve().parents[1] / "output"
BASE.mkdir(exist_ok=True)
MAPS={'plus3':(3,1),'plus5':(5,1),'minus3':(3,-1),'threshold10':(3,1)}
def succ(n,name):
    if name=='threshold10' and n==103:return 31
    m,s=MAPS[name];x=m*n+s
    while x%2==0:x//=2
    return x

def local(M,name):
    path=[M];seen={M};n=succ(M,name)
    while 1<n<M and n not in seen:
        path.append(n);seen.add(n);n=succ(n,name)
    why='return' if n==M else ('terminal' if n==1 else ('upper' if n>M else 'lower_cycle'))
    if name=='plus3' and why=='return':require(M%12==5, 'height_birth.py: M%12==5')
    return dict(M=M,outcome=why,exit=n,length=len(path),path=path)

rows={}
for name in MAPS:
    allrows=[local(M,name) for M in range(3,16384,2)]
    returns=[r for r in allrows if r['outcome']=='return']
    rows[name]=dict(returns=returns,calibration={})
    for H in (255,1023,4095,16383):
        rs=[r for r in allrows if r['M']<=H]
        candidates=[r for r in rs if r['M']%12==5]
        upper=[r for r in candidates if r['outcome']=='upper']
        rows[name]['calibration'][H]=dict(
            return_maxima=[r['M'] for r in rs if r['outcome']=='return'],
            candidates=len(candidates),candidate_upper=len(upper),
            min_upper_relative=min(upper,key=lambda r:(r['exit']-r['M'])/r['M']) if upper else None,
            closest_upper=min(upper,key=lambda r:(r['exit']-r['M'],r['M'])) if upper else None)
    print(name,'return maxima',[(r['M'],r['length']) for r in returns])
print('plus3 closest upper at 16383:',rows['plus3']['calibration'][16383]['closest_upper'])
print('plus3 least relative upper at 16383:',rows['plus3']['calibration'][16383]['min_upper_relative'])
(BASE/'height_birth.json').write_text(json.dumps(rows,indent=2))
# Exact self-residue witnesses refuting every common monotone reciprocal/power incoming weight.
cert=[]
for modulus in (3,9,27,81,243):
    a,b=4*modulus-1,6*modulus-1
    c,d=8*modulus+1,6*modulus+1
    require(succ(a,'plus3')==b and a%modulus==b%modulus and a<b, "height_birth.py: succ(a,'plus3')==b and a%modulus==b%modulus and a<b")
    require(succ(c,'plus3')==d and c%modulus==d%modulus and c>d, "height_birth.py: succ(c,'plus3')==d and c%modulus==d%modulus and c>d")
    cert.append(dict(modulus=modulus,expansion=[a,b],contraction=[c,d]))
(BASE/'inverse_flow_witnesses.json').write_text(json.dumps(cert,indent=2))
