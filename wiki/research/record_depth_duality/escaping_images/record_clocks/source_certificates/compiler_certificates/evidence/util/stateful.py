"""One-bit anticipated native embeddings with variable block lengths."""

from fractions import Fraction as F
from math import gcd
from itertools import product
from util.native import native_words, source, offset

P, Q, A, R = 243, 128, 106, 115
WORDS = native_words(1)
GUARD = (18, 87)
H = (17, 79)


def strip23(n):
    a = b = 0
    while n % 2 == 0:
        n //= 2
        a += 1
    while n % 3 == 0:
        n //= 3
        b += 1
    return n, a, b


def decode(n, k, b):
    if n <= 0 or not 0 <= k <= n or b.denominator != 1:
        return None
    b = int(b)
    q = 2**n
    p = 3**k
    x = (-b * pow(p, -1, q)) % q
    word = []
    for _ in range(n):
        word.append(x % 2)
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    if sum(word) != k or offset(word) != (p, b, q):
        return None
    return ''.join(map(str, word))


def candidates(umax):
    out = [[], []]
    for ep in (0, 1):
        for U in range(1, umax + 1):
            for b in WORDS:
                if (H[ep] * U - b) % R == 0:
                    u = F(U, Q)
                    c = ((A + ep) * u - b) / R
                    if not ((u * GUARD[ep] + c).denominator == 1):
                        raise ArithmeticError(
                            'Certificate obligation failed: (u * GUARD[ep] + c).denominator == 1'
                        )
                    out[ep].append((U, u, c, b, strip23(U)))
    return out


def certify(umax=1224):
    cand = candidates(umax)
    out = []
    for z0 in cand[0]:
        for z1 in cand[1]:
            U0, u0, c0, b0, s0 = z0
            U1, u1, c1, b1, s1 = z1
            if s0[0] != s1[0]:
                continue
            e2 = s1[1] - s0[1]
            e3 = s1[2] - s0[2]
            n01, k01 = 7 - e2, 5 + e3
            n10, k10 = 7 + e2, 5 - e3
            if n01 <= 0 or n10 <= 0 or not 0 <= k01 <= n01 or not 0 <= k10 <= n10:
                continue
            b01 = 2**n01 * (u1 * F(A, Q) + c1) - 3**k01 * c0
            b10 = 2**n10 * (u0 * F(A + 1, Q) + c0) - 3**k10 * c1
            w01 = decode(n01, k01, b01)
            w10 = decode(n10, k10, b10)
            if w01 is None or w10 is None:
                continue
            words = [[WORDS[b0], w01], [w10, WORDS[b1]]]
            us = [u0, u1]
            cs = [c0, c1]
            # Exhaust all length-six original words from their prescribed
            # least native source, with no replacement at state transitions.
            for bits in product((0, 1), repeat=6):
                g = source(bits)
                y = us[bits[0]] * g + cs[bits[0]]
                if not (y.denominator == 1):
                    raise ArithmeticError(
                        'Certificate obligation failed: y.denominator == 1'
                    )
                y = int(y)
                for ep, ep1 in zip(bits, bits[1:]):
                    for bit in words[ep][ep1]:
                        if not (y % 2 == int(bit)):
                            raise ArithmeticError(
                                'Certificate obligation failed: y % 2 == int(bit)'
                            )
                        y = (3 * y + 1) // 2 if y % 2 else y // 2
                    if not ((P * g + A + ep) % Q == 0):
                        raise ArithmeticError(
                            'Certificate obligation failed: (P * g + A + ep) % Q == 0'
                        )
                    g = (P * g + A + ep) // Q
                    if not (y == us[ep1] * g + cs[ep1]):
                        raise ArithmeticError(
                            'Certificate obligation failed: y == us[ep1] * g + cs[ep1]'
                        )
            out.append(
                dict(
                    U=[U0, U1],
                    u=list(map(str, us)),
                    c=list(map(str, cs)),
                    words=words,
                    completion_max=str(max(us)),
                    native_replays=64,
                )
            )
    out.sort(key=lambda z: (max(z['U']), sum(z['U']), z['U']))
    report = dict(
        denominator=Q,
        coefficient_numerator_bound=umax,
        candidates=[len(z) for z in cand],
        embeddings=out,
        best=out[:10],
    )
    return report
