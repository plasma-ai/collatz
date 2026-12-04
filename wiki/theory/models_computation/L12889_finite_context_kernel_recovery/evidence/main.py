"""Exact context elimination, locality, and localized forcing controls.

Run from the repository root with uv run --no-sync python <this path>.
The symbolic proof, not the finite window tests, supplies all window sizes.
"""

from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)
P = (1, 2, 1, 2, 2)
Q = (1, 2, 1, 2, 1, 2, 2)
N = {'P': 5, 'Q': 7}
E = {'P': 8, 'Q': 11}
C = {'P': 319, 'Q': 3767}


def require(name, condition):
    if not CHECK.check(name, bool(condition)):
        raise ValueError(name)


def smooth(q):
    den = q.denominator
    for prime in (2, 3):
        while den % prime == 0:
            den //= prime
    return den == 1


def context_elimination():
    rng = Random(37)
    checked = 0
    for ell in range(1, 8):
        states = [''.join(s) for s in product('PQ', repeat=ell)]
        ps, qs = 'P' * ell, 'Q' * ell
        for cur in range(ell):
            for _ in range(8):
                K = F(rng.randrange(-40, 40), rng.randrange(1, 50))
                rho = {
                    s: F(rng.randrange(-100, 100), rng.randrange(1, 50)) for s in states
                }

                def load(s, new):
                    t = s + new
                    L = t[cur]
                    return K * C[L] + 2 ** E[L] * rho[t[1:]] - 3 ** N[L] * rho[s]

                TP, TQ = load(ps, 'P'), load(qs, 'Q')
                total = F(0)
                two = 1
                s = qs
                letters = ''
                for _ in range(ell):
                    L = (s + 'P')[cur]
                    letters += L
                    total = 3 ** N[L] * total + two * load(s, 'P')
                    two *= 2 ** E[L]
                    s = (s + 'P')[1:]
                h, j = ell - cur, cur
                u, v, A, B = 3 ** (5 * j), 2 ** (8 * j), 3 ** (7 * h), 2 ** (11 * h)
                coeffs = [
                    F(139 * v * B, u * B * 93312),
                    F(13 * u * A, u * B * 93312),
                    F(-1807, u * B * 93312),
                ]
                recovered = sum(a * b for a, b in zip(coeffs, (TP, TQ, total)))
                require(
                    'path order and recovery',
                    letters == 'Q' * h + 'P' * j and s == ps and recovered == K,
                )
                pc = [(int(i == 0) - 319 * x) / 13 for i, x in enumerate(coeffs)]
                qc = [(3767 * x - int(i == 1)) / 139 for i, x in enumerate(coeffs)]
                require(
                    'all coefficient denominators smooth',
                    all(smooth(x) for x in coeffs + pc + qc),
                )
                checked += 1
    require('context parameter domain', checked == 224)
    print('context elimination cases', checked)


def numerators(a, p=3):
    cs = []
    for start in range(len(a)):
        two = 1
        c = 0
        for j in range(len(a)):
            c += p ** (len(a) - 1 - j) * two
            two *= 2 ** a[(start + j) % len(a)]
        cs.append(c)
    return cs, 2 ** sum(a) - p ** len(a)


def locality():
    checked = 0
    for a in (P + Q, P * 2 + Q * 3, P * 3 + Q * 2, (1, 3, 1, 5), (2, 2, 2)):
        cs, D = numerators(a)
        n = len(a)
        for i, c in enumerate(cs):
            for alpha in range(1, min(sum(a), 12) + 1):
                q = 2**alpha
                S = 0
                residue = 0
                for j in range(n):
                    if S < alpha:
                        residue -= pow(3, -j - 1, q) * 2**S
                    S += a[(i + j) % n]
                require('dyadic locality', residue % q == c * pow(D, -1, q) % q)
                checked += 1
            for beta in range(1, min(n, 9) + 1):
                q = 3**beta
                S = 0
                residue = 0
                for k in range(1, beta + 1):
                    S += a[(i - k) % n]
                    residue += 3 ** (k - 1) * pow(2, -S, q)
                require('triadic locality', residue % q == c * pow(D, -1, q) % q)
                checked += 1
    require('declared locality domain', checked == 252 + 651 + 609 + 56 + 27)
    print('locality residue checks', checked)


def controls():
    checked = 0
    for n in range(3, 9):
        for a in product((1, 2), repeat=n):
            D = 2 ** sum(a) - 3**n
            if D <= 1:
                continue
            for j in range(n):
                d = [0] * n
                d[j] = 1
                if min(a[i] - d[i] + d[(i + 1) % n] for i in range(n)) < 1:
                    continue
                delta = 3 ** (n - 1 - j) * 2 ** sum(a[:j])
                require('single-cut unit obstruction', gcd(delta, D) == 1)
                checked += 1
    require('binary one-cut domain', checked == 842)
    a = (1, 5, 1)
    d = (2, 2, 0)
    cs, D = numerators(a, p=5)
    x = [F(c, D) for c in cs]
    y = []
    for start in range(3):
        S = 0
        total = 0
        for j in range(3):
            i = (start + j) % 3
            total += 5 ** (2 - j) * 2**S * 2 ** d[i]
            S += a[i]
        y.append(F(total, D * 2 ** d[start]))
    require(
        'coefficient-five source and target', x == [33, 83, 13] and y == [17, 43, 27]
    )
    require(
        'coefficient-five complete height',
        5 * max(x) + 1 == 416 and 5 * max(y) + 1 == 216,
    )
    require(
        'repetition qualification',
        [[x // q for x in (1, 1)] for q in (1, 2, 3)] == [[1, 1], [0, 0], [0, 0]],
    )
    print('single-cut binary checks', checked)


def main():
    evidence_parser(__doc__).parse_args()
    context_elimination()
    locality()
    controls()
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
