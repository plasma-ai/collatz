"""Finite exact checks of the written coupled determinant proof; no infinite extrapolation."""

from fractions import Fraction as F
from itertools import permutations, product
from .rs_basis import basis, rs
from tools import Checker

CHECKER = Checker(quiet=True)
CHECKS = 0


def check(c, msg):
    global CHECKS
    if not CHECKER.check(msg, c):
        raise RuntimeError(msg)
    CHECKS += 1


def val(p, x):
    y = F(0)
    for a in reversed(p):
        y = y * x + a
    return y


def det(m):
    out = F(0)
    for a in permutations(range(len(m))):
        term = F(
            (-1)
            ** sum(a[i] > a[j] for i in range(len(a)) for j in range(i + 1, len(a)))
        )
        for i, j in enumerate(a):
            term *= m[i][j]
        out += term
    return out


def v2(x):
    x = F(x)

    def v(n):
        n = abs(n)
        return (n & -n).bit_length() - 1

    return v(x.numerator) - v(x.denominator)


def matmul(a, b):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def Aiter(beta, n):
    a = [[F(i == j) for j in range(3)] for i in range(3)]
    z = beta
    for _ in range(n):
        a = matmul(a, [[1, 0, 0], [0, 1, z], [0, 1, -z]])
        z *= z
    return a


def source(p, q, e, coset=None):
    c = p - q
    mod = q ** len(e)
    inv_p = pow(p, -1, mod)
    ratio = q * inv_p % mod
    residue = 0
    for bit in reversed(e):
        residue = (ratio * residue + bit) % mod
    y = (-c * inv_p * residue) % mod
    if coset is not None:
        y += ((coset - y) * pow(mod, -1, c) % c) * mod if c > 1 else 0
    if y < 100:
        y += mod * c
    return y


def trajectory(p, q, e, y):
    states = [y]
    for bit in e:
        out = p * states[-1] + (p - q) * bit
        check(out % q == 0, 'full intermediate integer bank')
        states.append(out // q)
    return states


def native(p, q, y, e, states):
    if (p, q) == (9, 8):
        xs = [2 * z - 5 for z in states]
        words = ['110', '101']
    elif (p, q) == (243, 128):
        check(all((z - 106) % 115 == 0 for z in states), 'GE coset retained')
        xs = [36 * ((z - 106) // 115) + 31 for z in states]
        words = ['1110110', '1101110']
    elif (p, q) == (2187, 2048):
        check(all(z % 139 == 0 for z in states), 'Z2187 coset retained')
        xs = [128 * (z // 139) - 17 for z in states]
        words = ['11110111000', '11110110100']
    else:
        return
    for x, target, bit in zip(xs, xs[1:], e):
        word = words[bit]
        check(x > 0, 'positive native integer')
        for b in word:
            check(x % 2 == int(b), 'native parity guard')
            x = (3 * x + 1) // 2 if x % 2 else x // 2
        check(x == target, 'native block endpoint')


def main():
    B = basis(12)
    Q = B['rows']
    check(
        B['degrees'] == [3, 4, 5] and B['orders'] == [[12, -4], [12, -8], [12, 4]],
        'explicit contact rows',
    )
    check(B['det'] == 16 and B['norms'] == [8, 20, 28], 'basis determinant and prices')
    Q[1] = [poly[1:] for poly in Q[1]]
    check(
        Q
        == [
            [[-2, 0, -2], [1, 0, 0, -1], [1, 0, 0, 1]],
            [[-2, 0, -2, 8], [2, -1, -1, -2], [0, -1, 1]],
            [[2, 0, 2, -4, 0, 8], [-2, 1, 1, 0, -2], [0, 1, -1, -2, 2]],
        ],
        'displayed matrix equals exact construction',
    )
    B['degrees'] = [3, 3, 5]
    rows = []
    for p, q in [(3, 2), (9, 8), (243, 128), (2187, 2048)]:
        beta = F(q, p)
        c = p - q
        check((q**11 > p**9) == (p != 3), 'exact required slope')
        for n in range(6):
            t = 2**n
            N = 11 * t
            W = beta**t
            A = Aiter(beta, n)
            P = [[val(poly, W) for poly in row] for row in Q]
            check(det(P) == 16 * W**11, 'nonzero basis specialization')
            check(det(A) != 0, 'invertible signed iteration')
            check(
                max(sum(abs(x) for x in row) for row in A) <= 1 / (1 - beta),
                'full matrix norm bound',
            )
            for sign in [-1, 1]:
                e = [(1 + sign * rs(j)) // 2 for j in range(N)]
                coset = 106 if p == 243 else 0
                y = source(p, q, e, coset)
                states = trajectory(p, q, e, y)
                native(p, q, y, e, states)
                a = [p * (2 * y + 1), sign * c, 0]
                h = matmul([a], A)[0]
                partial = sum(rs(j) * beta**j for j in range(N))
                err = a[0] + a[1] * partial
                check(
                    err == p * beta**N * (2 * states[-1] + 1),
                    'exact source approximation',
                )
                check(v2(err) == N * v2(q), 'exact source valuation')
                ds = []
                for omit in range(3):
                    kept = [j for j in range(3) if j != omit]
                    d = det([h] + [P[j] for j in kept])
                    D = (t - 1) + t * sum(B['degrees'][j] for j in kept)
                    Z = d * p**D
                    check(Z.denominator == 1, 'complete denominator clearing')
                    if d:
                        check(v2(Z) >= N * v2(q), 'whole integer divisibility')
                        check(
                            abs(Z) <= 1120 * (abs(y) + 1) * p ** (9 * t),
                            'complete real price',
                        )
                    ds.append(bool(d))
                check(any(ds), 'source row has a nonzero retained minor')
                check(
                    q ** (11 * t) <= 1120 * (abs(y) + 1) * p ** (9 * t),
                    'finite source bill',
                )
                rows.append(
                    dict(
                        p=p, q=q, n=n, sign=sign, source_bits=y.bit_length(), nonzero=ds
                    )
                )
        # All chart cosets are tested at the first determinant scale.
        for coset in range(c):
            for sign in [-1, 1]:
                e = [(1 + sign * rs(j)) // 2 for j in range(11)]
                y = source(p, q, e, coset)
                trajectory(p, q, e, y)
                check(y % c == coset if c > 1 else True, 'every coset retained')
                check(q**11 <= 1120 * (y + 1) * p**9, 'every-coset source bill')
        for n in range(3):
            W = beta ** (2**n)
            A = Aiter(beta, n)
            P = [[val(z, W) for z in r] for r in Q]
            for a in product(range(-2, 3), repeat=3):
                if a == (0, 0, 0):
                    continue
                h = matmul([a], A)[0]
                check(
                    any(
                        det([h] + [P[j] for j in range(3) if j != omit])
                        for omit in range(3)
                    ),
                    'all rational directions finite panel',
                )
        # At the constant solution y=-1, the nonzero determinant retains the heavy row.
        for n in range(5):
            t = 2**n
            W = beta**t
            h = [F(-p), F(p) * (1 - W)]
            frozen = [-1, 1 - W]
            heavy = [-(W**11), W**11]
            check(det([h, frozen]) == 0, 'constant cycle heavy omission degenerates')
            check(det([h, heavy]) != 0, 'constant cycle only light omission survives')
    return dict(checks=CHECKS, finite_source_cases=len(rows))
