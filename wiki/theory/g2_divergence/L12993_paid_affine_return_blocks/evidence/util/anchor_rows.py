"""Counterexample screens for full-pd anchor rows and real-tail/FLP repair.

All computations use exact integers and fractions; expected runtime <5 seconds.
The unbounded-tail example is a formal word; no positive integer realization is asserted.
"""
from pathlib import Path
from fractions import Fraction as F
import json
import sys

ROOT = Path(__file__).resolve().parents[6]
OUT = Path(__file__).resolve().parents[1]/'output'
OUT.mkdir(exist_ok=True)
EV = ROOT/'wiki/theory/g2_divergence/L12992_paid_source_supported_exchange_paths/evidence'
sys.path.insert(0, str(EV/'util'))
from arithmetic_checks import orbit, pair, v2, need
from support_bank import N0


def full_pd(n):
    xs, x = [], n
    while x != 1:
        xs.append(x)
        x = (3*x+1)//2 if x%2 else x//2
        need(len(xs) < 100000, 'finite control reaches 1 within test cap')
    xs.append(1)
    ds = [v2(x+1) for x in xs]
    env = [0]*len(xs)
    env[-1] = 3  # full future of 1 is the 1,2 cycle
    for t in range(len(xs)-2, -1, -1):
        env[t] = max(3*ds[t], env[t+1]-2)
    return xs, ds, env


def qplus(h):
    return F((h['x']+1)*2**h['t'], 3**h['s'])


def original(q, n):
    return q.denominator, q.numerator-n*q.denominator


xs, ds, env = full_pd(N0)
hs = orbit(N0, len(xs)-1)
anchors, checked = [], []
for t in range(149):
    d = ds[t]
    if d == 0 or env[t] != 3*d:
        continue
    anchors.append(t)
    u = t+d+1
    need(u < len(hs), 'control has enough tail')
    m = (xs[t]+1)//2**d
    z = pair(hs[u], original(qplus(hs[t]), N0), original(qplus(hs[u]), N0))
    need(z is not None, 'one even step creates distinct row')
    e = ds[u]
    need(3*e <= 3*d+2*(d+1), 'whole-future inequality')
    # Since 3**d*m+1=2*(X_u+1), its non6 core is (X_u+1)/2**e.
    # J = non6(m)*(X_u+1)/2**(e+1) >= (X_u+1)/2**(e+1).
    need(z['J'] >= F(xs[u]+1, 2**(e+1)), 'derived lower price')
    need(z['J'] >= F(xs[u]+1, 2**(1+(5*d+2)//3)), 'depth-only lower price')
    checked.append(dict(t=t, d=d, u=u, next_depth=e, J_over_X=str(z['J']/xs[u]),
                        prototype=z['prototype'], body=z['paid']))

# Variable interval repair: every distinct pair of plus-one birth rows before
# the first descent, compared at the later birth, with terminal payment u+1.
counts = dict(distinct=0, bodies=0, prototype=0, paid_terminal=0, anchor_pairs=0,
              comparable_anchor_bound_checks=0)
hits=[]
for u in range(1, 149):
    for t in range(u):
        q, qq = qplus(hs[t]), qplus(hs[u])
        z=pair(hs[u], original(q,N0), original(qq,N0))
        if z is None:
            continue
        counts['distinct']+=1
        counts['bodies']+=bool(z['paid'])
        if t in anchors:
            counts['anchor_pairs']+=1
            L=u-t
            Y=F(hs[u]['x']+1)
            old_y=F(3**hs[u]['s'],2**u)*q
            if L>=ds[t] and 2*old_y>=Y:
                # Full-pd gives e-d <= 2L/3.  The primitive dyadic
                # exponent of the new large coordinate is L+e-d.
                ee=ds[u]
                kk=L+ee-ds[t]
                need(kk>=0 and 3*kk<=5*L, 'full-pd dyadic clock bound')
                need(z['J']/Y >= min(F(1,2), F(1,2**kk)), 'variable-window lower bound')
                counts['comparable_anchor_bound_checks']+=1
        if z['paid'] and z['prototype'] and z['subquarter']:
            counts['prototype']+=1
            # One clock after its birth, the next row has denominator <=2,
            # but keep its positive upper value test exact.
            from support_bank import Cut
            if Cut(hs[u+1]).body(qq):
                counts['paid_terminal']+=1
                hits.append(dict(t=t,u=u,J_over_X=str(z['J']/xs[u])))

# Formal H2 control: (110)^(12j) 0^j for j=1,2,... .  Each stage multiplies
# P by ((9/8)^12/2)^j > 2^j.  All odd runs have length exactly 2, so every
# block start is a full-pd anchor of depth 2, including the last before 0^j.
need(F(9,8)**12 > 4, 'stage grows by more than 2**j')
tail_bounds=[]
for j in range(1, 13):
    # Completing after the stage with (110)^infinity gives exact tail=5;
    # the true infinite constructed tail is >=1 at that point.
    bound=F(5,9)+F(8,9)*2**j
    completed=F(5,9)+F(8,9)*2**j*5
    # Forward check through 110 then j zeros.
    r=completed
    for bit in [1,1,0]+[0]*j:
        r=(3*r-1)/2 if bit else r/2
        need(r>0,'positive formal tail')
    need(r==5,'exact terminal correction')
    tail_bounds.append(dict(j=j, full_tail_lower=str(bound),
                            completed_tail=str(completed)))

out=dict(source=N0, first_one=len(xs)-1,
         cuts=[dict(t=t,depth=ds[t],D=env[t],pd=env[t]==3*ds[t])
               for t in [71,104,109,112,118,140,148]],
         anchor_count=len(anchors), adjacent_anchor_prices=checked,
         variable_interval=counts, hits=hits, formal_tail_bounds=tail_bounds)
(OUT/(Path(__file__).stem+'.json')).write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ('adjacent_anchor_prices','formal_tail_bounds')},indent=2))
