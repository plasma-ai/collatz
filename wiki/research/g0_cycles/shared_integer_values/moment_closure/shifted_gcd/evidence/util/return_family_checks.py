"""Exact expanding first-crossing return family in the integer cell (2,1)."""
from fractions import Fraction as F
from functools import reduce
from math import gcd, lcm
from pathlib import Path
from util.support import require
import json
HERE = Path(__file__).resolve().parents[1] / 'assets'
P = [1, 1, 1, 1, 1, 3, 3, 1, 3, 3]

def v2(n):
    require(n, 'exact obligation: n')
    return (abs(n) & -abs(n)).bit_length() - 1

def qv2(q):
    return v2(q.numerator) - v2(q.denominator)

def words(t):
    require(t >= 11, 'exact obligation: t >= 11')
    return [[1] * t, P + [9] if t == 11 else P + [7] + [1] * (t - 12) + [3]]

def trace(u, w):
    vals = [u]
    for e in w:
        n = 6 * u - 1
        require(n > 0 and qv2(n) == 0 and (qv2(3 * n + 1) == e) and (e % 2 == 1), 'exact obligation: n > 0 and qv2(n) == 0 and (qv2(3 * n + 1) == e) and (e % 2 == 1)')
        u = ((3 * n + 1) / 2 ** e + 1) / 6
        vals.append(u)
    return vals

def macro(u, t):
    return 3 ** t * u / F(2 ** (t + 8)) + F(1, 8)

def signature(f, g):
    if f[0] > g[0]:
        f, g = (g, f)
    ratio = g[0] / f[0]
    ll = 0
    while ratio > 1 and ratio % 4 == 0:
        ratio /= 4
        ll += 1
    require(ratio == 1, 'exact obligation: ratio == 1')
    a = 4 ** ll * f[1] - g[1]
    require(a.denominator == 1, 'exact obligation: a.denominator == 1')
    return (ll, int(a))

def crossing(s):
    ll, a = s
    return ll > 0 and 4 ** ll - 1 < 9 * a and (6 * a < 4 ** ll - 1)

def affine(w, init):
    A, C = init
    out = [init]
    for e in w:
        k = (e - 1) // 2
        A, C = (F(3, 2 ** e) * A, (3 * C + F(4 ** k - 1, 3)) / 2 ** e)
        out.append((A, C))
    return out
samples = []
for t in range(11, 101):
    z = 7 if t % 2 == 0 else 5
    u = F(2 ** (t + 5) * z)
    v = 256 * u - 32
    ws = words(t)
    paths = [trace(u, ws[0]), trace(v, ws[1])]
    end = sorted([p[-1] for p in paths])
    up = macro(u, t)
    require(end == [up, 256 * up - 32], 'exact obligation: end == [up, 256 * up - 32]')
    fs = affine(ws[0], (F(1), F(0)))
    gs = affine(ws[1], (F(256), F(-32)))
    sigs = [signature(f, g) for f, g in zip(fs, gs)]
    require(sigs[0] == sigs[-1] == (4, 32), 'exact obligation: sigs[0] == sigs[-1] == (4, 32)')
    require(not any((crossing(s) for s in sigs[1:-1])), 'exact obligation: not any((crossing(s) for s in sigs[1:-1]))')
    if t <= 15:
        samples.append(dict(t=t, input=int(u), output=str(up), word=ws, signatures=sigs))
repeats = []
for count in range(1, 13):
    mod = 2 ** (22 * count)
    u = F(-524288 * pow(588665, -1, mod) % mod)
    require(u > 0, 'exact obligation: u > 0')
    start = u
    v = u * 256 - 32
    for j in range(count):
        z = 588665 * u + 524288
        before = qv2(z)
        p0 = trace(u, words(14)[0])
        p1 = trace(v, words(14)[1])
        u, v = sorted([p0[-1], p1[-1]])
        require(u.denominator == v.denominator == 1 and v == 256 * u - 32, 'exact obligation: u.denominator == v.denominator == 1 and v == 256 * u - 32')
        require(qv2(588665 * u + 524288) == before - 22, 'exact obligation: qv2(588665 * u + 524288) == before - 22')
    require(u > start, 'exact obligation: u > start')
    repeats.append(dict(count=count, input=str(start), output=str(u)))
controls = []
for ts in [(13, 14), (13, 14, 14)]:
    A = F(1)
    C = F(0)
    for t in ts:
        A, C = (3 ** t * A / 2 ** (t + 8), 3 ** t * C / 2 ** (t + 8) + F(1, 8))
    require(A < 1, 'exact obligation: A < 1')
    u0 = C / (1 - A)
    u = u0
    seqs = [[], []]
    pair = [u0, 256 * u0 - 32]
    order = [0, 1]
    for t in ts:
        require(qv2(u) == t + 5, 'exact obligation: qv2(u) == t + 5')
        for j, w in enumerate(words(t)):
            seqs[order[j]].extend(w)
        pair = [trace(pair[0], words(t)[0])[-1], trace(pair[1], words(t)[1])[-1]]
        pair.reverse()
        order.reverse()
        u = macro(u, t)
        require(pair == [u, 256 * u - 32], 'exact obligation: pair == [u, 256 * u - 32]')
    require(u == u0, 'exact obligation: u == u0')
    w = seqs[0] + seqs[1] if len(ts) % 2 else seqs[0]
    vals = trace(u0, w)
    require(vals[-1] == u0, 'exact obligation: vals[-1] == u0')
    xs = [6 * x - 1 for x in vals[:-1]]
    q = lcm(*(x.denominator for x in xs))
    ns = [int(x * q) for x in xs]
    G = reduce(gcd, (n + q for n in ns))
    period = len(set(xs))
    require(len(xs) == period and min(xs) > 1 and (gcd(q, reduce(gcd, ns)) == 1), 'exact obligation: len(xs) == period and min(xs) > 1 and (gcd(q, reduce(gcd, ns)) == 1)')
    controls.append(dict(t_word=ts, macro_fixed=str(u0), macro_A=str(A), macro_C=str(C), length=len(xs), E=sum(w), q=q, G=G, min_x=str(min(xs)), max_x=str(max(xs)), all_integral_U=all((x.denominator == 1 for x in vals)), numerator_word=ns, exponents=w))
report = dict(samples=samples, repeated_expanding_returns=repeats, closed_rational_controls=controls)
require(json.loads(json.dumps(report)) == json.loads((HERE / 'mixed_return_controls.json').read_text()), 'regenerated return witnesses equal retained inputs')
print(json.dumps(dict(tests=90, repeat_tests=12, controls=[{k: v for k, v in c.items() if k not in ('numerator_word', 'exponents')} for c in controls]), indent=2))
