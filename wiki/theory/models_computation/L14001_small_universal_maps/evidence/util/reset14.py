"""Exercise the rotating word and the scalar implementation at modulus 14.

The short word tests the actual two floor formulas. The separate scalar
example uses small strides so all raw affine iterations can be evaluated.
Neither example needs to store a universal machine.
"""

from __future__ import annotations

from collections.abc import Callable
from fractions import Fraction as F
from math import lcm


def _word(check: Callable[[str, bool], bool]) -> None:
    """Run short rotations through requests and both kinds of switch."""
    w = 24
    P, Q, R = 3, 5, 5
    K = w * P * Q
    m = K * R
    ka, kb = w * Q, w * P
    s = 2
    D = kb + s * K
    L = (1 << m) - 1
    M = 4 * L
    G = 1 << D
    h = L // ((1 << K) - 1)

    def rot(W: int, pos: int) -> int:
        return (W >> pos) | ((W << (m - pos)) & L)

    def step(x: int) -> int:
        t = x % 8
        if t % 2 == 0:
            return x // 2
        if t % 4 == 1:
            return (x + L) // 2
        if t == 3:
            return (x + (M // 2) * ((336 * x) // M) + 3 * h * ((1 << ka) - 1)) // 2
        return (x + M * (G - 13) * (x // (13 * M)) + 3 * h * ((1 << kb) - 1)) // 2

    def run(src: str, n: int) -> bool:
        grid = ['N'] * (P * Q * R)
        grid[0] = src
        bnext = D // w
        if src == 'B':
            grid[bnext] = 'S'
        grid[(bnext + 3) % len(grid)] = 'A'
        grid[(bnext + 10) % len(grid)] = 'B'
        W = 0
        for i, c in enumerate(grid):
            letter = {'A': 16, 'B': 4, 'S': 4, 'N': 1}[c]
            if grid[(i + 1) % len(grid)] == 'S':
                letter += 20 << (w - 6)
            W += letter << (w * i)
        x = M * n + W + 3 * h
        if src == 'A' and n % 2 == 0:
            times = ka
            out = 169 * n >> ka
        elif src == 'A':
            times = kb
            out = G * (n // 13) >> kb
        elif src == 'B' and n % 13 == 0:
            times = D + kb
            out = G * (n // 169) >> kb
        else:
            times = D + ka
            out = 13 * n >> ka
        for _ in range(times):
            x = step(x)
        return x == M * out + rot(W, times % m) + 3 * h

    for name, letter, inputs in (
        ('ordinary A', 'A', (n << (ka + 3) for n in range(1, 11))),
        ('A switches to B', 'A', (13**n for n in range(1, 11))),
        ('ordinary B pair', 'B', (169 * n << ka for n in range(1, 11))),
        ('failed B and correction', 'B', (1 << (ka + 12 * n) for n in range(1, 11))),
    ):
        check('14 word, ' + name, all(run(letter, n) for n in inputs))
    check('14 word, positive small outputs', all(step(i) > 0 for i in range(1, 1000)))

    def halt(i: int) -> bool:
        W = (65 << (m - 8)) + (i << (m - w)) + 16 + 3 * h * (1 << w)
        x = M + W
        x = step(step(x))
        if not (x % 8 == 3 and 336 * x // M == 89):
            return False
        if not (332 * M < 1000 * (336 * x % M) < 334 * M):
            return False
        stride = M // 28
        bias = stride - (12 * x) % stride
        if not (stride % 2 == 1 and bias % 6 == 0 and 12 * x + bias == 90 * stride):
            return False
        for n in [1, 2, 3, 51, 1 << 80]:
            for hi in [0, 20]:
                for low in range(1, 20):
                    q = (hi << (m - 6)) + (low << (m - 24)) + 3 * h + 16
                    val = M * n + q
                    t = 336 * val // M + 1
                    if t != 336 * n + 1 + 26 * (hi != 0):
                        return False
                    depth = t * stride - (12 * val + bias)
                    if not (0 < depth < stride and depth % 6 == 3):
                        return False

        return True

    check(
        '14 word, terminal floor and ordinary depths', all(halt(i) for i in range(1, 8))
    )


def check_reset14(check: Callable[[str, bool], bool]) -> None:
    """Check the translated rules, complete paths and stopped output."""
    _word(check)
    U, k, s, a, N, L = 12, 13, 14, 37, 45, 3
    b = {'A': 9, 'B': 12}
    delta = {'A': 6, 'B': 2}
    w = {'A': 0, 'B': 1}
    K = {'A': 2, 'B': 2}
    c = {'A': 1, 'B': 1}
    W = {i: s * (b[i] + U * K[i]) for i in b}
    h = {i: s * (a - k + U * c[i] - delta[i] - U * K[i]) + w[i] for i in b}
    h['H'] = s * (a - k) + s + 1 - k
    check('14 table, positive initial scratch', min(h.values()) > 0)
    D = 2 ** (k + 3)
    V = 1 + 2**k
    normalizer = 1 + 7 * D
    d = F(14, normalizer)
    big = 81 * normalizer ** (N + k)

    def crt(x: int, y: int, scale: int = 1) -> int:
        # Residues x modulo D, y modulo 7, and divisibility by scale
        m = (x * pow(scale, -1, D)) % D
        return scale * (m + D * ((y * pow(scale, -1, 7) - m) * pow(D, -1, 7) % 7))

    def slope(u: int, v: int, f2: int, f7: int) -> F:
        P = crt(f2 * pow(7, v - u, D), f7 * pow(2, u - v, 7), big)
        return F(7) ** u * F(2) ** v * P

    S = slope(1, -s, 1, 3)
    G = {}
    g2 = {}
    for i, r in [('A', 2), ('B', 5)]:
        p = pow(2, k + w[i], 7) * pow(r, -1, 7) % 7
        if p % 2 == 0:
            p += 7
        G[i] = F(7**k * p, 2 ** w[i])
        g2[i] = pow(7, k + w[i], D) * p % D
    R = {'H': 1 + (d ** (1 - k) - 1) / S, 'A': 1 / G['A'], 'B': 1 / G['B']}
    away = lcm(*(t.denominator for t in R.values()))
    while away % 7 == 0:
        away //= 7
    while away % 2 == 0:
        away //= 2
    C = 7**k * crt(-1, 2**k, away * big)
    o = {i: r * C for i, r in R.items()}

    check(
        '14 table, integral centers and cells',
        all(v.denominator == 1 for v in o.values())
        and [(i, v % 2, v % 7) for i, v in o.items()]
        == [('H', 1, 5), ('A', 1, 2), ('B', 0, 5)],
    )

    rows = {}

    def put(p: int, r: int, name: str, u: F, v: F | int = 0, pad: bool = False) -> None:
        if pad:
            u, v = u * d**N, v * d**N
        z = r if r % 2 == p else r + 7
        if (
            z in rows
            or u <= 1
            or (14 * u).denominator != 1
            or (z * u + v).denominator != 1
        ):
            raise ArithmeticError(f'invalid modulus-14 rule for {name} at {z}')
        rows[z] = name, u, v

    put(0, 0, 'N', 1 / d)
    put(1, 0, 'T', S, C * (1 - S), True)
    put(1, 1, 'bit1', F(9, 2), F(39, 2))
    put(1, 3, 'bit2', F(9, 2), F(-1, 2))
    for i, p, r in [('A', 1, 2), ('B', 0, 5), ('H', 1, 5)]:
        if i == 'H':
            u = slope(-2 * U, s * U, pow(V, -1, D), 1)
        else:
            put(0, 2 if i == 'A' else 4, 'help' + i, G[i])
            u = slope(-b[i], W[i], pow(V, K[i], D), 1)
        put(p, r, i, u, (1 - u) * o[i], True)
    R0 = C / d**k
    R1 = 9 * (R0 - 1) / 2 + 24
    R2 = 9 * (R1 - 1) / 2 + 4
    for r, p, i, j, offset, f2, f7 in [
        (1, 0, 'H', 0, 0, 1, 5),
        (3, 0, 'H', 1, U * L, pow(V, L, D), 5),
        (
            6,
            0,
            'A',
            2,
            delta['A'],
            pow(V, c['A'] - K['A'], D) * pow(g2['A'], -1, D),
            -2,
        ),
        (
            6,
            1,
            'B',
            2,
            delta['B'],
            pow(V, c['B'] - K['B'], D) * pow(g2['B'], -1, D),
            -4,
        ),
    ]:
        u = slope(offset - a, h[i], f2, f7) * d**k / F(9, 2) ** j
        put(p, r, 'enter' + i, u, o[i] - u * [R0, R1, R2][j], True)
    check('14 table, unique reset cell', set(rows) == set(range(14)) - {11})
    J = max([1] + [int(abs(v) / (u - 1)) + 1 for _, u, v in rows.values()])
    J += (10 - J) % 14
    # On positive inputs, the translated rule is integral and increasing above the diagonal.
    valid = True
    for z in range(1, 15):
        if z == 1:
            continue
        _name, u, v = rows[(z + J) % 14]
        valid &= (u * (z + J) + v).denominator == 1 and u * (z + J) + v > z + J

    check('14 table, integral and increasing after translation', valid)
    # Pick an extra prime for the output code, away from all slope factors.
    prime = next(
        p
        for p in (5, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)
        if all(u.numerator % p and u.denominator % p for _, u, _ in rows.values())
    )
    visited = set()

    def trace(X: int, code: int) -> bool:
        scale = 7 ** (a + U * X)
        mu = crt(-C * pow(V, X, D) * pow(7, -(a + U * X), D), -pow(2, a + U * X, 7))
        mu += 7 * D * (1 + J // scale)
        modulus = prime ** (code + 1)
        mu += 7 * D * ((prime**code - mu) * pow(7 * D, -1, modulus) % modulus)
        y = C + scale * mu
        if y - J <= 1:
            return False
        i = 'H' if X % 4 in (0, 1, 2) else ('A' if X % 8 == 3 else 'B')
        if i == 'H':
            out = (X + (X % 2) * L) // 2
            n = out
            depth = 0
        else:
            n, rem = divmod(U * X + delta[i], b[i])
            n += bool(rem)
            depth = (-rem) % b[i]
            out = X + c[i] + K[i] * (n - 1)
        seq = ['N'] * k + ['bit1', 'bit2'][: {'H': X % 2, 'A': 2, 'B': 2}[i]]
        seq += ['enter' + i] + ['N'] * N
        seq += ([i] + ['N'] * N) * (n - 1) + [i] + ['N'] * (N - depth)
        if i == 'H':
            seq += ['T'] + ['N'] * (N - k + 1)
        elif depth:
            seq += ['help' + i] + ['N'] * depth
        stop = i == 'A' and depth == 0
        if not stop:
            seq += (['T'] + ['N'] * N) * (a - k + U * out + depth)
        for want in seq:
            visited.add(y % 14)
            name, u, v = rows[y % 14]
            if name != want:
                return False
            den = lcm(u.denominator, v.denominator)
            new, r = divmod(int(den * u) * y + int(den * v), den)
            if not (r == 0 and new > y):
                return False
            y = new
        center = o['A'] if stop else C
        if (y - center) % modulus == 0 or (y - center) % prime**code:
            return False
        if stop:
            if (y - J) % 14 != 1:
                return False
            visited.add(11)
            return True
        new_mu, r = divmod(y - C, 7 ** (a + U * out))
        if not (r == 0 and new_mu > 0):
            return False
        if (pow(7, a + U * out, D) * new_mu + C * pow(V, out, D)) % D != 0:
            return False
        if pow(2, -a - U * out, 7) * new_mu % 7 != 6:
            return False

        return True

    for code, (X, case) in enumerate(
        [
            (2, 'even'),
            (1, 'odd passive'),
            (3, 'A overrun'),
            (7, 'B overrun'),
            (19, 'A halt'),
        ]
    ):
        check('14 table, path and output valuation for ' + case, trace(X, code))
    check('14 table, every residue visited', visited == set(range(14)))
