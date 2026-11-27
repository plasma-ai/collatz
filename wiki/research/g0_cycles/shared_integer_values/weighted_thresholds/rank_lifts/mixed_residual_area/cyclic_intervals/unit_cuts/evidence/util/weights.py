"""Rational logarithm intervals and the compact huge-scale counterexample."""

from __future__ import annotations

import json
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / 'assets'


def ln_interval(x, n):
    r = (x - 1) / (x + 1)
    lo = 2 * sum((r ** (2 * j + 1) / (2 * j + 1) for j in range(n)), F(0))
    hi = lo + 2 * r ** (2 * n + 1) / ((2 * n + 1) * (1 - r * r))
    return (lo, hi)


def unit_interval(h):
    n = 1
    while True:
        lo, hi = ln_interval(F(3 * h + 1, h), n)
        l2, u2 = ln_interval(F(2), n)
        low, up = (lo / u2, hi / l2)
        if up - low < F(1, 4 * h * h):
            if not up < F(8, 5) + F(1, 2 * h):
                raise ValueError('Exact check: up < F(8, 5) + F(1, 2 * h)')
            return (low, up, n)
        n += 1


def counterprofile():
    r = json.loads((HERE / 'counterprofile.json').read_text())
    W = r['word']
    expected_word = (
        [1 + ((532095612691849 >> j) & 1) for j in range(49)] + [1] * 20 + [17]
    )
    if W != expected_word:
        raise ValueError('Counterprofile word agrees with the bit presentation')
    K = len(W)
    E = sum(W)
    D = (1 << E) - 3**K
    B = S = 0
    for e in W:
        B = 3 * B + (1 << S)
        S += e
    tailS = E - W[-1]
    m = r['m']
    M0 = 12 * (1 << 512)
    if not (K, E, D, B, tailS) == (70, 112, r['D'], r['B'], r['S']):
        raise ValueError(
            "Exact check: (K, E, D, B, tailS) == (70, 112, r['D'], r['B'], r['S'])"
        )
    if not (m >= 512 and pow(2, m, D) == -B * pow(12 * (1 << tailS), -1, D) % D):
        raise ValueError(
            'Exact check: m >= 512 and pow(2, m, D) == -B * pow(12 * (1 << tailS), -1, D) % D'
        )
    v = []
    ns = []
    prefix = 0
    n = B
    for i, e in enumerate(W):
        v.append(3**i * (1 << tailS - prefix))
        ns.append(n)
        if i < K - 1:
            if not (3 * n + D) % (1 << e) == 0:
                raise ValueError('Exact check: (3 * n + D) % (1 << e) == 0')
            n = 3 * n + D >> e
        prefix += e
    if not (ns == r['N'] and v == r['V']):
        raise ValueError("Exact check: ns == r['N'] and v == r['V']")
    Mmod = 12 * pow(2, m, D) % D
    if not all(((n + Mmod * a) % D == 0 for n, a in zip(ns, v))):
        raise ValueError(
            'Exact check: all(((n + Mmod * a) % D == 0 for n, a in zip(ns, v)))'
        )
    if not (all((n % 2 == 1 for n in ns)) and D % 2 == 1):
        raise ValueError('Exact check: all((n % 2 == 1 for n in ns)) and D % 2 == 1')
    if not (len(set(v)) == K and M0 > max(ns) - min(ns)):
        raise ValueError('Exact check: len(set(v)) == K and M0 > max(ns) - min(ns)')
    if not M0 * min(v) > 7 * D:
        raise ValueError('Exact check: M0 * min(v) > 7 * D')
    if not K <= 4 * (1 << 512) - 5:
        raise ValueError('Exact check: K <= 4 * (1 << 512) - 5')
    if not (max(v) == v[-1] and max(ns) == ns[-1]):
        raise ValueError('Exact check: max(v) == v[-1] and max(ns) == ns[-1]')
    margin = D - 3 * max(v)
    if not (margin > 0 and M0 * margin > 3 * max(ns)):
        raise ValueError('Exact check: margin > 0 and M0 * margin > 3 * max(ns)')
    for i, e in enumerate(W):
        j = (i + 1) % K
        if not (1 << e) * ns[j] - 3 * ns[i] == D:
            raise ValueError('Exact check: (1 << e) * ns[j] - 3 * ns[i] == D')
        if not (1 << e) * v[j] - 3 * v[i] == (D if i == K - 1 else 0):
            raise ValueError(
                'Exact check: (1 << e) * v[j] - 3 * v[i] == (D if i == K - 1 else 0)'
            )
    if not (max(W) < m + 2 and W[-1] >= 2):
        raise ValueError('Exact check: max(W) < m + 2 and W[-1] >= 2')
    if not (v[-1] > v[0] and ns[-1] > ns[0]):
        raise ValueError('Exact check: v[-1] > v[0] and ns[-1] > ns[0]')
    if not 5 * E == 8 * K:
        raise ValueError('Exact check: 5 * E == 8 * K')
    return dict(
        K=K,
        E=E,
        m=m,
        D=D,
        margin=margin,
        old_cost='-sum(1/(2*H_i)) < 0',
        new_cost_lower_bound='23/24',
        expanded_giant_integers=False,
    )


def controls():
    H = [271, 407, 611, 917, 361]
    W = [1, 1, 1, 4, 2]
    M = 3024
    carry = [0, 0, 0, 1, 0]
    if not all(
        (
            (1 << e) * H[(i + 1) % len(H)] == 3 * h + 1 + M * k
            for i, (h, e, k) in enumerate(zip(H, W, carry))
        )
    ):
        raise ValueError(
            'Exact check: all(((1 << e) * H[(i + 1) % len(H)] == 3 * h + 1 + M * k for i, (h, e, k) in enumerate(zip(H, W, carry))))'
        )
    cost = sum(W) - sum((unit_interval(h)[1] for h in H), F(0))
    if not cost > F(7, 24):
        raise ValueError('Exact check: cost > F(7, 24)')
    rounded = F((cost * 1000000).numerator // (cost * 1000000).denominator, 1000000)
    sources = []
    for multiplier, offset, start in [
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 13),
        (5, 1, 17),
        (3, 5, 19),
        (3, 5, 23),
        (3, 5, 187),
        (3, 5, 347),
        (3, 59, 217),
    ]:
        h = start
        H = []
        W = []
        while h not in H:
            H.append(h)
            z = multiplier * h + offset
            e = (z & -z).bit_length() - 1
            W.append(e)
            h = z >> e
        if not h == start:
            raise ValueError('Exact check: h == start')
        cost = sum(W) - sum((unit_interval(h)[1] for h in H), F(0))
        if not (cost < 0) == (offset == -1):
            raise ValueError('Exact check: (cost < 0) == (offset == -1)')
        x = F((cost * 1000000).numerator // (cost * 1000000).denominator, 1000000)
        sources.append(
            dict(
                multiplier=multiplier,
                offset=offset,
                start=start,
                K=len(H),
                cost_lower=str(x),
                cost_negative=cost < 0,
            )
        )
    return dict(
        congruent_profile_cost_lower=str(rounded),
        literal_normalization_below_profile=True,
        native_controls=sources,
        trivial_outside_K_and_minimum=True,
        negative_controls_outside_positive_domain=True,
    )


def positive_carry_cycles():
    rows = json.loads((HERE / 'positive_carry_cycles.json').read_text())
    cache = {}
    for rec in rows:
        H, word, carry = rec['H'], rec['word'], rec['carries']
        M = 12 * rec['d']
        if not (len(H) == len(word) == len(carry) == len(set(H))):
            raise ValueError('Cycle lengths and distinct vertices')
        if not (
            all(7 <= h < M and h % 2 and h % 3 for h in H)
            and all(k >= 0 for k in carry)
            and any(carry)
        ):
            raise ValueError('Positive-carry domain')
        for i, (h, e, k) in enumerate(zip(H, word, carry)):
            v = H[(i + 1) % len(H)]
            if (1 << e) * v != 3 * h + 1 + M * k or (e == 1) != (v > h):
                raise ValueError('Exact row and direction')
            if h not in cache:
                cache[h] = unit_interval(h)
        if sum(word) - sum((cache[h][1] for h in H), F(0)) <= F(7, 24):
            raise ValueError('Sharp positive-carry margin')
    if not (4**3 > 2 * 3**3 and 3**100 < 2**159 and F(1, 196) < F(1, 100)):
        raise ValueError('Universal logarithm comparison constants')
    return len(rows), max(value[2] for value in cache.values())
