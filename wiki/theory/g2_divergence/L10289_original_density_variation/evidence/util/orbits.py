"""Exact finite orbit and collision calculations. No quadrature or asymptotic inference."""
import json
from collections import defaultdict
from pathlib import Path
BASE = Path(__file__).resolve().parent

def step(x, a=3, c=1):
    return x // 2 if x % 2 == 0 else (a * x + c) // 2

def complete(n, a=3, c=1, cap=10000):
    xs, seen = ([], {})
    while n not in seen and len(xs) < cap:
        seen[n] = len(xs)
        xs.append(n)
        n = step(n, a, c)
    return (xs, seen.get(n))

def v2(y):
    if not y > 0:
        raise ValueError('Failed: y > 0')
    return (y & -y).bit_length() - 1

def full_pd_flags(xs, cycle):
    if not cycle is not None:
        raise ValueError('Failed: cycle is not None')
    p = len(xs) - cycle
    tail = xs + xs[cycle:] * 2
    ds = [v2(x + 1) for x in tail]
    flags = [all((3 * ds[j] - 2 * (j - k) <= 3 * ds[k] for j in range(k, len(xs) + p))) for k in range(len(xs))]
    return (ds[:len(xs)], flags)

def collisions(xs, flags=None):
    out = []
    for h in range(1, len(xs)):
        seen = defaultdict(list)
        for u in range(len(xs) - h):
            delta = xs[u + h] - xs[u]
            for t in seen[delta]:
                if flags is None or flags[t]:
                    out.append(dict(t=t, g=u - t, h=h, states=[xs[t], xs[t + h], xs[u], xs[u + h]], delta=delta))
            seen[delta].append(u)
    return out

def affine(xs, i, length):
    a, b = (1, 0)
    for j in range(length):
        odd = xs[i + j] % 2
        if odd:
            a *= 3
            b = 3 * b + 2 ** j
    return (a, b)

def word_equation(xs, row):
    t, g, h = (row['t'], row['g'], row['h'])
    ah, bh = affine(xs, t, h)
    ag, bg = affine(xs, t, g)
    ap, bp = affine(xs, t + g, h)
    det = 2 ** g * ah + ag * 2 ** h - 2 ** (g + h) - ag * ap
    num = (ap - 2 ** h) * bg + 2 ** g * (bp - bh)
    if not (det % 2 and xs[t] * det == num):
        raise ValueError('Failed: det % 2 and xs[t] * det == num')
    return dict(D=det, Num=num)
