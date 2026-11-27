"""Necessary global integer-source phase bound and product check."""
from fractions import Fraction as F
from math import gcd, prod, log2
import random, json
from words import rho, build_word, coords, v3

def lower_bounds(alpha, J, H):
    t = len(alpha)
    a = sum(alpha)
    B = 2 ** H
    b = 3 ** v3(B - 1)
    g = gcd(2 ** a - 3 ** t, B + 1)
    outs = sorted(((j + 1) % t for j in J))
    lows = [None] * t
    ns = []
    for l, p in enumerate(outs):
        n = (outs[(l + 1) % len(outs)] - p) % t or t
        ns.append(n)
        rem = sum((alpha[(p + u) % t] for u in range(n)))
        for u in range(n):
            lows[(p + u) % t] = 1 + F(b * 3 ** u * 2 ** (rem - H), g)
            rem -= alpha[(p + u) % t]
    return (lows, g, ns)

def analyse(alpha, J, H, detail=False):
    t = len(alpha)
    a = sum(alpha)
    low, g, ns = lower_bounds(alpha, J, H)
    prodhi = prod((1 + F(1, 3 * l) for l in low))
    lam = F(2 ** a, 3 ** t)
    out = {'H': H, 't': t, 'a': a, 'g': g, 'ns': ns, 'product_excluded': lam > prodhi}
    if detail or lam <= prodhi:
        w, _ = build_word(alpha, J, H, 1)
        C, P = coords(w, H)
        sigma = [c['S'] / (2 ** H + 1) for c in C]
        bad = [i for i in range(t) if sigma[i] < low[i]]
        out.update(phase_excluded=bool(bad), bad=bad[:5], min_sigma=float(min(sigma)), min_lower=float(min(low)))
        if not bad:
            out.update(alpha=alpha, J=sorted(J), D=P['D'], M=P['M'])
    return out
