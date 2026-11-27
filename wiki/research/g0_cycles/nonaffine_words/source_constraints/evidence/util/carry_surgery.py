"""Exact fixed-total exponent transfers, retaining the full source forcing."""
from pathlib import Path
HERE = Path(__file__).resolve().parents[1] / 'assets'
import json
from fractions import Fraction as Q
from math import gcd
from pathlib import Path
from centred import source, orbit

def carry(w, m=3):
    c, b = (0, 1)
    for e in w:
        c = m * c + b
        b <<= e
    return (c, b - m ** len(w))

def canon(w):
    w = tuple(w)
    return min((w[i:] + w[:i] for i in range(len(w))))

def cycle(w, m, d):
    c, D = carry(w, m)
    if d * c % D:
        return None
    x = d * c // D
    xs, v, t = orbit(x, m, d, len(w) + 1)
    if not (t == 0 and len(w) % len(v) == 0):
        raise ValueError('t == 0 and len(w) % len(v) == 0')
    if not tuple(v) * (len(w) // len(v)) == tuple(w):
        raise ValueError('tuple(v) * (len(w) // len(v)) == tuple(w)')
    return (xs, v)

def moves(w, m, d):
    xs, v = cycle(w, m, d)
    if not len(v) == len(w):
        raise ValueError('len(v) == len(w)')
    source_rank = (len(v), max(xs))
    rec = dict(word=w, m=m, d=d, maximum=max(xs), modulus=abs(carry(w, m)[1]) // gcd(carry(w, m)[1], d), tested=0, admitted=0, improving=[])
    unique = set()
    for i, e in enumerate(w):
        if e == 1:
            continue
        for j in range(len(w)):
            if i == j:
                continue
            f = list(w)
            f[i] -= 1
            f[j] += 1
            key = canon(f)
            if key in unique:
                continue
            unique.add(key)
            rec['tested'] += 1
            target = cycle(f, m, d)
            if target is None:
                continue
            ys, u = target
            rec['admitted'] += 1
            if min(xs) > 0 and min(ys) > 0 and (len(u) > 1) and ((len(u), max(ys)) < source_rank):
                rec['improving'].append(dict(i=i, j=j, word=u, maximum=max(ys), period=len(u), conductor=abs(d) // gcd(d, ys[0])))
    return rec

def main():
    f1 = (1, 1, 1, 1, 3, 2, 1, 2, 1, 2, 1, 2, 1, 2, 3)
    cases = []
    for name, w in [('terminal', f1), ('prime', (1,) * 12 + (2, 3, 7)), ('native5', (1, 2, 2))]:
        xs, d = source(w)
        cases.append((name, w, 3, d))
    for m, d, seed in [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17), (3, 1, -1), (3, 1, -5), (3, 1, -17)]:
        xs, w, t = orbit(seed, m, d, 100)
        if not t == 0:
            raise ValueError('t == 0')
        cases.append((f'{m}x{d:+d}_{seed}', w, m, d))
    result = {}
    for name, w, m, d in cases:
        r = moves(w, m, d)
        result[name] = r
        pass
    chain = []
    w = f1
    d = 2428309
    for level in range(100):
        r = moves(w, 3, d)
        chain.append(r)
        if not r['improving']:
            break
        best = min(r['improving'], key=lambda v: (v['period'], v['maximum']))
        w = canon(best['word'])
        pass
    else:
        raise ValueError('descent cap')
    result['chain'] = chain
    pass
    return result
