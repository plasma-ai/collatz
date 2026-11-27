"""Exact arithmetic checks for the all-canonical short-clock rigidity bound."""
from pathlib import Path
HERE=Path(__file__).resolve().parent
OUT=HERE.parent/'output'
ASSETS=HERE.parent/'assets'
OUT.mkdir(exist_ok=True)
from fractions import Fraction as F
import json

def need(ok,msg):
    if not ok:raise ArithmeticError(msg)

need(3**12>2**19,'rational log bound')
rows=[]
for T in range(1,65):
    A=33*T+(33*T)%2
    N=3*(A-2)//2
    need(3**(A-3*T-3)>2**(N-2*T-2),'price excludes B<=2T+2')
    need(3**(A-2*T-3)>2**(N-T-2),'price excludes partial odd clock <=2T+2')
    need(3**(2*T+3)>11*6**T,'constant separation')
    rows.append({'T':T,'A':A,'N':N})
level=[(1,0)];constant_checks=0
for t in range(13):
    for a,b in level:
        need(abs(b-10*a)<=10*3**t and abs(b-a)<=3**t,'all-word signed constant bounds')
        constant_checks+=1
    level=[z for a,b in level for z in ((a,b),(3*a,3*b+2**t))]
out={'checked_boundary_cases':rows,'all_word_constant_checks':constant_checks,
     'statement':'If A>=33T, an originally affordable canonical head 2^B*w-1 cannot meet 3^A-10 at source clock <=T during its initial B odd steps. A meeting with source and post-odd-run donor clocks <=T forces w=1, equal clocks and formal coefficient/constant match.',
     'scope':'all w positive odd and 3-free; long donor clocks remain outside'}
(OUT/(Path(__file__).stem+'.json')).write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'boundary_cases':len(rows),'all_word_constant_checks':constant_checks,'statement':out['statement'],'scope':out['scope']},indent=2))
