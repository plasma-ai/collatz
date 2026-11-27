"""Exact first test of height descent with a fixed positive swap loop.

All ordinary integral examples here have an explicitly displayed forcing d.
No example is asserted to be a forcing-one integer countercycle.
"""
from fractions import Fraction as Q
from math import gcd, lcm
from exact_tools import source, primitive
import random

def least_period(word):
    pi = [0] * len(word)
    for i in range(1, len(word)):
        j = pi[i - 1]
        while j and word[i] != word[j]:
            j = pi[j - 1]
        if word[i] == word[j]:
            j += 1
        pi[i] = j
    p = len(word) - pi[-1]
    return p if len(word) % p == 0 else len(word)

def phases(alpha, rev, H):
    w, signs, xs, ys, D, M = source(alpha, rev, H)
    B, Delta = (1 << H, D * M)
    pairs = [(Q(x, Delta), Q(y, Delta)) if s > 0 else (Q(y, Delta), Q(x, Delta)) for s, x, y in zip(signs, xs, ys)]
    uv = [(B * (l - s) / (B * B - 1), (B * B * s - l) / (B * B - 1)) for l, s in pairs]
    return (w, pairs, uv)

def test(alpha, rev, H, extra=1):
    w, pairs, uv = phases(alpha, rev, H)
    d = extra * lcm(*(x.denominator for pair in pairs for x in pair))
    uv = [(d * u, d * v) for u, v in uv]
    delta = uv[0][0].denominator
    if not all((u.denominator == v.denominator == delta for u, v in uv)):
        raise RuntimeError('Failed obligation: all((u.denominator == v.denominator == delta for u, v in uv))')
    allowed = []
    for h in range(H + 1):
        b = 1 << h
        lift = [(b * u + v, u / b + v) for u, v in uv]
        integral = all((x.denominator == 1 for pair in lift for x in pair))
        expected = (b - (1 << H)) % delta == 0
        if not integral == expected:
            raise RuntimeError('Failed obligation: integral == expected')
        if integral:
            if not all((x > 0 and x.numerator % 2 for pair in lift for x in pair)):
                raise RuntimeError('Failed obligation: all((x > 0 and x.numerator % 2 for pair in lift for x in pair))')
            allowed.append(h)
            if h < H:
                if not max((x for pair in lift for x in pair)) < max((d * x for pair in pairs for x in pair)):
                    raise RuntimeError('Failed obligation: max((x for pair in lift for x in pair)) < max((d * x for pair in pairs for x in pair))')
        if h:
            neww, newpairs, newuv = phases(alpha, rev, h)
            if not all((lift[i] == tuple((d * x for x in newpairs[i])) for i in range(len(alpha)))):
                raise RuntimeError('Failed obligation: all((lift[i] == tuple((d * x for x in newpairs[i])) for i in range(len(alpha))))')
            if not all((uv[i] == tuple((d * x for x in newuv[i])) for i in range(len(alpha)))):
                raise RuntimeError('Failed obligation: all((uv[i] == tuple((d * x for x in newuv[i])) for i in range(len(alpha))))')
            if not least_period(w) == least_period(neww):
                raise RuntimeError('Failed obligation: least_period(w) == least_period(neww)')
        else:
            zs = [u + v for u, v in uv]
            if not all((zs[(i + 1) % len(alpha)] == (3 * zs[i] + d) / (1 << alpha[i]) for i in range(len(alpha)))):
                raise RuntimeError('Failed obligation: all((zs[(i + 1) % len(alpha)] == (3 * zs[i] + d) / (1 << alpha[i]) for i in range(len(alpha))))')
    return dict(H=H, forcing=d, delta=delta, allowed=allowed, primitive=primitive(w), first_pair=tuple((d * x for x in pairs[0])))
print('irreducible forcing-59 control', test([1, 1, 3], {2}, 2))
print('height-descent control', test([1, 1, 7], {2}, 6, extra=7))
random.seed(21773)
count = descended = folded = 0
for trial in range(600):
    H = random.randrange(1, 12)
    t = random.randrange(4, 14)
    r = random.choice([1, 3])
    rev = set(random.sample(range(t), r))
    alpha = [random.randrange(1, 4) + (H if j in rev else 0) for j in range(t)]
    if 1 << sum(alpha) <= 3 ** t:
        continue
    out = test(alpha, rev, H)
    count += 1
    descended += min(out['allowed']) < H
    folded += 0 in out['allowed']
print(dict(exact_cases=count, descended=descended, folded=folded))
H = 37
t = 7715031296794775362837601688
a = 12228035297309831655814100160
B = 1 << H
gd = gcd(B + 1, pow(2, a, B + 1) - pow(3, t, B + 1))
gm = gcd(B - 1, pow(2, a, B - 1) + pow(3, t, B - 1))
G = gd * gm
if not (gd, gm) == (45812984491, 616318177):
    raise RuntimeError('Failed obligation: (gd, gm) == (45812984491, 616318177)')
for modulus in (gd, G):
    if not pow(2, 74, modulus) == 1:
        raise RuntimeError('Failed obligation: pow(2, 74, modulus) == 1')
    if not (pow(2, 37, modulus) != 1 and pow(2, 2, modulus) != 1):
        raise RuntimeError('Failed obligation: pow(2, 37, modulus) != 1 and pow(2, 2, modulus) != 1')
    if not [h for h in range(38) if (pow(2, h, modulus) - pow(2, 37, modulus)) % modulus == 0] == [37]:
        raise RuntimeError('Failed obligation: [h for h in range(38) if (pow(2, h, modulus) - pow(2, 37, modulus)) % modulus == 0] == [37]')
print('H37 scalar control: ord_gD(2)=ord_G(2)=74; no lower height at denominator G')
if not (pow(2, 4, 5) == 1 and pow(2, 2, 5) != 1):
    raise RuntimeError('Failed obligation: pow(2, 4, 5) == 1 and pow(2, 2, 5) != 1')
print('forcing-59 control: ord_delta(2)=4>H=2; no lower height')
print('same-loop rank tests passed: positive h preserves primitive period; lower h reduces maximum')
