"""Exact shortest-image/shadow comparisons; finite tests, no asymptotic inference."""
from fractions import Fraction as F
from pathlib import Path
from math import gcd, log2
import json
import sys
import time

ROOT = next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file())
UTIL = ROOT / 'wiki/theory/g1_tower/L3356_short_contact_primitive_witness/evidence/util'
sys.path.insert(0, str(UTIL))
import kernel as k
from words import critical_entropic

OUT = Path(__file__).resolve().parents[1]/'output/shadows.jsonl'
sys.set_int_max_str_digits(0)


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def val(x):
    x = F(x)
    if not x:
        return None
    return k.v2(x)


def parity_shadow(bank, word, a, eta):
    x = (bank - eta) / (a - 2)
    if x.denominator % 2 == 0:
        return dict(two_integral=False, seed=str(x), agreement=0)
    initial = x
    match = 0
    first_descent = None
    first_bounded = None
    for t, bit in enumerate(word):
        actual = x.numerator % 2
        if actual != bit:
            break
        x = (a * x + eta) / 2 if actual else x / 2
        match += 1
        if first_descent is None and abs(x) < abs(initial):
            first_descent = match
        if first_bounded is None and abs(x) <= 3:
            first_bounded = match
    return dict(two_integral=True, seed=str(initial), agreement=match,
                censored=match == len(word), first_absolute_descent=first_descent,
                first_abs_at_most_three=first_bounded, state_at_end=str(x))


def inspect(label, word, n, N, support, a=3, eta=1, Y=2**89):
    begin = time.monotonic()
    f, J, tau = k.c.source_data(word, N + 1, eta)
    obj = k.snapshot(f, J, n, N, support, a, Y)
    out = dict(label=label, n=n, N=N, a=a, eta=eta, support=len(support),
               kernel=obj['kernel'], image_rank=obj['image_rank'])
    if obj['image_rank'] != 2:
        return out
    M = obj['M']
    form = k.mat_list(obj['Q'])
    red, _ = k.c.Q.gauss([[obj['a2'],obj['b2']],[0,obj['c2']]], form)
    guardred, _ = k.c.Q.gauss([[a*obj['a2'],a*obj['b2'] % obj['c2']],
                              [0,obj['c2']]], form)
    points = [('shortest_full',red[0]),('second_full',red[1]),
              ('first_slope_filtered',guardred[0]),('guard_minimum',obj['w'])]
    residue = k.c.Q.bank_residue(word, min(len(word),M+1500),a,eta)
    rows=[]
    for name, w in points:
        u,v=map(int,w)
        require((u*residue+v)%2**M==0, 'complete source congruence')
        norm2 = k.c.Q.quadratic(w,w,form)
        rows.append(dict(name=name,u=str(u),v=str(v),v2_u=val(u),v2_v=val(v),
                         gcd=str(gcd(u,v)),guard=(u%a==0 and v%a!=0),
                         norm_bits=k.c.bitlog(norm2)/2,
                         normalized_bits=k.c.bitlog(norm2)/2-n*log2(a)))
        if u:
            bank=F(-v,u)
            shadow=parity_shadow(bank,word,a,eta)
            lower=M-val(u)
            if lower>0:
                require(shadow['two_integral'], 'positive precision implies integral seed')
                require(shadow['agreement']>=lower, 'slope-adjusted shadow bound')
            rows[-1].update(bank=str(bank), lower_agreement=max(0,lower), **shadow)
    out.update(M=M,a2_bits=val(obj['a2']),c2_bits=val(obj['c2']),rows=rows,
               margin=M-k.c.bitlog(obj['l1'])-k.c.bitlog(obj['price']),
               seconds=time.monotonic()-begin)
    return out


def emit(out):
    with OUT.open('a') as f:
        f.write(json.dumps(out)+'\n')
    brief={k:v for k,v in out.items() if k!='rows'}
    brief['rows']=[{k:v for k,v in r.items() if k not in
                   ('u','v','seed','bank','state_at_end')} for r in out.get('rows',[])]
    print(json.dumps(brief),flush=True)
