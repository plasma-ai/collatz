"""Conditional five-label construction, preserving actual coefficient gcds."""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm

from .exact import annular, cycle, load, need, norm, primitive, strip


def row(w, i):
    c = [0]*len(w)
    c[i] -= 3
    c[(i+1) % len(w)] += 1 << w[i]
    return c


def construct(w, i=None):
    epsilon, D, d, ns, xs = cycle(w)
    if i is None:
        i = next(i for i in range(len(w)) if w[i] == w[(i+1) % len(w)] == 1)
    j = next(j for j, a in enumerate(w) if a in (2, 3))
    need(w[i] == w[(i+1) % len(w)] == 1 and w[j] in (2, 3), 'rounding hypotheses')
    U = (1 << (w[j]-1))-1
    P = [0]*len(w)
    P[i], P[(i+1) % len(w)] = -1, 1
    phi = [(2**w[j]-3)*a+b for a, b in zip(row(w, i), row(w, j))]
    need(sum(phi) == 0 and sum(a*x for a, x in zip(phi, xs)) == 2*U*epsilon,
         'formal signed translation is realized on actual labels')
    delta = xs[(i+1) % len(w)]-xs[i]
    m = (delta+1)//2
    raw = [U*a-epsilon*m*b for a, b in zip(P, phi)]
    value = sum(a*x for a, x in zip(raw, xs))
    need(value == U*(delta-2*m) and -1 < value/U < 1, 'rounding lies strictly between the odd ties')
    need((value == 0) == (d == 1), 'nonvanishing uses exactly the proper denominator')
    if value:
        need(norm(value) < 1, 'conditional ordinary strict value')
    ls, us = annular(xs)
    Z = [F(0)]*len(w)
    for k, a in ((i, 3), ((i+1) % len(w), -5), ((i+2) % len(w), 2)):
        Z[k] += a
    need(sum(Z) == sum(a*x for a, x in zip(Z, xs)) == 0, 'consecutive-one zero identity')
    mu = sum(a/l for a, l in zip(Z, ls))
    need(mu != 0 and strip(mu.numerator) == strip(mu.denominator) == 1, 'annular defect has a unit correction')
    defect = sum(F(a, l) for a, l in zip(raw, ls))
    coeffs = [(F(a)-defect*z/mu)/l for a, z, l in zip(raw, Z, ls)]
    clear = lcm(*(a.denominator for a in coeffs))
    need(strip(clear) == 1, 'clear only two-prime-unit denominators')
    coeffs = [int(a*clear) for a in coeffs]
    common = gcd(*coeffs)
    if common:
        coeffs = [a//common for a in coeffs]
    final = sum(a*u for a, u in zip(coeffs, us))
    need(sum(coeffs) == sum(a*l for a, l in zip(coeffs, ls)) == 0, 'both annular equations')
    need(sum(a != 0 for a in coeffs) <= 5 and final == value*clear/(common or 1), 'five actual labels, legal primitive division')
    if final:
        need(gcd(*coeffs) == 1 and norm(final) < 1, 'primitive nonzero strict annular certificate')
    return {'support': sum(a != 0 for a in coeffs), 'vector': {k: str(a) for k, a in enumerate(coeffs) if a},
            'norm': str(norm(final)) if final else None, 'rounding_multiple': str(m)}


def run():
    out = {}
    for name in ('W1', 'W2', 'W3', 'W4', 'P'):
        w = load(name)
        _, _, _, _, xs = cycle(w)
        eligible = [i for i in range(len(w)) if w[i] == w[(i+1) % len(w)] == 1]
        out[name] = construct(w, min(eligible, key=xs.__getitem__))
    out['negative_control_17'] = construct([1, 1, 1, 2, 1, 1, 4])
    need(out['negative_control_17']['norm'] is None, 'integer control returns zero, never a certificate')
    count = 0
    for K in range(3, 8):
        for w in product(range(1, 5), repeat=K):
            if not primitive(w) or not any(a in (2, 3) for a in w):
                continue
            eligible = [i for i in range(K) if w[i] == w[(i+1) % K] == 1]
            if not eligible:
                continue
            epsilon, D, d, ns, xs = cycle(w)
            if epsilon < 0 or min(xs) <= 1:
                continue
            result = construct(w, eligible[-1])
            need(d > 1 and result['norm'] is not None, 'qualifying finite-source construction is strict')
            count += 1
    need(count == 637, 'complete stated labelled word range, periods three through seven')
    out['qualifying_words'] = count
    return out
