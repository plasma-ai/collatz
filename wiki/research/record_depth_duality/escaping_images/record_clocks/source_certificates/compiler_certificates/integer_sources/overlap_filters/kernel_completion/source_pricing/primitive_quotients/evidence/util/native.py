"""Exact native source, mismatch transport, and finite negative-source checks."""

from __future__ import annotations

from fractions import Fraction
from itertools import product
from math import comb


def need(c, why):
    if not c:
        raise AssertionError(why)


def native(g, cap=200, K=1):
    e, states = [], [g]
    for _ in range(cap):
        d = -g % 8
        if d > K:
            break
        e.append(d)
        g = (9 * g + d) // 8
        states.append(g)
    return e, states


def source(e):
    dep = 0
    for j, d in enumerate(e):
        dep = 9 * dep + 8**j * d
    M = 8 ** len(e)
    return (-dep * pow(9, -len(e), M)) % M or M


def table(vals):
    out = [list(vals)]
    while len(out[-1]) > 1:
        out.append([b - a for a, b in zip(out[-1], out[-1][1:])])
    return out


def weights(k):
    w = [1]
    for _ in range(k):
        v = [0] * (len(w) + 1)
        for i, c in enumerate(w):
            v[i] -= 8 * c
            v[i + 1] += 8 * c
        v[0] += 1
        w = v
    return w


def mismatch(e, w):
    return sum(abs(c) for d, c in zip(e, w) if d != int(c < 0))


def cone_tests():
    checks = 0
    witnesses = {}
    stats = []
    origin_witnesses = []
    for k in range(5, 11):
        w = weights(k)
        L = (16 ** (k + 1) + (-1) ** k - 17) // 34
        M = 8 ** (k + 1)
        wk1 = weights(k + 1)
        L1 = (16 ** (k + 2) + (-1) ** (k + 1) - 17) // 34
        count = 0
        extended = 0
        escapes = 0
        guard_hist = [0] * 8
        for prefix in product((0, 1), repeat=k + 1):
            g = source(prefix)
            a = (g + sum(c * d for c, d in zip(w, prefix))) // M
            for t in range(max(0, -a)):
                root = g + t * M
                e, gs = native(root)
                need(len(e) < 200, 'unfinished continuation')
                ds = table([b - a for a, b in zip(gs, gs[1:])])
                a0 = ds[k][0]
                D = mismatch(e, w)
                need(root + D - L == M * a0 and a0 < 0, 'negative source budget')
                count += 1
                p = sum(
                    (-1) ** (k + 1 - j) * comb(k + 1, j) * e[j] for j in range(k + 1)
                )
                next_digit = (-a0 - p) % 8
                guard_hist[next_digit] += 1
                need((next_digit <= 1) == (len(e) >= k + 2), 'order extension guard')
                if len(e) >= k + 2:
                    extended += 1
                    Dshift = mismatch(e[1:], w)
                    D1 = mismatch(e, wk1)
                    need(L1 + e[0] + 8 * (Dshift - D) == D1, 'exact mismatch transport')
                    need(
                        ds[k + 1][0] == (a0 + p + e[k + 1]) // 8,
                        'Newton order recurrence',
                    )
                    need(next_digit == e[k + 1], 'guard chosen digit')
                    if ds[k + 1][0] >= 0:
                        escapes += 1
                        rec = dict(
                            k=k,
                            g=root,
                            word=''.join(map(str, e)),
                            a=a0,
                            next_order=ds[k + 1][0],
                            D=D,
                            Dshift=Dshift,
                            Dnext=D1,
                            L=L,
                            Lnext=L1,
                        )
                        witnesses.setdefault('negative_order_discharge', rec)
                    if Dshift > D:
                        witnesses.setdefault(
                            'shift_cost_increases',
                            dict(
                                k=k,
                                g=root,
                                D=D,
                                Dshift=Dshift,
                                word=''.join(map(str, e)),
                            ),
                        )
                    if Dshift < D:
                        witnesses.setdefault(
                            'shift_cost_decreases',
                            dict(
                                k=k,
                                g=root,
                                D=D,
                                Dshift=Dshift,
                                word=''.join(map(str, e)),
                            ),
                        )
                    # normalized joint source-cost need not be monotone in order
                    q0 = Fraction(root + D, L)
                    q1 = Fraction(root + D1, L1)
                    key = (
                        'normalized_order_increases'
                        if q1 > q0
                        else 'normalized_order_decreases'
                        if q1 < q0
                        else None
                    )
                    if key:
                        witnesses.setdefault(
                            key,
                            dict(
                                k=k,
                                g=root,
                                budget0=str(q0),
                                budget1=str(q1),
                                word=''.join(map(str, e)),
                            ),
                        )
                if len(e) >= 2 * k - 1:
                    origin_witnesses.append(
                        dict(
                            k=k,
                            g=root,
                            lifetime=len(e),
                            word=''.join(map(str, e)),
                            initial=a0,
                            orders=[v[0] for v in ds],
                        )
                    )
                checks += 1
        stats.append(
            dict(
                k=k,
                count=count,
                extended=extended,
                order_discharged=escapes,
                next_guard_hist=guard_hist,
            )
        )
    return dict(
        checks=checks, stats=stats, witnesses=witnesses, long_sources=origin_witnesses
    )


def dyadic_tests():
    rows = []
    for s in range(3, 12):
        L = 2**s
        actual = {
            i: ((-1) ** (L - i) * comb(L, i)) % 8
            for i in range(L + 1)
            if comb(L, i) % 8
        }
        expected = {0: 1, L // 4: 4, L // 2: 6, 3 * L // 4: 4, L: 1}
        need(actual == expected, 'five-tap dyadic guard')
        rows.append(dict(order=L, nonzero=actual))
    # The one-digit order update is checked against entire fixed native paths,
    # including least lifts, positive nonleast lifts, and full digit controls.
    originals = [9664, 42432, 4374016, 6481985825410616, 984228754703373248]
    cases = []
    for N in (9, 17, 33, 65):
        for p in ('001', '01101', '101001'):
            e = [int(p[i % len(p)]) for i in range(N)]
            originals.append(source(e))
    for g in originals:
        e, gs = native(g)
        ds = table([b - a for a, b in zip(gs, gs[1:])])
        for s in range(3, 8):
            L = 2**s
            if len(e) < L:
                continue
            past = e[0] + 4 * e[L // 4] + 6 * e[L // 2] + 4 * e[3 * L // 4]
            digit = (-ds[L - 1][0] - past) % 8
            need(
                (digit <= 1) == (len(e) > L), 'sparse guard accepts exactly next digit'
            )
            if len(e) > L:
                need(digit == e[L], 'sparse guard digit equality')
            cases.append(
                dict(
                    g=g,
                    order=L,
                    prior_difference=ds[L - 1][0],
                    five_tap_past=past,
                    next_digit=digit,
                    continued=len(e) > L,
                )
            )
    return dict(polynomials=rows, actual_sources=cases)
