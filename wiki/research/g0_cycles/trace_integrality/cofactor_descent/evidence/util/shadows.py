"""Exact test of the bounded coordinated-halving rule on one integer orbit.

The input rational controls choose a finite residue word.  The final witness
is a single positive ordinary integer trajectory, and is not asserted closed.
"""
import json
from pathlib import Path

HERE=Path(__file__).resolve().parents[1]
P=HERE/"output"
source=json.loads((P/'halving.json').read_text())['half_lattice']

def need(test,msg):
    if not test:
        raise ArithmeticError(msg)

def lowbit(n):
    return n & -n

def image(r,v,d,cap):
    if (r+d)%2:
        return None
    target=((r+d)%16)//2
    if target==0:
        return None
    numerator=3*d+2*lowbit(target)-lowbit(r)
    if numerator%2**v:
        return None
    nxt=numerator//2**v
    return nxt if abs(nxt)<=cap else None

rows=[]
for inp in source:
    if not inp['label'].startswith('changed'):
        continue
    b=inp['b']; zz=inp['source_lifts']; vv=inp['schedule']; k=len(zz)
    rr=[z*pow(b,-1,16)%16 for z in zz]
    cap=3
    initial={d for d in range(-cap,cap+1) if (rr[0]+d)%2==0}
    active=set(initial); trace=[sorted(active)]; visited=set(); steps=0
    while active:
        state=(steps%k,tuple(sorted(active)))
        need(state not in visited,'nonempty finite correction cycle survived')
        visited.add(state)
        i=steps%k
        active={nxt for d in active if (nxt:=image(rr[i],vv[i],d,cap)) is not None}
        trace.append(sorted(active)); steps+=1
    exponents=[vv[i%k] for i in range(steps)]
    precision=sum(exponents)+4
    modulus=2**precision
    start=(zz[0]*pow(b,-1,modulus)%modulus)+modulus
    lifts=[start]; heights=[]; odd=[]; e=[]
    for i,v in enumerate(exponents):
        z=lifts[-1]
        need(z%16==rr[i%k], 'integer shadow residue drift')
        f=lowbit(z); h=f.bit_length()-1
        need(h<=2 and z>cap,'integer shadow height or positivity')
        heights.append(h); odd.append(z//f)
        numerator=3*z+f
        need(numerator%2**v==0,'integer shadow row')
        lifts.append(numerator//2**v)
    f=lowbit(lifts[-1]); heights.append(f.bit_length()-1); odd.append(lifts[-1]//f)
    for i,v in enumerate(exponents):
        e.append(v-heights[i]+heights[i+1])
        need(e[-1]>=1 and 3*odd[i]+1 == 2**e[-1]*odd[i+1], 'single ordinary orbit')
    # Independently follow every initially allowed correction on the actual
    # integer values, recording the first literal or boundedness failure.
    failures=[]
    for seed in sorted(initial):
        d=seed
        for i,v in enumerate(exponents):
            if (lifts[i]+d)%2:
                reason='nonintegral half'; break
            y=(lifts[i]+d)//2
            if y<=0:
                reason='nonpositive target'; break
            f=lowbit(y)
            if f>4:
                reason='target height exceeds two'; break
            n=3*d+2*f-lowbit(lifts[i])
            if n%2**v:
                reason='target row nonintegral'; break
            d=n//2**v
            if abs(d)>cap:
                reason='correction exceeds three'; break
        else:
            raise ArithmeticError('bounded correction unexpectedly survived shadow')
        failures.append(dict(seed=seed,edge=i,reason=reason))
    rows.append(dict(source=inp['label'],cap=cap,steps=steps,residues=rr,
                     active_sets=trace,precision=precision,integer_lifts=lifts,
                     source_odd_states=odd,source_exponents=e,
                     schedule=exponents,failures=failures,
                     closed=odd[0]==odd[-1]))
need(all(not r['closed'] for r in rows),'shadow unexpectedly closed')
(P/'shadows.json').write_text(json.dumps(rows,indent=2)+'\n')
print(json.dumps(rows,indent=2))
