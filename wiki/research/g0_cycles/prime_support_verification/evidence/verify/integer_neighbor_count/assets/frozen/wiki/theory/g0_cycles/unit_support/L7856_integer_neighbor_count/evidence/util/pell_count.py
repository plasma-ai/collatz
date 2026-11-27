"""Exact elementary Pell checks and complete fixed-support enumeration.

The finite index bound is proved in the owning claim proof, section 3. No primitive divisor,
S-unit, or externally supplied enumeration theorem is called.
"""

from __future__ import annotations

import itertools
from math import isqrt, prod

from .checks import require


def smooth(n, S):
    for p in S:
        while n % p == 0:
            n //= p
    return n == 1


def valuation(n, p):
    require(n > 0, 'Exact obligation failed: n > 0')
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def fundamental(D):
    """First norm-one continued-fraction convergent; exact integer arithmetic."""
    a0 = isqrt(D)
    require(a0 * a0 != D, 'Exact obligation failed: a0 * a0 != D')
    m, d, a = (0, 1, a0)
    h0, h1, k0, k1 = (0, 1, 1, 0)
    while True:
        h0, h1 = (h1, a * h1 + h0)
        k0, k1 = (k1, a * k1 + k0)
        if h1 * h1 - D * k1 * k1 == 1:
            return (h1, k1)
        m = d * a - m
        d = (D - m * m) // d
        a = (a0 + m) // d


def pell_step(x, y, u, v, D):
    return (x * u + D * y * v, x * v + y * u)


def canonical_label(t, S):
    z = 4 * t * (t + 1)
    D, y = (1, 1)
    for p in S:
        e = valuation(z, p)
        if e:
            d = 1 if e % 2 else 2
            D *= p**d
            y *= p ** ((e - d) // 2)
            z //= p**e
    require(
        z == 1 and (2 * t + 1) ** 2 - D * y * y == 1,
        'Exact obligation failed: z == 1 and (2 * t + 1) ** 2 - D * y * y == 1',
    )
    require(
        all((D % p == 0 for p in S if y % p == 0)),
        'Exact obligation failed: all((D % p == 0 for p in S if y % p == 0))',
    )
    return (D, y)


def local_data(D, u, v, p):
    if p == 2:
        r = 1 if v % 2 == 0 else 2
    else:
        x, y = (1, 0)
        for r in range(1, p + 2):
            x, y = ((x * u + D * y * v) % p, (x * v + y * u) % p)
            if y == 0:
                break
        else:
            raise AssertionError('no rank of apparition in proved range')
    x, y = (1, 0)
    for _ in range(r):
        x, y = pell_step(x, y, u, v, D)
    c = valuation(y, p) - valuation(r, p)
    require(c >= 0, 'Exact obligation failed: c >= 0')
    return (r, c)


def enumerate_support(S):
    pairs = set()
    certificates = []
    for exps in itertools.product([0, 1], repeat=len(S)):
        D = prod((p**e for p, e in zip(S, exps)))
        if D == 1:
            continue
        u, v = fundamental(D)
        if not smooth(v, S):
            certificates.append(dict(D=D, u=u, v=v, excluded=True))
            continue
        local = {p: local_data(D, u, v, p) for p in S}
        K = prod((p**c for p, (_, c) in local.items()))
        M = max(3, 2 * (K - 1).bit_length() + 2)
        x, y = (1, 0)
        hits = []
        for n in range(1, M + 1):
            x, y = pell_step(x, y, u, v, D)
            for p, (r, c) in local.items():
                prediction = 0 if n % r else c + valuation(n, p)
                require(valuation(y, p) == prediction, (D, p, n, y, prediction))
            if smooth(y, S):
                require(y <= K * n, 'Exact obligation failed: y <= K * n')
                if x % 2 == 1:
                    t = (x - 1) // 2
                    require(
                        smooth(t, S) and smooth(t + 1, S),
                        'Exact obligation failed: smooth(t, S) and smooth(t + 1, S)',
                    )
                    pairs.add(t)
                    hits.append((n, t))
        require(2**M > K * (M + 1), 'Exact obligation failed: 2 ** M > K * (M + 1)')
        certificates.append(dict(D=D, u=u, v=v, local=local, K=K, M=M, hits=hits))
    labels = {}
    for t in sorted(pairs):
        D, y = canonical_label(t, S)
        require(
            fundamental(D) == (2 * t + 1, y),
            'Exact obligation failed: fundamental(D) == (2 * t + 1, y)',
        )
        require(D not in labels, 'Exact obligation failed: D not in labels')
        labels[D] = t
    B = 2 * 3 ** (len(S) - 1) - 2 ** (len(S) - 1)
    require(len(pairs) <= B, 'Exact obligation failed: len(pairs) <= B')
    return dict(
        S=S,
        values=sorted(pairs),
        count=len(pairs),
        maximum=max(pairs),
        bound=B,
        labels=labels,
        certificates=certificates,
    )


def run(data):
    out = {}
    checked = 0
    for D in range(2, 501):
        if isqrt(D) ** 2 == D:
            continue
        u, v = fundamental(D)
        x, y = (1, 0)
        for n in range(1, 16):
            x, y = pell_step(x, y, u, v, D)
            remainder = y
            g = D
            p = 2
            while p * p <= g:
                if g % p == 0:
                    while g % p == 0:
                        g //= p
                    while remainder % p == 0:
                        remainder //= p
                p += 1
            if g > 1:
                while remainder % g == 0:
                    remainder //= g
            if remainder == 1:
                require(n == 1, (D, n, x, y))
            checked += 1
    out['minimal_lemma_checks'] = checked
    for S in [
        [2],
        [2, 3],
        [2, 3, 5],
        [2, 3, 5, 7],
        [2, 3, 5, 7, 11, 13, 17],
        [2, 3, 5, 11, 13, 83],
        [2, 3, 5, 17, 43],
    ]:
        row = enumerate_support(S)
        out[','.join(map(str, S))] = row
    old = data['completion_tests']
    exact = set(out['2,3,5,7,11,13,17']['values'])
    require(
        set(old['paths']['path7']['both']) == exact,
        "Exact obligation failed: set(old['paths']['path7']['both']) == exact",
    )
    return out
