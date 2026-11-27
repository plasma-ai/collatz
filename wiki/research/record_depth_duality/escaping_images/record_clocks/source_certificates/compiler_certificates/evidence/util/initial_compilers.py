"""Initial-state native compiler floors, without a max-slope cutoff.

Each chosen initial state is exhaustively bounded by 153/16. The return
cycle fixes both total length and odd count, hence the other slope has a
finite exact list, even though it is not bounded by 153/16.
"""

from fractions import Fraction as F
from itertools import product
from util.native import native_words, source
from util.stateful import decode

P, Q, D, R = (243, 128, 106, 115)
WORDS = native_words(1)
H = (17, 79)


def candidates(e, U):
    u = F(U, Q)
    return [(u, ((D + e) * u - b) / R, b) for b in WORDS if (H[e] * U - b) % R == 0]


def edge(left, right, e, n, k):
    u, c, _ = left
    v, d, _ = right
    b = 2**n * (v * F(D + e, Q) + d) - 3**k * c
    return decode(n, k, b)


def solve(initial, bound=F(153, 16)):
    found = []
    tests = 0
    for U in range(1, int(Q * bound) + 1):
        for z in candidates(initial, U):
            for n in range(1, 14):
                for k in range(max(0, n - 4), min(10, n) + 1):
                    V = F(U) * F(3) ** (k - 5) * F(2) ** (7 - n)
                    if V.denominator != 1:
                        continue
                    for zz in candidates(1 - initial, int(V)):
                        tests += 1
                        w = edge(z, zz, initial, n, k)
                        v = edge(zz, z, 1 - initial, 14 - n, 10 - k)
                        if w is None or v is None:
                            continue
                        zs = [None, None]
                        zs[initial], zs[1 - initial] = (z, zz)
                        ws = [[WORDS[zs[0][2]], None], [None, WORDS[zs[1][2]]]]
                        ws[initial][1 - initial], ws[1 - initial][initial] = (w, v)
                        for bits in product((0, 1), repeat=6):
                            g = source(bits)
                            y = zs[bits[0]][0] * g + zs[bits[0]][1]
                            if not y.denominator == 1:
                                raise ArithmeticError(
                                    'Certificate obligation failed: y.denominator == 1'
                                )
                            y = int(y)
                            for a, b in zip(bits, bits[1:]):
                                for ch in ws[a][b]:
                                    if not y % 2 == int(ch):
                                        raise ArithmeticError(
                                            'Certificate obligation failed: y % 2 == int(ch)'
                                        )
                                    y = (3 * y + 1) // 2 if y % 2 else y // 2
                                if not (P * g + D + a) % Q == 0:
                                    raise ArithmeticError(
                                        'Certificate obligation failed: (P * g + D + a) % Q == 0'
                                    )
                                g = (P * g + D + a) // Q
                                if not y == zs[b][0] * g + zs[b][1]:
                                    raise ArithmeticError(
                                        'Certificate obligation failed: y == zs[b][0] * g + zs[b][1]'
                                    )
                        found.append(
                            dict(
                                u=[str(v[0]) for v in zs],
                                c=[str(v[1]) for v in zs],
                                words=ws,
                                replays=64,
                            )
                        )
    found.sort(key=lambda v: (F(v['u'][initial]), max(map(F, v['u']))))
    return dict(
        initial=initial,
        bound=str(bound),
        tests=tests,
        count=len(found),
        compilers=found,
    )
