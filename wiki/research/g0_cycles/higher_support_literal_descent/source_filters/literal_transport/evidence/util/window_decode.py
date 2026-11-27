"""Source-first positive filters; targets are decoded only after smooth windows."""

from __future__ import annotations

import itertools
import json
from collections import Counter
from fractions import Fraction as Q
from math import gcd
from time import monotonic

from .lap_algebra import literal, need, period, prefixes

WEIGHTS = (1, 2, 3, 4, 8, 16)


def split_smooth(n, m):
    h = (n & -n).bit_length() - 1
    z = n >> h
    c = 0
    while z % m == 0:
        z //= m
        c += 1
    return z, h, c


def decode(w, m, b, atoms, X, stats, rows):
    K, A = len(w), sum(w)
    mass = [0] * K
    hs = [0] * K
    cs = [0] * K
    core = None
    for j in rows:
        z = sum(bt * cols[t][j] for t, bt in atoms)
        g, h, c = split_smooth(z, m)
        if core is None:
            core = g
        elif core != g:
            stats['unequal_cores'] += 1
            return None
        mass[j] = z
        hs[j] = h - A
        cs[j] = c
    stats['smooth_windows'] += 1
    labels = [(j - c) % K for j, c in enumerate(cs)]
    if len(set(labels)) != K:
        stats['label_collision'] += 1
        return None
    H = [None] * K
    for j, c in enumerate(cs):
        n = j - c
        r = n % K
        lap = n // K
        H[r] = hs[j] - A * lap
    v = tuple(H[(j + 1) % K] - H[j] + (A if j == K - 1 else 0) for j in range(K))
    if min(v) < 1:
        stats['nonpositive_edge'] += 1
        return None
    stats['literal_returns'] += 1
    Y = literal(v, m, b)
    down = (period(v), max(abs(y) for y in Y)) < (period(w), max(abs(x) for x in X))
    D = 2**A - m**K
    q = X[0].denominator
    compatible = q % Y[0].denominator == 0
    local = gcd(core, abs(D)) == 1
    if local:
        need(compatible, 'R_D coefficients preserve the actual conductor')
    stats['coefficient_local'] += local
    stats['rank_down'] += down
    stats['accepted'] += down and compatible
    rec = dict(
        source=list(w),
        m=m,
        b=b,
        atoms=[list(a) for a in atoms],
        normalization_odd=core,
        normalization_two_exponent=H[0],
        target=list(v),
        carries=cs,
        target_period=period(v),
        source_q=q,
        target_q=Y[0].denominator,
        source_max=str(max(abs(x) for x in X)),
        target_max=str(max(abs(y) for y in Y)),
        coefficient_local=local,
        conductor_compatible=compatible,
        rank_down=down,
        accepted=down and compatible,
    )
    if down or stats['literal_returns'] == 1:
        # Recheck every row in actual unscaled rational units and the assigned prefixes.
        S, T = prefixes(w), prefixes(v)
        B = {t: Q(bt, core) * Q(2) ** (-H[0]) for t, bt in atoms}
        for j, c in enumerate(cs):
            need(
                sum(bt * Q(2) ** S(j - t) for t, bt in B.items())
                == Q(m) ** c * Q(2) ** T(j - c),
                'all decoded windows',
            )
        return rec
    return None


def run(name, w, m, b, maxsupport=4, factor=False):
    global cols
    t0 = monotonic()
    K, A = len(w), sum(w)
    S = prefixes(w)
    X = literal(w, m, b)
    cols = [[2 ** (S(j - t) + A) for j in range(K)] for t in range(K)]
    order = list(dict.fromkeys([0, K - 1, K // 2] + list(range(K))))
    stats = Counter()
    examples = {}
    decoded = {}

    def submit(atoms):
        stats['tested'] += 1
        rec = decode(w, m, b, atoms, X, stats, order)
        if rec:
            key = tuple(rec['target'])
            decoded.setdefault(key, rec)
            if rec['rank_down']:
                kind = 'accepted' if rec['accepted'] else 'conductor_failure'
                examples.setdefault(kind, rec)

    if factor:
        need(K == 15 and A == 24, 'declared cyclotomic first test')
        for weights in itertools.product((0,) + WEIGHTS, repeat=5):
            if not any(weights) or gcd(*weights) != 1:
                continue
            atoms = [
                (r + 5 * lap, z * 2 ** (r * 8 // 5 + 8 * lap))
                for lap in range(3)
                for r, z in enumerate(weights)
                if z
            ]
            submit(atoms)
    else:
        for k in range(1, min(maxsupport, K) + 1):
            before = stats['tested']
            for support in itertools.combinations(range(K), k):
                for ws in itertools.product(WEIGHTS, repeat=k):
                    if gcd(*ws) != 1:
                        continue
                    atoms = [(t, z * 2 ** (t * A // K)) for t, z in zip(support, ws)]
                    submit(atoms)
            print(
                name,
                'support',
                k,
                'new',
                stats['tested'] - before,
                'returns',
                stats['literal_returns'],
                'accepted',
                stats['accepted'],
                flush=True,
            )
    ans = dict(
        name=name,
        source=list(w),
        m=m,
        b=b,
        family='cyclotomic product' if factor else 'support <= ' + str(maxsupport),
        weights=WEIGHTS,
        statistics=dict(stats),
        distinct_recorded_targets=len(decoded),
        examples=examples,
        successful_words=[r for r in decoded.values() if r['accepted']],
        elapsed_seconds=monotonic() - t0,
    )
    print(
        json.dumps(
            {k: v for k, v in ans.items() if k not in ('successful_words', 'examples')}
        ),
        flush=True,
    )
    return ans
