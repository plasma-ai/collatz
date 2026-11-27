"""Whole inverse-component controls and finite-horizon mask diagnostics."""

from __future__ import annotations

from collections import Counter
from fractions import Fraction

from util.graph import boundary_graph, step
from util.narrow_spines import make_word
from util.pairs import odd_path


def control_spine(q, c, turns):
    if q == 3:
        word, xs = make_word(turns)
    else:
        x = Fraction(9, 20)
        word = []
        for _ in range(5 * turns):
            e = 2 if x >= Fraction(1, 4) else 3
            x *= Fraction(1 << e, 5)
            word.append(e)
    b = S = 0
    for i, e in enumerate(word):
        S += e
        b = (1 << e) * b + c * q**i
    mod = q ** (len(word) + 1)
    residue = b * pow(1 << S, -1, mod) % mod
    if residue % 2 == 0:
        residue += mod
    modulus = 2 * mod
    H = 1 << mod.bit_length() + 20
    f = Fraction(4, 5) if q == 3 else Fraction(9, 20)
    root = residue + (int(f * H) - residue) // modulus * modulus
    a = step(root, q, c)
    if not a >= H:
        raise ValueError('a >= H')
    vertices = set()
    stack = [root]
    while stack:
        v = stack.pop()
        if not v not in vertices:
            raise ValueError('v not in vertices')
        vertices.add(v)
        e = 1
        while (1 << e - 1) * v < H:
            num = (1 << e) * v - c
            if num % q == 0:
                u = num // q
                if not (u > 0 and u % 2 and (u < H)):
                    raise ValueError('u > 0 and u % 2 and (u < H)')
                stack.append(u)
            e += 1
    rows = []
    for selected in (True, False):
        sources = [
            n
            for n in vertices
            if (H // 2 if selected else H // 4) <= n < H
            and (not selected or ((q * n + c) % 4 == 0 and q * n + c < 2 * H))
        ]
        support = set()
        for n in sources:
            v = n
            while H // 4 <= v < H:
                v = step(v, q, c)
            if 0 < v < H // 4:
                support.add(v)
        paths = {}
        for v in support:
            p, _, a1 = odd_path(v, H, q, c)
            if not a1 == a:
                raise ValueError('a1 == a')
            paths[v] = p
        visit = Counter(v for p in paths.values() for v in p)
        g = len(paths)
        Z = sum(
            (
                Fraction(2 * h * (g - h), 1 << v.bit_length() - 1)
                for v, h in visit.items()
            ),
            Fraction(),
        )
        mu = min(visit, default=0)
        if not H.bit_length() * g * g >= 4 * Z:
            raise ValueError('4 * Z <= H.bit_length() * g * g')
        rows.append(
            dict(
                map=[q, c],
                turns=turns,
                H_bits=H.bit_length() - 1,
                selected=selected,
                vertices=len(vertices),
                G=g,
                mu_over_A=str(Fraction(2 * mu, H)),
                TU=str(Fraction(2 * mu * g, H)),
                Z=str(Z),
            )
        )
    return rows


def graphs(q, c, k):
    A = 1 << k
    H = 2 * A
    ann, _ = boundary_graph(A // 2, H, q, c)
    full, _ = boundary_graph(1, H, q, c)
    sources = (
        [n for n in range(A // 2 + 1, H, 2)]
        if q == 5
        else [
            n for n in range(A + 1, H, 2) if (q * n + c) % 4 == 0 and q * n + c < 4 * A
        ]
    )
    support = {ann[n] for n in sources if 0 < ann[n] < A // 2}
    groups = Counter(full[b] for b in support if full[b] >= H)
    status = Counter()
    max_time = -1
    top_time = None
    time_hist = Counter()
    for a, g in groups.items():
        v = a
        seen = set()
        t = 0
        peak = v
        while v >= 5 and v not in seen and (v.bit_length() <= 256) and (t <= 200000):
            seen.add(v)
            v = step(v, q, c)
            t += 1
            peak = max(peak, v)
        st = 'returns' if v < 5 else 'cycle' if v in seen else 'unresolved'
        status[st] += 1
        if st == 'returns':
            max_time = max(max_time, t)
            time_hist[t] += g
            if g == max(groups.values()):
                top_time = max(top_time or 0, t)
    B = A * A
    high, _ = boundary_graph(1, 2 * B, q, c)
    survive = sum((g for a, g in groups.items() if high[a] >= 2 * B))
    r = dict(
        map=[q, c],
        A=A,
        labels=len(groups),
        G=max(groups.values(), default=0),
        future_status=dict(status),
        max_return_steps=max_time,
        top_group_return_steps=top_time,
        old_source_survivors_at_A_squared=survive,
        old_label_survivors_at_A_squared=sum(high[a] >= 2 * B for a in groups),
    )
    return r
