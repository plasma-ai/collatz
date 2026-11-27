"""Signed-cycle transport and the three-specific finite full-pd horizon."""
from math import gcd
from pathlib import Path
import json

from body_arithmetic import v, need, orbit

result = {'signed': {}, 'pd_horizon': []}
for z in (-4, -16):
    y, a, E = z, 1, 0
    seen, checks = {}, 0
    for t in range(200):
        if y in seen:
            result['signed'][str(z)] = {'entry':seen[y], 'period':t-seen[y], 'checks':checks}
            break
        seen[y] = t
        for A, B in ((1,0), (1,1), (1,4), (3,-2), (5,7)):
            if A*z+B == 0:
                continue
            ra, rb = 2**t*A, a*B-A*E
            g = gcd(ra, rb)
            al, be = ra//g, rb//g
            yn = 3*y//2 if y % 2 == 0 else (y+1)//2
            an, bn = (2*al, 3*be) if y % 2 == 0 else (2*al, be-al)
            gn = gcd(an,bn)
            need(an*yn+bn == (3 if y % 2 == 0 else 1)*(al*y+be), 'signed transport')
            need(gcd(an//gn,bn//gn) == 1, 'signed primitive contents')
            # Inverse branch has norm at most three times the forward price.
            ia, ib = ((3*(an//gn), 2*(bn//gn)) if y % 2 == 0
                      else (an//gn, 2*(bn//gn)+(an//gn)))
            gi = gcd(ia,ib)
            need((ia//gi,ib//gi) == (al,be), 'full primitive inverse')
            need(max(al,abs(be)) <= 3*max(an//gn,abs(bn//gn)), 'inverse price bound')
            checks += 1
        if y % 2 == 0:
            y, a, E = 3*y//2, 3*a, 3*E
        else:
            y, E = (y+1)//2, E+2**t
        need(a*z+E == 2**(t+1)*y, 'signed prefix identity')
    else:
        raise AssertionError('signed fixture has not repeated')

need(32 > 27 and 32**13 > 8*27**13, 'three-specific finite horizon constants')
need(125 > 32, 'same slope argument fails for native five')
fixtures = json.loads((Path(__file__).resolve().parent.parent/'output'/'periodic_acquisition.json').read_text())
for case in fixtures:
    z, t, Y = case['source_z'], case['cut'], case['Y']
    H = 13*Y.bit_length()
    # Use the verified cycle tail rather than materializing a long prefix of
    # enormous coefficient pairs. Beyond H the proof is purely elementary.
    ys, y = [z], z
    for i in range(case['cycle_entry']+2):
        y = 3*y//2 if y % 2 == 0 else (y+1)//2
        ys.append(y)
    need(ys[-1] in (2,3), 'actual cycle certificate')
    need(32**H * 2**(3*v(Y,2)) > 27**H * Y**3, 'automatic tail horizon')
    d = v(Y,2)
    for h in range(H+1):
        yh = ys[t+h] if t+h < len(ys) else (2 if (t+h-case['cycle_entry'])%2 == (0 if ys[case['cycle_entry']]==2 else 1) else 3)
        need(3*v(yh,2) <= 3*d+2*h, 'full finite-horizon pd certificate')
    result['pd_horizon'].append({'E_run':case['E_run'],'J':case['J'],'cut':t,
                                 'depth':d,'H':H,'finite_certificate':True})
print(json.dumps(result,indent=2))
