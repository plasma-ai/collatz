"""Exact cofactor order and coordinated halving.

Enumerates every integer correction at a minimum lifted source phase that
could give a positive, strictly smaller cofactor return in the half-lattice.
The inputs and coverage are specified by the owning evidence page.
"""

from fractions import Fraction
import json
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
P = HERE/"output"
ROOT = next(p for p in HERE.parents if (p/"pyproject.toml").is_file())


def require(test, msg):
    if not test:
        raise ArithmeticError(msg)


def val2(n):
    require(n > 0, 'valuation argument must be positive')
    return (n & -n).bit_length()-1


def cycle(start, a, b):
    xs, es = [], []
    x = start
    while x not in xs:
        xs.append(x)
        n = a*x+b
        e = val2(n)
        es.append(e)
        x = n >> e
        require(len(xs)<10000, 'bad cycle input')
    require(x == start, 'input not on a cycle')
    return xs, es


def primitive(xs):
    return next(t for t in range(1,len(xs)+1)
                if len(xs)%t==0 and all(x == xs[i%t] for i,x in enumerate(xs)))


inputs = []
for label,start,a,b in [('ordinary1',1,3,1),('minus1',1,3,-1),
                       ('minus5',5,3,-1),('minus17',17,3,-1),
                       ('five13',13,5,1),('five17',17,5,1)]:
    xs, es = cycle(start,a,b)
    inputs.append(dict(label=label,a=a,b=b,xs=xs,es=es))
for row in json.loads((ROOT/'wiki/research/g0_cycles/trace_integrality/ordinary_cofactor/evidence/assets/least_sources.json').read_text()):
    inputs.append(dict(label=f"changed{row['b']}",a=3,b=row['b'],
                       xs=row['xs'],es=row['word']))

out = []
for inp in inputs:
    xs, es, a, b = inp['xs'], inp['es'], inp['a'], inp['b']
    k, aa, maximum = len(xs), sum(es), max(xs)
    hh = [(maximum//x).bit_length()-1 for x in xs]
    zz = [x<<h for x,h in zip(xs,hh)]
    vv = [e+hh[i]-hh[(i+1)%k] for i,e in enumerate(es)]
    phase = min(range(k),key=lambda i:zz[i])
    xs, es, hh, zz, vv = [v[phase:]+v[:phase] for v in (xs,es,hh,zz,vv)]
    require(max(hh)<=2, 'test needs the near height bound')
    require(all(a*zz[i]+b*2**hh[i] == 2**vv[i]*zz[(i+1)%k] for i in range(k)), 'source cofactor rows')
    scale, sign = abs(b), 1 if b>0 else -1
    # -Z0/scale < delta0 < Z0/scale, with integral target numerator.
    cap = (zz[0]-1)//scale
    rejected = dict(parity=0, positivity=0, height=0, row=0, closure=0)
    candidates, hits = 0, []
    for start_delta in range(-cap,cap+1):
        if (zz[0]+scale*start_delta)%2:
            rejected['parity'] += 1
            continue
        candidates += 1
        delta = start_delta
        ds, ys, hs = [], [], []
        failed = False
        for i in range(k):
            numerator = zz[i]+scale*delta
            if numerator%2:
                rejected['parity'] += 1; failed=True; break
            y = numerator//2
            if not 0<y<zz[i]:
                rejected['positivity'] += 1; failed=True; break
            h = val2(y)
            if h>2:
                rejected['height'] += 1; failed=True; break
            ds.append(delta); ys.append(y); hs.append(h)
            step = a*delta+sign*(2**(h+1)-2**hh[i])
            if step%2**vv[i]:
                rejected['row'] += 1; failed=True; break
            delta = step//2**vv[i]
        if failed:
            continue
        if delta != start_delta:
            rejected['closure'] += 1
            continue
        target_x = [y>>h for y,h in zip(ys,hs)]
        target_e = [vv[i]-hs[i]+hs[(i+1)%k] for i in range(k)]
        require(all(e>=1 for e in target_e), 'literal target positivity')
        require(all(a*target_x[i]+b == 2**target_e[i]*target_x[(i+1)%k]
                    for i in range(k)), 'literal target rows')
        require(sum(target_e)==aa, 'total exponent drift')
        rank = (primitive(target_x), max(target_x))
        require(rank<(primitive(xs),maximum), 'original rank did not fall')
        hits.append(dict(delta=ds,target_lifts=ys,target_heights=hs,
                         target_states=target_x,target_exponents=target_e,
                         target_rank=rank,max_abs_correction=max(map(abs,ds))))
    # A literal even -> odd source edge defeats nearest-integer halving.
    obstruction_edges = [i for i in range(k) if hh[i]>0 and hh[(i+1)%k]==0]
    out.append(dict(label=inp['label'],a=a,b=b,K=k,A=aa,rotation=phase,
                    source_lifts=zz,source_heights=hh,schedule=vv,
                    normalized_min_lift=str(Fraction(min(zz),scale)),
                    original_rank=(primitive(xs),maximum),
                    complete_seed_cap=cap,candidates=candidates,
                    nearest_half_obstruction_edges=obstruction_edges,
                    rejected=rejected,hits=hits))

# Compare every distinct ordinary-return lift for the fixed point, on its
# complete H<=2 domain.  This checks both ordering and the scale exception:
# smaller cofactors need not lower the decoded rank if the source lift is
# not the canonical one.
fixed_lifts = [z for z in range(1,5) if (3*z+2**val2(z))//4 == z
               and (3*z+2**val2(z))%4 == 0]
require(fixed_lifts == [1,2,4], 'fixed-point lift controls')

result = dict(half_lattice=out,
              order_controls=dict(fixed_lifts=fixed_lifts,odd_states=[1,1,1]),
              negative_ordinary_controls=[[-x for x in cycle(s,3,-1)[0]] for s in (1,5,17)])
for s in (1,5,17):
    xs, es = cycle(s,3,-1)
    require(all(3*(-xs[i])+1 == 2**es[i]*(-xs[(i+1)%len(xs)])
                for i in range(len(xs))), 'negative ordinary rows')
(P/'halving.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps([dict(label=r['label'],K=r['K'],A=r['A'],
                       seed_cap=r['complete_seed_cap'],candidates=r['candidates'],
                       half_obstructions=r['nearest_half_obstruction_edges'],
                       hits=r['hits']) for r in out],indent=2))
