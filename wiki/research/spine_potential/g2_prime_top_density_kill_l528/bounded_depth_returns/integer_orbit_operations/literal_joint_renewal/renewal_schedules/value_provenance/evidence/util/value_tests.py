"""Exact local-price repair and finite first tests; no supplier is presumed.

The entry point records reproducible results in evidence/output/.
The native window family is an optimistic all-row diagnostic: its rows are
not asserted to have literal positive partial-clearing provenance.
"""

from __future__ import annotations

import importlib.util
import json
import math
import random
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path

ROOT = next(
    (p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').exists())
)
OUT = Path(__file__).resolve().parent
PATH = (
    ROOT
    / 'wiki/theory/g2_divergence/L11333_exact_local_row_census/evidence/util/row_census.py'
)
spec = importlib.util.spec_from_file_location('census', PATH)
census = importlib.util.module_from_spec(spec)
spec.loader.exec_module(census)


def vp(z, p):
    if not z:
        raise ArithmeticError('z')
    z, v = (abs(z), 0)
    while z % p == 0:
        z //= p
        v += 1
    return v


def primitive(a, b):
    if a == 0:
        return None
    g = math.gcd(a, b)
    if a < 0:
        g = -g
    return (a // g, b // g)


def exact(n, p, state, row):
    t, X, s, C = state
    a, b = row
    if not (a > 0 and math.gcd(a, b) == 1):
        raise ArithmeticError('a > 0 and math.gcd(a, b) == 1')
    Z = a * X + b
    if not Z:
        raise ArithmeticError('Z')
    al, be, e2, ep = (vp(Z, 2), vp(Z, p), vp(a, 2), vp(a, p))
    K = census.nonS(Z, p)
    h = math.gcd(p**s * a, 2**t * b + C * a)
    if not h == 2 ** min(e2, t) * p ** min(be, s):
        raise ArithmeticError('h == 2 ** min(e2, t) * p ** min(be, s)')
    A, B = (p**s * a // h, (2**t * b + C * a) // h)
    E = A * n + B
    Q = F(2 ** vp(E, 2), A + abs(B))
    theta = F(E, A)
    f = (1 + abs(theta - n)) / abs(theta)
    P = max(a, abs(b))
    N = F(P, 1) / Q
    J = abs(E) // 2 ** vp(E, 2)
    if not J == K * p ** max(be - s, 0):
        raise ArithmeticError('J == K * p ** max(be - s, 0)')
    if not N == f * P * K * p ** max(be - s, 0):
        raise ArithmeticError('N == f * P * K * p ** max(be - s, 0)')
    if not vp(E, 2) - vp(A, 2) == t + al - e2:
        raise ArithmeticError('vp(E, 2) - vp(A, 2) == t + al - e2')
    if not vp(A, p) == s + ep - min(be, s):
        raise ArithmeticError('vp(A, p) == s + ep - min(be, s)')
    if not N >= F(P * K, max(1, abs(n))):
        raise ArithmeticError('N >= F(P * K, max(1, abs(n)))')
    return dict(
        row=row,
        A=A,
        B=B,
        E=E,
        Q=Q,
        N=N,
        P=P,
        K=K,
        alpha=al,
        beta=be,
        original_odd=J,
        f=f,
        proxy=F(a // (2**e2 * p**ep) * K) * max(F(1), F(abs(b), a)),
    )


def formula_tests():
    rng = random.Random(11335)
    counts = []
    for n, p in [(31, 3), (4194303, 3), (13, 5), (-5, 3)]:
        hs = census.orbit(n, p, 70)
        checked = 0
        for _ in range(1000):
            row = primitive(rng.randrange(1, 120), rng.randrange(-300, 301))
            state = rng.choice(hs)
            if row[0] * state[1] + row[1] == 0:
                continue
            exact(n, p, state, row)
            checked += 1
        if n == 13:
            if not all((hs[t][1] == hs[t + 7][1] for t in range(50))):
                raise ArithmeticError(
                    'all((hs[t][1] == hs[t + 7][1] for t in range(50)))'
                )
        if n == -5:
            if not all((hs[t][1] == hs[t + 3][1] for t in range(50))):
                raise ArithmeticError(
                    'all((hs[t][1] == hs[t + 3][1] for t in range(50)))'
                )
        counts.append(dict(n=n, p=p, checked=checked))
    state = census.orbit(31, 3, 12)[12]
    examples = [exact(31, 3, state, r) for r in [(5, -7), (2, 1), (3, 1)]]
    examples.append(exact(31, 3, (0, 31, 0, 0), (1, -4)))
    collapse = []
    for X in [3, 31, 155, 1000]:
        a = 1
        for j in range(1, 100000):
            a *= 3
            k = (a * X).bit_length()
            hit = next(
                ((u, 2**u - a * X) for u in (k - 1, k) if abs(2**u - a * X) < a), None
            )
            if hit:
                u, b = hit
                if not (math.gcd(a, b) == 1 and census.nonS(a * X + b, 3) == 1):
                    raise ArithmeticError(
                        'math.gcd(a, b) == 1 and census.nonS(a * X + b, 3) == 1'
                    )
                collapse.append(dict(X=X, j=j, u=u, a=a, b=b, proxy=1, paid_PK=a))
                break
        else:
            raise AssertionError('finite proxy witness not found')
    return dict(counts=counts, examples=examples, proxy_collapse=collapse)


def word_map(word, p=3):
    P, C = (1, 0)
    for i, e in enumerate(word):
        if e == '1':
            P, C = (p * P, p * C + 2**i)
    return (P, 2 ** len(word), C)


def window_rows(hs, t, W=12):
    bits = ''.join((str(q[1] % 2) for q in hs[t : t + W]))
    raw = []
    for w in range(1, len(bits) + 1):
        P, H, C = word_map(bits[:w])
        raw.append((H - P, -C))
        if not (H - P) * hs[t][1] - C == H * (hs[t][1] - hs[t + w][1]):
            raise ArithmeticError(
                '(H - P) * hs[t][1] - C == H * (hs[t][1] - hs[t + w][1])'
            )
    rows = {primitive(*r) for r in raw}
    for r, q in combinations(raw, 2):
        for u, v in product((-2, -1, 1, 2), repeat=2):
            rows.add(primitive(u * r[0] + v * q[0], u * r[1] + v * q[1]))
    for rs in combinations(raw[:8], 3):
        for cs in product((-1, 1), repeat=3):
            rows.add(
                primitive(
                    sum((c * r[0] for c, r in zip(cs, rs))),
                    sum((c * r[1] for c, r in zip(cs, rs))),
                )
            )
    rows.discard(None)
    return sorted((r for r in rows if r[0] * hs[t][1] + r[1]))


def exact_pd(hs):
    if not hs[-1][1] == 1:
        raise ArithmeticError('hs[-1][1] == 1')
    D, result = (3, {})
    for t, X, s, C in reversed(hs):
        d = vp(X + 1, 2)
        D = max(3 * d, D - 2)
        result[t] = D == 3 * d
    return result


def native_tests():
    result = []
    for n in [4194303, 63728127, 129999294555010143092735]:
        hs = census.orbit(n, 3, 2000)
        if not hs[-1][1] == 1:
            raise ArithmeticError('hs[-1][1] == 1')
        floor = next((t for t, X, s, C in hs if X < n))
        pd = exact_pd(hs)
        cuts = [
            t
            for t, X, s, C in hs
            if n.bit_length() <= t < floor
            and pd[t]
            and (vp(X + 1, 2) <= 4)
            and (t + 12 < len(hs))
        ]
        records = []
        for t in cuts:
            X = hs[t][1]
            rr = [exact(n, 3, hs[t], r) for r in window_rows(hs, t)]
            rr.sort(key=lambda r: (r['P'] * r['K'], r['row']))
            best_m = rr[:2]
            nn = sorted(rr, key=lambda r: (r['N'], r['row']))[:2]
            cc = census.census(X)
            if not cc:
                raise ArithmeticError('cc')
            mu = cc[0]['m']
            m = best_m[0]['P'] * best_m[0]['K']
            mm = m * best_m[1]['P'] * best_m[1]['K']
            R = nn[0]['N'] * nn[1]['N']
            records.append(
                dict(
                    t=t,
                    X=X,
                    rows=len(rr),
                    best_m=best_m,
                    best_N=nn,
                    m=m,
                    global_mu=mu,
                    M=mm,
                    R=R,
                    sublinear_pair=mm < X,
                    singleton_power_saving=m**4 <= X**3,
                    storage_half=nn[0]['N'] ** 4 <= X,
                    pair_half=R**2 <= X,
                )
            )
        reps = []
        bits = ''.join((str(q[1] % 2) for q in hs))
        for word in ['1', '10', '110', '1110']:
            b = len(word)
            hits = []
            P, H, C = word_map(word)
            row = primitive(H - P, -C)
            for t in range(floor):
                r = 0
                while bits[t + r * b : t + (r + 1) * b] == word:
                    r += 1
                if r < 2:
                    continue
                rs = [
                    exact(n, 3, hs[t + j * b], row)
                    for j in range(r + 1)
                    if row[0] * hs[t + j * b][1] + row[1]
                ]
                if not rs:
                    continue
                if not len({(z['A'], z['B']) for z in rs}) == 1:
                    raise ArithmeticError("len({(z['A'], z['B']) for z in rs}) == 1")
                if not len({z['Q'] for z in rs}) == 1:
                    raise ArithmeticError("len({z['Q'] for z in rs}) == 1")
                if not len({z['K'] for z in rs}) == 1:
                    raise ArithmeticError("len({z['K'] for z in rs}) == 1")
                hits.append(
                    dict(
                        t=t,
                        r=r,
                        ray=(rs[0]['A'], rs[0]['B']),
                        Q=rs[0]['Q'],
                        K=rs[0]['K'],
                        row=row,
                    )
                )
            reps.append(
                dict(
                    word=word,
                    max_repetitions=max((z['r'] for z in hits), default=0),
                    hits=hits,
                )
            )
        result.append(dict(n=n, first_descent=floor, records=records, repetitions=reps))
        print(
            json.dumps(
                dict(
                    n=n,
                    first_descent=floor,
                    cuts=len(records),
                    singleton_3quarter=sum(
                        (z['singleton_power_saving'] for z in records)
                    ),
                    pair_sublinear=sum((z['sublinear_pair'] for z in records)),
                    stored_C1=sum((z['storage_half'] for z in records)),
                    pairs_C1=sum((z['pair_half'] for z in records)),
                    repetition_max=[(z['word'], z['max_repetitions']) for z in reps],
                )
            ),
            flush=True,
        )
    return result


def corrected_census():
    old = json.loads(
        (Path(__file__).resolve().parents[1] / 'assets/census_inputs.json').read_text()
    )
    rng = random.Random(1)
    result = []
    for z in old:
        X = census.orbit(z['n'], 3, z['t'])[z['t']][1]
        controls = [rng.randrange(X // 2, 2 * X) | 1 for _ in range(6)]
        rows = census.census(X)
        if not rows:
            raise ArithmeticError('rows')
        ctls = []
        for Y in controls:
            rs = census.census(Y)
            if not rs:
                raise ArithmeticError('rs')
            ctls.append(
                dict(
                    Y=Y,
                    mu=rs[0]['m'],
                    row=(rs[0]['a'], rs[0]['b']),
                    scaled=rs[0]['m'] * math.log(Y) ** 2 / Y,
                )
            )
        result.append(
            dict(
                n=z['n'],
                t=z['t'],
                X=X,
                mu=rows[0]['m'],
                row=(rows[0]['a'], rows[0]['b']),
                scaled=rows[0]['m'] * math.log(X) ** 2 / X,
                controls=ctls,
            )
        )
    return result
