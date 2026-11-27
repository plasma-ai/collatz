"""Exact tests of the phase-tangent interface and corrected integer suffixes.

These are finite tests of the written proof's interfaces, not an asymptotic
certificate. The counterexamples test the unnecessary fixed tie policy.
"""
from itertools import product
from pathlib import Path
import sys
from collections import Counter
import json
import random
HERE = Path(__file__).resolve().parent
OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
rng = random.Random(8281)

def require(x, label):
    if not x:
        raise AssertionError(label)

def step(x, support, weights, ops, b):
    out = [x[0]]
    for i in range(1, len(x)):
        vals = [x[j] + weights[b][i - 1][j - 1] for j in support[b][i - 1]]
        out.append(max(x[0], (min if ops[b][i - 1] else max)(vals)))
    return out

def rec(pi, support, ops, b):
    out = [pi[0]]
    for i in range(1, len(pi)):
        vals = [pi[j] for j in support[b][i - 1]]
        out.append(max(pi[0], (min if ops[b][i - 1] else max)(vals)))
    return out

def tangent(x, pi, support, weights, ops, b):
    out = [x[0]]
    for i in range(1, len(x)):
        fun = min if ops[b][i - 1] else max
        rate = fun((pi[j] for j in support[b][i - 1]))
        val = fun((x[j] + weights[b][i - 1][j - 1] for j in support[b][i - 1] if pi[j] == rate))
        if rate < pi[0]:
            val = x[0]
        elif rate == pi[0]:
            val = max(x[0], val)
        out.append(val)
    return out
local = 0
for d in (2, 3, 4, 5):
    for _ in range(300):
        support = [[[j for j in range(1, d + 1) if rng.randrange(2)] for _ in range(d)] for _ in (0, 1)]
        for rows in support:
            for row in rows:
                if not row:
                    row.append(rng.randrange(1, d + 1))
        weights = [[[rng.randrange(-7, 8) for _ in range(d)] for _ in range(d)] for _ in (0, 1)]
        ops = [[rng.randrange(2) for _ in range(d)] for _ in (0, 1)]
        pi = [0] + [rng.randrange(4) for _ in range(d)]
        err = [0] + [rng.randrange(-20, 21) for _ in range(d)]
        t = 80
        x = [t * p + e for p, e in zip(pi, err)]
        for b in (0, 1):
            hn = tangent(err, pi, support, weights, ops, b)
            pn = rec(pi, support, ops, b)
            val = step(x, support, weights, ops, b)
            require(val == [t * p + h for p, h in zip(pn, hn)], 'separated rate equality')
            require(tangent(x, pi, support, weights, ops, b) == val, 'tangent translation')
            local += 1

def T(n, c=1):
    return n // 2 if n % 2 == 0 else (3 * n + c) // 2

def suffix_segment(gamma, j, s, K, c):
    r = gamma
    for i in range(j, s):
        for bit in (0, 1):
            cand = r + (bit << i)
            z = cand
            for _ in range(i):
                z = T(z, c)
            if z % 2:
                r = cand
                break
        else:
            raise AssertionError('parity lift')
    z = r
    o = 0
    for _ in range(s):
        o += z % 2
        z = T(z, c)
    q = 3 ** o
    C = (1 << s) * z - q * r
    e = c * (1 << s + 1) + C
    rho = e * pow(2, -(K + s + 1), q) % q
    a2 = (r + c) * pow(3, -K, 1 << s) % (1 << s)
    mod = q * (1 << s)
    a0 = (rho + q * ((a2 - rho) * pow(q, -1, 1 << s) % (1 << s))) % mod
    a = a0 + mod * (1 << 8 * K // 5)
    n = a * (1 << K) - c
    numerator = (1 << s + 1) * n - C
    require(numerator % q == 0, 'integer x')
    x = numerator // q
    y = a * 3 ** K - c
    require(x > 0 and y > 0, 'positive endpoints')
    require(x % (1 << s) == r == y % (1 << s), 'full s-bit suffix')
    require(r % (1 << j) == gamma, 'prescribed terminal word')
    require(rho % 3 != 0, 'primitive period numerator')
    z = x
    for _ in range(s + 1 + K):
        z = T(z, c)
    require(z == y, 'literal orbit endpoint')
    return dict(c=c, gamma=gamma, j=j, s=s, K=K, odd=o, x=str(x), y=str(y))
segments = []
for c in (1, -1):
    for j in range(1, 8):
        for gamma in range(1, 1 << j, 2):
            for extra in (1, 4):
                for K in (3, 19):
                    segments.append(suffix_segment(gamma, j, j + extra, K, c))

def debruijn(n):
    a = [0] * (2 * n)
    seq = []

    def db(t, p):
        if t > n:
            if n % p == 0:
                seq.extend(a[1:p + 1])
        else:
            a[t] = a[t - p]
            db(t + 1, p)
            for j in range(a[t - p] + 1, 2):
                a[t] = j
                db(t + 1, t)
    db(1, 1)
    return seq
tie_witnesses = []
for J in range(2, 9):
    q = debruijn(J)
    sums = [0]
    for b in q:
        sums.append(sums[-1] + (1 if b == 0 else -1))
    require(sums[-1] == 0, 'balanced de Bruijn cycle')
    imin = min(range(len(q)), key=sums.__getitem__)
    imax = max(range(len(q)), key=sums.__getitem__)
    pos = q[imin:] + q[:imin]
    neg = q[imax:] + q[:imax]
    for cyc in (pos, neg):
        counts = Counter((tuple((cyc * 2)[i:i + J]) for i in range(len(cyc))))
        require(len(counts) == 2 ** J and set(counts.values()) == {1}, 'exact cyclic fairness')
    word = [0] + pos * 20 + [1, 1] + neg * 20
    b = c = 0
    selections = Counter()
    for k, digit in enumerate(word):
        if digit == 1 and k > 0:
            selections['b' if b < c else 'c' if c < b else 'tie'] += 1
        b += digit == 0
        c += digit == 1
    require(selections['b'] >= 10 * len(q) and selections['c'] >= 10 * len(q), 'both tied-rate choices have positive frequency')
    tie_witnesses.append(dict(J=J, positive_period=pos, negative_period=neg, counts=dict(selections), length=len(word)))
for multiplier, constant, cycle in ((3, -1, [5, 7, 10, 5]), (5, 1, [1, 3, 8, 4, 2, 1])):
    for x, y in zip(cycle, cycle[1:]):
        require((x // 2 if x % 2 == 0 else (multiplier * x + constant) // 2) == y, 'bounded control cycle')
summary = dict(local_tangent_checks=local, full_suffix_segments=len(segments), tie_witnesses=len(tie_witnesses), scope='Exact finite interfaces and counterexamples only; asymptotic results use the written proofs.')
(OUT / 'exact_interfaces.json').write_text(json.dumps(dict(summary=summary, segments=segments, tie_witnesses=tie_witnesses), indent=1))
print(json.dumps(summary))
