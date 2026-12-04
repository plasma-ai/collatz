"""Exact author checks of scalar and context smoothing and their boundaries.

Run from the repository root with uv run --no-sync python <this path>.
Domains and counts are explicit. Arithmetic is integer/Fraction; no ordinary
cycle is inferred from a rational calibration. The proof supplies recovery.
"""

from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import gcd
from random import Random

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)


def require(name, condition):
    if not CHECK.check(name, bool(condition)):
        raise ValueError(name)


def cycle(a, p=3, sigma=1):
    c, two = 0, 1
    for i, ai in enumerate(a):
        c += p ** (len(a) - 1 - i) * two * sigma
        two *= 2**ai
    D = two - p ** len(a)
    x = F(c, D)
    out = []
    for ai in a:
        out.append(x)
        x = (p * x + sigma) / 2**ai
    require('fixed cycle closes', x == out[0])
    return out, D


def validate(a, K, rho, d):
    x, D = cycle(a)
    b = [ai - d[i] + d[(i + 1) % len(a)] for i, ai in enumerate(a)]
    y = [(K * xi + ri) / 2**di for xi, ri, di in zip(x, rho, d)]
    require('counts and positive exponents', min(b) >= 1 and sum(b) == sum(a))
    require(
        'offset recurrence',
        all(
            K + 2**ai * rho[(i + 1) % len(a)] - 3 * rho[i] == 2 ** d[i]
            for i, ai in enumerate(a)
        ),
    )
    require(
        'target recurrence',
        all(2**bi * y[(i + 1) % len(a)] == 3 * y[i] + 1 for i, bi in enumerate(b)),
    )
    if D > 0:
        require('target positivity', min(y) > 0)
        if min(x) >= 1:
            require(
                'every target production decreases',
                max(3 * t + 1 for t in y) < max(3 * t + 1 for t in x),
            )
    return x, y, D


def scalar():
    rng = Random(1903)
    profiles = transfers = resonant = nonresonant = 0
    for m in range(2, 11):
        for n in range(3, 51):
            for high in range(1, n):
                E = n + m * high
                if not 3**n < 2**E < 4**n:
                    continue
                a = [1] * (n - high) + [m + 1] * high
                rng.shuffle(a)
                profiles += 1
                for k in range(1, m):
                    rho = F(2**k - 1, 2 * (2**m - 1))
                    J = (2**m - 1) // (2 ** gcd(m, k) - 1)
                    require('reduced guard denominator', rho.denominator == 2 * J)
                    d = [0 if ai == 1 else k for ai in a]
                    x, y, D = validate(a, 1 + rho, [rho] * n, d)
                    require(
                        'mixed rational height theorem',
                        min(x) > F(1, 2 ** (m + 1) - 3) and max(y) < max(x),
                    )
                    require('resonance criterion', gcd(D, J) == gcd(2**n - 3**n, J))
                    coprime = gcd(J, 2**n - 3**n) == 1
                    nonresonant += coprime
                    resonant += not coprime
                    if (m, k) in ((2, 1), (6, 3)):
                        require('unconditional guards', coprime)
                    transfers += 1
    require(
        'scalar domain',
        (profiles, transfers, nonresonant, resonant) == (973, 3565, 3005, 560),
    )
    count = 0
    for m in range(2, 81):
        ps = [
            p for p in range(2, m + 1) if m % p == 0 and all(p % q for q in range(2, p))
        ]
        guards = [(2**m - 1) // (2 ** (m // p) - 1) for p in ps]
        full = [(2**m - 1) // (2 ** gcd(m, k) - 1) for k in range(1, m)]
        require('prime selector realized', set(guards) <= set(full))
        for J in full:
            require('prime selector dominates', any(J % q == 0 for q in guards))
            count += 1
    require('selector domain', count == 3160)
    print('scalar profiles', profiles, 'transfers', transfers, 'selector checks', count)


def contexts():
    isolated = 0
    for n in range(3, 15):
        for h in range(1, (n - 1) // 4 + 1):
            for positions in combinations(range(n), h):
                if any((i + 1) % n in positions for i in positions):
                    continue
                a = [5 if i in positions else 1 for i in range(n)]
                if 2 ** sum(a) <= 3**n:
                    continue
                d = [
                    2 if ai == 5 or a[(i + 1) % n] == 5 else 0 for i, ai in enumerate(a)
                ]
                rho = [F(7 if ai == 5 else 1, 4) for ai in a]
                validate(a, F(5, 4), rho, d)
                isolated += 1
    require('isolated-five domain', isolated == 602)
    cores = {
        1: ([1, 1, 1, 2, 3], [71, 119, 191, 299, 557]),
        2: ([1, 1, 1, 5, 7, 3], [71, 119, 191, 299, 1901, 557]),
    }
    profiles = positive = 0
    for number in (1, 2, 3):
        for gaps in product((4, 5, 7, 10), repeat=number):
            for sizes in product((1, 2), repeat=number):
                a = []
                d = []
                rho = []
                for gap, r in zip(gaps, sizes):
                    dd, rr = cores[r]
                    a += [1] * gap + [5] * r
                    d += [0] * (gap - 4) + dd
                    rho += [F(71, 96)] * (gap - 4) + [F(v, 96) for v in rr]
                _, _, D = validate(a, F(167, 96), rho, d)
                positive += D > 0 and sum(a) < 2 * len(a)
                profiles += 1
    require('paired-five domain', (profiles, positive) == (584, 406))
    for ds, rs in cores.values():
        for i, (di, ri) in enumerate(zip(ds, rs)):
            A = F(2, 3) ** (4 - i) if i < 4 else F(3, 32) ** (i - 4)
            B = A - 1 if i < 4 else (1 - A) / 29
            ya = F(167, 96) * A / 2**di
            yb = (F(167, 96) * B + F(ri, 96)) / 2**di
            require('symbolic height for every H>=1', ya < 1 and 1 - ya - yb > 0)
    print('isolated-five profiles', isolated, 'paired-five profiles', profiles)


def peel(C, n, E):
    if C.denominator != 1 or C <= 0:
        return None, 'noninteger', C
    c = int(C)
    b = []
    for left in range(n, 1, -1):
        rest = c - 3 ** (left - 1)
        if rest <= 0 or rest % 2:
            return None, left, c
        v = (rest & -rest).bit_length() - 1
        b.append(v)
        c = rest // 2**v
    if c != 1 or E - sum(b) < 1:
        return None, 1, c
    return b + [E - sum(b)], 0, 1


def tails(m):
    T = 2**m - 1
    L = 1
    rows = []
    domain = 0
    while F(3, 2) ** (L - 1) < 2 * T * T:
        for forward in combinations_with_replacement(range(1, m + 1), L):
            domain += 1
            d = forward[::-1]
            K = 1 + sum(F(3, 2) ** j * (2**dj - 1) for j, dj in enumerate(d)) / (2 * T)
            if K < min(
                [F(3, 2) ** L] + [2**dj * F(3, 2) ** j for j, dj in enumerate(d)]
            ):
                rows.append((K, d))
        L += 1
    return domain, rows


def boundaries():
    expected = [
        (F(7, 6), 1, 3),
        (F(17, 12), 1, 3),
        (F(7, 4), 1, 11),
        (F(43, 24), 2, 3),
        (F(17, 8), 1, 7),
        (F(21, 8), 1, 23),
        (F(43, 16), 2, 1),
        (F(51, 16), 1, 13),
        (F(63, 16), 1, 41),
    ]
    count, small = tails(2)
    require(
        'complete small tail domain',
        count == 44 and {K for K, _ in small} == {K for K, _, _ in expected},
    )
    count, large = tails(4)
    require('complete large tail domain', count == 4844 and len(large) == 887)
    require(
        'no common strict reset slope',
        not ({K for K, _ in small} & {K for K, _ in large}),
    )
    for K, left, c in expected:
        v = (K.denominator & -K.denominator).bit_length() - 1
        s = v + 3
        target = 3 ** (s + 1) + 2**s * (30 * K - 32)
        b, actual_left, actual_c = peel(target, s + 1, s + 5)
        require(
            'isolated-five decode failure',
            b is None and (actual_left, actual_c) == (left, c),
        )
    for s in range(5, 21):
        C = F(3 ** (s + 3) + 418427 * 2 ** (s - 4))
        b, left, c = peel(C, s + 3, s + 15)
        require('triple-five return failure', b is None and (left, c) == (1, 23))
    print('finite reset tails', 44, 4844)


def controls():
    x = [33, 83, 13]
    a = [1, 5, 1]
    for k, expected, b_expected, maximum in (
        (1, [F(67, 3), F(169, 3), F(53, 3)], [1, 4, 2], F(848, 3)),
        (2, [F(17), F(43), F(27)], [1, 3, 3], F(216)),
    ):
        rho = F(7 * (2**k - 1), 60)
        K = 1 + 3 * rho
        offsets = [rho, rho + F(2**k - 1, 2), rho]
        d = [k, k, 0]
        y = [(K * xi + rr) / 2**di for xi, rr, di in zip(x, offsets, d)]
        b = [a[i] - d[i] + d[(i + 1) % 3] for i in range(3)]
        require(
            'coefficient-five witnesses',
            y == expected and b == b_expected and 5 * max(y) + 1 == maximum < 416,
        )
        require(
            'coefficient-five recurrence',
            all(2 ** b[i] * y[(i + 1) % 3] == 5 * y[i] + 1 for i in range(3)),
        )
    require('signed fixed-point tie', F(5, 4) - F(1, 4) == 1)
    require('terminal type excluded', sum((2, 2, 2)) == 2 * len((2, 2, 2)))


def main():
    evidence_parser(__doc__).parse_args()
    scalar()
    contexts()
    boundaries()
    controls()
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
