"""Exact all-length Z1 mixed return and subsequent positive-one shadow.
All ordinary fixtures come from one source cylinder, including the earlier U->Z1 path.
Author checks; no cyclic source or universal closure is asserted.
"""

from __future__ import annotations

from fractions import Fraction as F

from .closed_arithmetic import T_word, rho, v2q
from .extension_support import require

DS = (0, 1, 5)


def row(labels):
    D = 0
    K = A = 0
    for s in labels:
        D = 3 ** (s + 2) * D + DS[s] * 2**A
        K += s + 2
        A += s + 4
    return (K, A, D)


def source_path(labels, w):
    out = [F(w)]
    for s in labels:
        w = (3 ** (s + 2) * w + DS[s]) / 2 ** (s + 4)
        require(w.denominator == 1 and w > 0, 'w.denominator == 1 and w > 0')
        out.append(w)
    return out


def fixture(labels, lift):
    K, A, D = row(labels)
    M = 2**A
    w = F(-D * pow(3**K, -1, M) % M + lift * M)
    require(w > 0, 'w > 0')
    return source_path(labels, w)


def identity(lab, v, p, b, pp, bb):
    K, A, D = row(lab)
    k = len(v)
    a = sum(v)
    require(
        F(3**k * p, 2**a) == F(pp * 3**K, 2**A),
        'F(3 ** k * p, 2 ** a) == F(pp * 3 ** K, 2 ** A)',
    )
    require(
        F(3**k * b + rho(v), 2**a) == F(pp * D, 2**A) + bb,
        'F(3 ** k * b + rho(v), 2 ** a) == F(pp * D, 2 ** A) + bb',
    )


def v3(n):
    require(n, 'n')
    t = 0
    while n % 3 == 0:
        t += 1
        n //= 3
    return t


P0 = [0] + [2] * 3 + [0] * 6 + [2, 0]
V0 = [1, 6, 1, 1, 1] + [1] * 8 + [1] * 4 + [3, 4, 1, 3, 1, 2, 3, 4] + [2, 3, 2, 1, 6]
require(row(P0)[:2] == (32, 56), 'row(P0)[:2] == (32, 56)')
require((len(V0), sum(V0)) == (30, 57), '(len(V0), sum(V0)) == (30, 57)')


def run():
    records = []
    checks = 0
    for d in range(3, 13):
        base = [1, 1] + [0] * d + [2]
        v = [5, 1, 1, 1, 5, 4, 2, 1] + [2] * (2 * d - 6) + [3, 3, 2]
        identity(base, v, F(17, 9), 0, F(17, 3**7), F(1058, 3**7))
        require(
            (len(v), sum(v)) == (2 * d + 5, 4 * d + 16),
            '(len(v), sum(v)) == (2 * d + 5, 4 * d + 16)',
        )
        identity(base, v[:-1] + [3], F(17, 9), 0, F(17, 2 * 3**7), F(529, 3**7))
        for r in range(1, 13):
            vr = [1, 1, 3] + [2] * (3 * r - 3)
            identity(
                [2] * r,
                vr,
                F(17, 3**7),
                F(1058, 3**7),
                F(34, 3 ** (r + 7)),
                1 + F(10, 3 ** (r + 7)),
            )
            require(
                (len(vr), sum(vr)) == (3 * r, 6 * r - 1),
                '(len(vr), sum(vr)) == (3 * r, 6 * r - 1)',
            )
            for exit_label in (0, 1):
                tail = [exit_label] + ([0] * 10 if exit_label == 0 else [1] * 3)
                labs = P0 + base + [2] * r + tail
                for lift in (0, 1, 3):
                    ws = fixture(labs, lift)
                    a = len(P0)
                    b = a + len(base)
                    c = b + r
                    y = 34 * ws[0] + 3
                    y, actual = T_word(y, len(V0))
                    require(
                        actual == V0 and y == 17 * ws[a] / 9,
                        'actual == V0 and y == 17 * ws[a] / 9',
                    )
                    y, actual = T_word(y, len(v))
                    require(
                        actual == v and y == (17 * ws[b] + 1058) / 3**7,
                        'actual == v and y == (17 * ws[b] + 1058) / 3 ** 7',
                    )
                    require(
                        v3(int(17 * ws[b] + 5)) == 4, 'v3(int(17 * ws[b] + 5)) == 4'
                    )
                    y, actual = T_word(y, len(vr))
                    require(actual == vr, 'actual == vr')
                    u = F(17 * ws[c] + 5, 3 ** (r + 7))
                    require(
                        u.denominator == 1 and u > 0 and (y == 1 + 2 * u),
                        'u.denominator == 1 and u > 0 and (y == 1 + 2 * u)',
                    )
                    require(
                        v3(u.numerator) == 3 * r - 3, 'v3(u.numerator) == 3 * r - 3'
                    )
                    require(
                        v2q(17 * ws[c] + 5) == exit_label,
                        'v2q(17 * ws[c] + 5) == exit_label',
                    )
                    if exit_label == 1:
                        yn, es = T_word(y, 1)
                        require(es == [3 + r % 2], 'es == [3 + r % 2]')
                        x = 18 * ws[c] + 1
                        xn, ses = T_word(x, 1)
                        require(ses == [1], 'ses == [1]')
                        iw = (xn - 1) / 18
                        h = 2 - es[0]
                        j = -r - 7
                        bb = yn - 17 * F(2) ** h * F(3) ** j * iw
                        den = bb.denominator
                        for p in (2, 3):
                            while den % p == 0:
                                den //= p
                        require(den == 1, 'den == 1')
                    else:
                        ell = v2q(y + 1)
                        require(ell == 1 + v2q(u + 1), 'ell == 1 + v2q(u + 1)')
                        if r % 2:
                            require(ell == 2, 'ell == 2')
                        elif r % 4 == 2:
                            require(ell == 4, 'ell == 4')
                        else:
                            require(ell >= 5, 'ell >= 5')
                        yn, es = T_word(y, ell)
                        require(
                            es[:-1] == [1] * (ell - 1) and es[-1] >= 2,
                            'es[:-1] == [1] * (ell - 1) and es[-1] >= 2',
                        )
                        require(
                            es[-1] == 1 + v2q(F(3**ell * (y + 1), 2**ell) - 1),
                            'es[-1] == 1 + v2q(F(3 ** ell * (y + 1), 2 ** ell) - 1)',
                        )
                    checks += 1
                    if d == 3 and r <= 4 and (lift == 0):
                        records.append(
                            dict(
                                d=d,
                                r=r,
                                exit=exit_label,
                                source_start=str(ws[0]),
                                Z1_w=str(ws[a]),
                                Q_w=str(ws[b]),
                                exit_w=str(ws[c]),
                                mixed_word=v,
                                shadow_word=vr,
                                next_event=es,
                                target=str(y),
                                unit=str(u),
                                final_h=1,
                                final_j=-r - 7,
                            )
                        )
    for d in range(3, 13):
        base = [1, 1] + [0] * d + [2]
        v = [5, 1, 1, 1, 5, 4, 2, 1] + [2] * (2 * d - 6) + [3, 3, 3]
        ws = fixture(P0 + base + [0, 0, 1], 1)
        z = 17 * ws[len(P0)] / 9
        z, actual = T_word(z, len(v))
        require(
            actual == v and z == (17 * ws[len(P0) + len(base)] + 1058) / (2 * 3**7),
            'actual == v and z == (17 * ws[len(P0) + len(base)] + 1058) / (2 * 3 ** 7)',
        )
        checks += 1
    for s in (1, 2):
        base = [1, 1] + [0] * 3 + [2]
        ws = fixture(P0 + base + [s, 1, 0, 1], 1)
        w = ws[len(P0) + len(base)]
        y = (17 * w + 1058) / 3**7
        ev = [3] if s == 1 else [1, 1, 3]
        yn, actual = T_word(y, len(ev))
        require(actual == ev, 'actual == ev')
        x, sw = T_word(18 * w + 1, len(ev))
        u = (x - 1) / 18
        if s == 1:
            require(
                sw == [1] and yn == F(17, 8748) * u + F(6029, 19683),
                'sw == [1] and yn == F(17, 8748) * u + F(6029, 19683)',
            )
        else:
            require(
                sw == [1, 1, 2] and yn == F(17, 4374) * u + F(6571, 6561),
                'sw == [1, 1, 2] and yn == F(17, 4374) * u + F(6571, 6561)',
            )
        checks += 1
    alpha = [3, 1, 2, 4, 1, 1, 5]
    y, ev = T_word(F(1769, 3645), 7)
    require(ev == alpha and y == F(1, 5), 'ev == alpha and y == F(1, 5)')
    require(T_word(y, 1) == (F(1, 5), [3]), 'T_word(y, 1) == (F(1, 5), [3])')
    one_records = []
    for r in range(4, 19):
        for s, t in ((0, 0), (2, 1)):
            H = 5 * r - 17 + t
            m = (H - 1) // 3
            h = 5 * r - 17 - 3 * m
            j = m - 3 * r
            p = 17 * F(2) ** h * F(3) ** j
            b = (1 - p) / 5
            word = alpha + [3] * m
            identity([1] * r, word, F(17, 2187), F(1058, 2187), p, b)
            require(
                1 <= h + t <= 3 and h >= 0 and (j < 0) and (p < F(17, 2187)),
                '1 <= h + t <= 3 and h >= 0 and (j < 0) and (p < F(17, 2187))',
            )
            for lift in (0, 1, 3):
                base = [1, 1] + [0] * 3 + [2]
                labs = P0 + base + [1] * r + [s, 1, 0, 1]
                ws = fixture(labs, lift)
                a = len(P0) + len(base)
                w = ws[a]
                wr = ws[a + r]
                y = (17 * w + 1058) / 2187
                yn, ev = T_word(y, len(word))
                require(
                    ev == word and yn == F(1, 5) + p * (wr - F(1, 5)),
                    'ev == word and yn == F(1, 5) + p * (wr - F(1, 5))',
                )
                require(
                    yn.denominator == 1 and yn >= 3 and yn.numerator % 2,
                    'yn.denominator == 1 and yn >= 3 and yn.numerator % 2',
                )
                require(
                    v3(int(5 * wr - 1)) == 3 * r + 1, 'v3(int(5 * wr - 1)) == 3 * r + 1'
                )
                _, ee = T_word(yn, 1)
                if h + t < 3:
                    require(ee == [h + t], 'ee == [h + t]')
                else:
                    require(ee[0] >= 4, 'ee[0] >= 4')
                checks += 1
            one_records.append(
                dict(r=r, exit=s, m=m, h=h, j=j, slope=str(p), intercept=str(b))
            )
    identity(
        [2, 0], [1, 1, 3, 1, 2], F(17, 2187), F(1058, 2187), F(68, 6561), F(1277, 729)
    )
    require(
        F(68, 6561) / F(17, 2187) == F(4, 3), 'F(68, 6561) / F(17, 2187) == F(4, 3)'
    )
    entry = [1, 1, 3, 1, 2, 2, 4, 1, 1, 1, 2, 1]
    period = [1, 3, 1, 1, 1, 3]
    p = F(17, 2187)
    bB = F(1190, 243)
    identity([2, 0] * 2, entry, p, F(1058, 2187), p, bB)
    identity([2, 0], period, p, bB, p, bB)
    for m in range(2, 13):
        for s in (1, 2):
            base = [1, 1] + [0] * 3 + [2]
            ws = fixture(P0 + base + [2, 0] * m + [s, 1, 0, 1], 1)
            a = len(P0) + len(base)
            y = (17 * ws[a] + 1058) / 2187
            v = entry + period * (m - 2)
            yn, ev = T_word(y, len(v))
            require(
                ev == v and yn == p * ws[a + 2 * m] + bB,
                'ev == v and yn == p * ws[a + 2 * m] + bB',
            )
            require(
                (len(v), sum(v)) == (6 * m, 10 * m),
                '(len(v), sum(v)) == (6 * m, 10 * m)',
            )
            checks += 1
    y = F(53567, 10935)
    beta = [2, 1, 2, 7, 1, 1, 2, 1, 2, 1]
    yn, ev = T_word(y, 10)
    require(ev == beta and yn == F(19, 5), 'ev == beta and yn == F(19, 5)')
    yn, ev = T_word(yn, 2)
    require(ev == [1, 1] and yn == F(49, 5), 'ev == [1, 1] and yn == F(49, 5)')
    require(12 % 3 != 7 % 3, '12 % 3 != 7 % 3')
    require(T_word(yn, 3) == (yn, [3, 1, 1]), 'T_word(yn, 3) == (yn, [3, 1, 1])')
    checks += 1
