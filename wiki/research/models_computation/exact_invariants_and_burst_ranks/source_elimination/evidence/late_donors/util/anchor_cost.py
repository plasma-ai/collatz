"""Exact control-ancestor minima and moving-branch budget thresholds."""
from pathlib import Path
HERE=Path(__file__).resolve().parent
OUT=HERE.parent/'output'
OUT.mkdir(exist_ok=True)
import json

def need(ok,msg):
    if not ok:raise ArithmeticError(msg)

def U(x):return (3*x-1)//2 if x%2 else x//2

orbits=[]
for n in range(1,20):
    x=n;orbit=[]
    while x not in orbit:
        need(len(orbit)<1000,'complete reference orbit')
        orbit.append(x);x=U(x)
    need(20 not in orbit,'20 has no smaller positive reference ancestor')
    if n<9:need(14 not in orbit,'14 has no ancestor below9')
    orbits.append({'start':n,'orbit':orbit,'cycle_start':x})
need(U(U(U(U(9))))==14,'9 is an ancestor of14')

rows=[]
for tag,c,m,aa,bb,nu in [('J1',14,9,27,13,1),('J2',20,20,63,31,2)]:
    need(aa**3<9*bb**3 and aa>2*bb,'strict off-cycle growth bound')
    for h in (0,1,2,6,8,16,32,64,128,256,1024,4096):
        L=2*h+nu;e=0
        while c*aa**(e+L)<m*3**L*bb**(e+L):e+=1
        rows.append({'branch':tag,'h':h,'odd_reserve':L,'necessary_E_before_crossing':e,
                     'excess_over_h':e-h})
    thresholds=[]
    for B in (0,4,12,18,26):
        h=0
        # At budget e=h+B, the condition at o=L becomes strictly harder
        # with h because aa^3/(9 bb^3)<1. This is an all-later threshold.
        while c*aa**(3*h+B+nu)>=m*3**(2*h+nu)*bb**(3*h+B+nu):h+=1
        thresholds.append({'relative_E_budget':B,'all_h_at_least':h})
    rows.append({'branch':tag,'fixed_excess_thresholds':thresholds})
out={'reference_orbits':orbits,'costs':rows,
     'scope':'necessary cost of crossing the negative integer anchor reserve; not all-word no-payment'}
(OUT/(Path(__file__).stem+'.json')).write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'costs':rows},indent=2))
