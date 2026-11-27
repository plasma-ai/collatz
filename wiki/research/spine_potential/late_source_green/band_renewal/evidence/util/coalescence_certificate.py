"""Exact FF(9,9/8), including every comparison-band tail.

Finite rows s=0,...,103 are enclosed by integer fourth roots. At s=103,
pointwise domination of the TWO advanced laws pays every future row by
positivity. Floating values in the JSON are reporting only.
"""
import json
from collections import Counter, defaultdict
from functools import lru_cache
from math import isqrt
from pathlib import Path
import sys

OUTPUT = Path(sys.argv[1])
OUTPUT.mkdir(parents=True, exist_ok=True)

SCALE=1<<80
K,B=9,103

def step(x):
    return (3*x+1)//2 if x&1 else x//2

@lru_cache(None)
def lower_zpow(o):
    n=3**o*SCALE**4
    r=isqrt(isqrt(n))
    if not (r ** 4 <= n < (r + 1) ** 4):
        raise AssertionError('failed: r ** 4 <= n < (r + 1) ** 4')
    return r

mx,mo=[],[]
band_prefix=defaultdict(Counter)
for E in range(1<<K,1<<(K+1)):
    x,o=E,0
    for _ in range(K):
        o+=x&1
        x=step(x)
    mx.append(x);mo.append(o)
    band_prefix[x.bit_length()-1][o]+=1
JMAX=max(band_prefix)
band_lower={J:sum(c*lower_zpow(o) for o,c in h.items())
            for J,h in band_prefix.items()}
vx={J:list(range(1<<J,1<<(J+1))) for J in band_prefix}
vo={J:[0]*(1<<J) for J in band_prefix}
ratios=[]
for s in range(B+1):
    left_upper=sum(lower_zpow(o)+1 for o in mo)
    right_lower=0
    for J in band_prefix:
        total=sum(lower_zpow(o) for o in vo[J])
        right_lower+=band_lower[J]*total*(1<<(JMAX-J))
    # left_true/right_true <= lhs_numerator / rhs_denominator;
    # 8*left <= 9*right is FF with A=9/8.
    lhs_numerator=left_upper*SCALE*(1<<JMAX)
    if not (8 * lhs_numerator <= 9 * right_lower):
        raise AssertionError((s, lhs_numerator, right_lower))
    ratios.append(lhs_numerator/right_lower)
    if s==B: break
    for i,x in enumerate(mx):
        mo[i]+=x&1
        mx[i]=step(x)
    for J in band_prefix:
        for i,x in enumerate(vx[J]):
            vo[J][i]+=x&1
            vx[J][i]=step(x)

mu_at=defaultdict(int)
nu_at=defaultdict(int)
for x,o in zip(mx,mo):
    mu_at[x]+=lower_zpow(o)+1
for J in band_prefix:
    subtotal=defaultdict(int)
    for x,o in zip(vx[J],vo[J]):
        subtotal[x]+=lower_zpow(o)
    for x,c in subtotal.items():
        nu_at[x]+=band_lower[J]*c*(1<<(JMAX-J))
pointwise=[]
for x,lhs in mu_at.items():
    numerator=lhs*SCALE*(1<<JMAX)
    if not (8 * numerator <= 9 * nu_at[x]):
        raise AssertionError((x, numerator, nu_at[x]))
    pointwise.append(dict(x=x,ratio_upper=numerator/nu_at[x],
                          lhs_upper_numerator=numerator,
                          rhs_lower_denominator=nu_at[x]))
# Also certify (9/8)*kappa^9 < 9/10, equivalently kappa^9 < 4/5.
# kappa^9=(1+3^(1/4))^9 / 2^(45/4). Positive upper/lower root bounds.
upper_n=(SCALE+lower_zpow(1)+1)**K
lower_d=isqrt(isqrt((2**45)*SCALE**4))
if not (5 * upper_n < 4 * lower_d * SCALE ** (K - 1)):
    raise AssertionError('failed: 5 * upper_n < 4 * lower_d * SCALE ** (K - 1)')
out=dict(K=K,A='9/8',future_boundary=B,scale_bits=80,
         compared_destination_bands=sorted(band_prefix),
         comparison_sources=sum(len(x) for x in vx.values()),
         largest_finite_ratio_upper=max(ratios),
         maximizing_s=ratios.index(max(ratios)),
         pointwise_boundary=pointwise,contraction_below='9/10',
         tail='P^103 mu <= (9/8) P^103 nu; apply positive P^(s-103) for all s>=103')
(OUTPUT / 'coalescence_certificate.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='pointwise_boundary'}))
print([(x['x'],x['ratio_upper']) for x in pointwise])
