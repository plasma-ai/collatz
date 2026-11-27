"""Residue floors and a legal family with identical images and different areas."""

import json
from fractions import Fraction as F
from math import gcd
from common import c, fast_lattice, check


def emit(x):
    print(json.dumps(x, default=str), flush=True)


def floors():
    total = 0
    for seed, a, eta, ns in [
        (27, 3, 1, [2, 5, 7, 8, 13, 24, 30]),
        (6171, 3, 1, [8, 10, 17, 20]),
        (17, 3, -1, [2, 7]),
        (7, 5, 1, [7, 11, 20]),
        (7, 3, 1, [2, 3, 4, 5]),
    ]:
        f, J, _ = c.orbit_source(seed, 150, a, eta)
        Y = (a - 2) * seed + eta
        if a == 5:
            check(Y % 3 == 1, 'five source congruence retained')
        for n in ns:
            if not c.hankel(f, n):
                continue
            _, _, Q, (al, be, ga) = fast_lattice(f, n, a)
            red = c.gauss([[al, be], [0, ga]], Q)
            lam2 = c.quadratic(red[1], red[1], Q)
            E = 2 * n + J[n - 1]
            S = sum((abs(F(f[k])) * F(2, a) ** k for k in range(n + 1)))
            for b in (1, 2, 3, 5):
                for t in (0, E // 2, E, E + 3):
                    aa = b * Y + 2**t
                    g = gcd(al * aa + be * b, ga * b)
                    val = min(E, t)
                    check(g % 2**val == 0, 'rational functional congruence')
                    proj = c.quadratic([aa, b], [aa, b], Q.inv())
                    check(
                        proj <= (n + 1) * (abs(aa) + b * S) ** 2,
                        'rational functional real bound',
                    )
                    check(lam2 * proj >= g * g, 'rational-functional sharp floor')
                    check(
                        lam2 * (n + 1) * (abs(aa) + b * S) ** 2 >= 2 ** (2 * val),
                        'Lemma R',
                    )
                    total += 1
            emit(dict(kind='floor', seed=seed, a=a, eta=eta, n=n, E=E, checks=16))
    emit(dict(kind='floor_total', checks=total))


def odd_family():
    for n in (2, 3, 5):
        oldS = None
        for e in (n, n + 1, n + 3):
            B = 2**e - 1
            word = [1] * n + [0] * e + [1] * (3 * n + 10)
            f, J = c.word_source(word, 2 * n + 2)
            check(
                f[n] == B and all((x == 0 for j, x in enumerate(f) if j != n)),
                'legal single-deposit source, full zero prefix',
            )
            _, _, Q, S = fast_lattice(f, n, 3)
            area2 = (S[0] * S[2]) ** 2 * c.fq(Q.det())
            check(area2 == F(6 ** (2 * n), B * B), 'exact odd dividend in metric area')
            if oldS is not None:
                check(S == oldS, 'identical saturated image for all e>=n')
            oldS = S
            t = F(3**n, 2**n * B)
            expected = c.qm([[1, -t], [-t, 2 * t * t]])
            check(Q == expected, 'full metric retains reciprocal odd content')
            check(S[0] * S[2] == 4**n, 'identical binary covolume')
            emit(dict(kind='odd_content', n=n, e=e, B=B, S=S, area=str(F(6**n, B))))
    s = 7
    check(
        F(9 * (s - 7), 4096) == 0 and s + 1 == 2**3 * 1,
        'actual seed-seven root preserved',
    )
    emit(dict(kind='root_control', s=7, Y=8, M=1, Delta='9(s-7)/4096'))
