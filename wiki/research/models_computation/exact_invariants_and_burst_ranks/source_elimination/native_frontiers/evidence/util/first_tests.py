import json
from pathlib import Path

OUT=Path(__file__).resolve().parents[1]/"output"
OUT.mkdir(exist_ok=True)
from lift_core import *

checks = 0
def check(c, m):
    global checks
    need(c, m)
    checks += 1

roots = first_roots(20)
check(ymod(1) != 0, 'ternary unit')
rows, direct, first_count, nonminimal = [], [], 0, 0
state0 = A0, B0, K0
for a in range(1, 33):
    e = step_even(state0, a)
    vmax = run_length(e)
    first_count += vmax
    for v in range(1, vmax + 1):
        av, period = roots[v-1]
        check(a >= av and (a-av) % period == 0, 'complete first-lift coordinate')
        kactual = (a-av)//period
        nonminimal += kactual > 0
        z = step_odds(e, v)
        check(price(z) >= 0, 'first block unpaid')
        for b in range(1, 33):
            z1 = step_even(z, b)
            wmax = run_length(z1)
            if not wmax:
                continue
            for w in range(1, wmax+1):
                kw = lift_k(v, av, period, b, w)
                check(kactual % 3**w == kw, 'unique k represents actual interruption')
                q = step_odds(z1, w)
                check(price(q) >= 0, 'bounded panel no payer')
                check(state_mod(q, 2) >= 0, 'full ordinary donor')
                mod = 3 ** (K0 + v + w)
                raw = ((1 << (a+b+v)) * (A0*pow2source(K0+v+w)+B0)
                       + 3**K0*((1 << (b+v))-((1 << b)-1)*3**v)) % mod
                check(raw == 0, 'independent undivided guard')
                check(price(q) >= price(step_odds(z1, wmax)), 'all shorter runs nonpaying')
            direct.append((a,v,b,wmax))

for v in range(1, min(20,len(roots))+1):
    av, period = roots[v-1]
    for k in range(max(0,(32-av)//period+1)):
        a = av+period*k
        for b in range(1,33):
            z=step_odds(step_even(state0,a),v)
            w=run_length(step_even(z,b))
            if w:
                rows.append((a,v,b,w))
check(sorted(rows)==sorted(direct), 'coordinate decoder equals complete bounded native panel')
check(first_count==24 and len(rows)==256, 'known finite counts reconstructed')

for v in range(1,5):
    av, period=roots[v-1]
    for w in range(1,6):
        values=[z_lift_mod(v,av,period,k,w) for k in range(3**w)]
        check(len(set(values))==3**w, 'actual source permutation')
        for k in range(min(15,3**w)):
            for delta in range(1,min(12,3**w-k)):
                diff=(values[k+delta]-values[k]) % 3**w
                check(diff and val3(diff)==val3(delta), 'actual valuation isometry')

for yy in range(1,70):
    if yy%3==0:
        continue
    for v in range(1,5):
        period=2*3**(v-1)
        av=next(a for a in range(1,period+1) if (2**a*yy+1)%3**v==0)
        zs=[2**v*(2**(av+period*k)*yy+1)//3**v-1 for k in range(8)]
        for k in range(8):
            for j in range(k):
                check(val3(zs[k]-zs[j])==val3(k-j), 'literal unit source isometry')

out={'checks':checks,'N_bits':N.bit_length(),'y_mod_27':ymod(3),'first_interruptions':first_count,
     'nonminimal_first_interruptions':nonminimal,'second_endings':len(rows),'payers':[],
     'scope':'a,b<=32 native panel; finite isometry checks; not an all-wait conclusion'}
(OUT/(Path(__file__).stem+'.json')).write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out),flush=True)
