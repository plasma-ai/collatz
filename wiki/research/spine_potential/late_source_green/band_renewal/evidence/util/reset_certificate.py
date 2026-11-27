"""Exact finite delayed band-reset certificates; all original sources kept.

The optional extra clock b advances P^K beta_K to P^(K+b) beta_K.
The dyadic pointwise cover then pays the COMPLETE future at the new clock.
These three finite bands give no universal clock construction.
"""
import json
from collections import defaultdict
from functools import lru_cache
from math import isqrt
from pathlib import Path
import sys

OUTPUT = Path(sys.argv[1])
OUTPUT.mkdir(parents=True, exist_ok=True)

S=1<<80
@lru_cache(None)
def upper_lambda(h,o):
    n=3**o*S**4
    d=1<<h
    r=isqrt(isqrt(n//d))
    if not (r ** 4 * d <= n < (r + 1) ** 4 * d):
        raise AssertionError('failed: r ** 4 * d <= n < (r + 1) ** 4 * d')
    return r+1

out=[]
for K,b in ((9,84),(12,100),(14,127)):
    H=K+b
    xs=list(range(1<<K,1<<(K+1)))
    os=[0]*len(xs)
    largest=0
    for h in range(H+1):
        bound=sum(upper_lambda(h,o) for o in os)
        if not (8 * bound <= 9 * (1 << K) * S):
            raise AssertionError('failed: 8 * bound <= 9 * (1 << K) * S')
        largest=max(largest,bound)
        if h==H: break
        for i,x in enumerate(xs):
            os[i]+=x&1
            xs[i]=(3*x+1)//2 if x&1 else x//2
    atoms=defaultdict(int)
    for x,o in zip(xs,os):
        atoms[x]+=upper_lambda(H,o)
    byband=defaultdict(int)
    for x,w in atoms.items():
        J=x.bit_length()-1
        byband[J]=max(byband[J],w)
    cover_upper=sum((1<<J)*w for J,w in byband.items())
    if not (10 * cover_upper <= 9 * (1 << K) * S):
        raise AssertionError('failed: 10 * cover_upper <= 9 * (1 << K) * S')
    out.append(dict(K=K,extra_clock=b,H=H,price_upper=cover_upper/((1<<K)*S),
                    largest_window_moment_upper=largest/((1<<K)*S),
                    max_image=max(xs),destination_bands=sorted(byband),
                    original_images_outside_cycle=sum(x>2 for x in xs),
                    density_numerators=dict(byband),
                    denominator=(1<<K)*S))
(OUTPUT / 'reset_certificate.json').write_text(json.dumps(out,indent=2)+'\n')
for row in out:
    print({k:v for k,v in row.items() if k not in ('density_numerators','denominator')})
