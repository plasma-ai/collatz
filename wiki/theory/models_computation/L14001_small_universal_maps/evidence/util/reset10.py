"""Check the base-five arithmetic, edge counts and ten-row construction.

The word example follows the complete exceptional repair. The table uses
shorter strides and traces raw integers. The examples are independent.
"""

from __future__ import annotations

from collections.abc import Callable
from fractions import Fraction as F
from math import lcm


def _word() -> bool:
    """Exercise the two ordinary jumps, both switches and the surplus repair."""
    P, Q, K = 1, 4, 9
    D, W = 37631, 18589
    t = 26
    z = Q - P
    B = 5**Q + 5**P
    S = 5**z - 1
    R = 5**K - 1
    m = (D // K + 3) * K
    M = 5**m - 1
    h = M // R
    power, cost = 5**D, t**W
    numer = (R // S) * (power - cost)
    if S * (R // S) != R:
        return False
    if not (B * cost < t * numer < (B + 1) * cost):
        return False

    def jump(x: int) -> int:
        if x % 25 != 2:
            raise ArithmeticError('wrong jump digit')
        return x + h * (5**P - 1) + h * S * ((numer * x) // (cost * M))

    def pulse(x: int) -> int:
        if x % 5 != 1:
            raise ArithmeticError('wrong increment digit')
        return x + M + M * (t - 1) * (x // M)

    def divide(x: int) -> int:
        y, rem = divmod(x, 5)
        if rem:
            raise ArithmeticError('inexact rotation')
        return y

    # A short jump forced by the first zero test.
    n0 = 24 * cost
    if jump(M * n0 + h) != M * (24 * power) + h * 5**P:
        return False
    if pulse(M * 5 * n0 + h) != M * (5 * n0 * t) + h + M:
        return False

    # A regular short jump and a regular long jump.
    for distance, word in ((P, 1), (Q, 1 + t * 5 ** (m - z))):
        x = M * (25 * cost) + word + h
        if jump(x) != M * (25 * power) + word + h * 5**distance:
            return False

    # Arrange the local failure congruence 5^u w = 1 mod t^W. Only
    # this congruence and 5^2 | n are needed in the local calculation.
    u = 2
    w0 = pow(5**u, -1, cost)
    w = w0 + cost * ((-1 - w0) % 25)
    n = 5**u * w * t
    r, rem = divmod(n, cost)
    if not (w % 25 == 24 and rem == t):
        return False

    # Place two omitted pulses and the other W-2 pulses, keeping all
    # positions of the moved marker clear up to and including D.
    third = 2 * Q - P
    marks = set(range(third, D, K))
    if third == D % K:
        return False
    ones = {0, 2}
    for i in range(3, D):
        if len(ones) + len(marks) == W:
            break
        if i not in marks:
            ones.add(i)
    if len(ones) + len(marks) != W:
        return False
    word = 0
    for i in reversed(range(D)):
        word = 5 * word + (i in ones)
    x = jump(M * n + word + h)
    q = word + h * 5**third
    if x != M * (power * r + t) + q:
        return False
    for _ in range(3):
        x = divide(x)
        q = (q + (q % 5) * M) // 5
    data = M * (power // 125) * r
    if x != data + q:
        return False

    # Track data=M*n and q separately to avoid a long division by M at
    # every pulse. At each step q<M, so the active floor is exactly n.
    top = (M + 1) // 5
    for i in range(3, D):
        if not (0 <= q < M):
            return False
        q, digit = divmod(q, 5)
        if digit != int(i in marks or i in ones):
            return False
        if digit:
            data *= t
            q += top
        data = divide(data)

    if q % 5 != 0:
        return False
    if data != M * ((n - t) // t**2):
        return False
    if pulse(data + q) != M * (n // t) + q:
        return False
    return True


def _counts() -> bool:
    """Check the two counter updates on sample scales without storing a word."""
    p, q = 10007, 30022
    P, Q = 10 * p, 10 * q
    z = Q - P
    K = 2 * P * Q * z
    N = 100
    F0 = 100 * K
    B0 = 20 * N * F0
    # Only the counting equations are under test. Use a rational density
    # in the allowed interval without imposing the independent floor bounds.
    D = K**4 + 2 * Q - P + K // 2
    W = 49 * D // 100
    kappa = (W + F(P + Q, 2 * K)) / D
    rho = kappa - F(1, K)
    H = 8 * K * K * D * D * z
    H2 = (kappa / 2 - F(z, 4 * K * D)) * H
    M0 = (D * K * kappa / z - F(1, 2)) * H + 2 * D * B0
    if H2.denominator != 1 or M0 % (2 * K * D):
        return False
    for du, dv, e in ((-H, 3 * H2, 0), (-H, 3 * H2, 1), (H, -H2, 0)):
        for offset in (-90, 0, 90):
            gap = 10 * offset * F0 * D
            length = M0 + gap
            jumps = (length + du) / D
            long_count = B0 + gap // (2 * D) - (K // z + 2) * e
            short = jumps - long_count - e
            neutral = (length - P * short - Q * long_count - (2 * Q - P) * e) / K
            ones = rho * length
            if any(
                n.denominator != 1 or n <= 0 for n in (ones, short, neutral, long_count)
            ):
                return False
            if not (10 * N * F0 < long_count < 26 * N * F0):
                return False
            if D * jumps - length != du or ones + neutral - W * jumps - e != dv:
                return False
    return True


def _table(check: Callable[[str, bool], bool]) -> bool:
    """Build the repeated helper and trace the decision and power entries."""
    q, r = 4, -13
    b = {'A': 4, 'B': 12}
    j = {'A': 1, 'B': 2}
    col_H, col_A, col_B = 4, 3, 3
    res_A, res_B = 2, 1
    examples = (10, 2, 1, 27)
    U, k, N = 1, 7, 32
    K = j['B'] * k
    a, s = K + 2, K + 1
    E = 5 ** (K + 1)
    normalizer = 1 + 2 * E
    D = F(10, normalizer)
    V = 1 + q * 5 ** (K - 1)
    g = 2**k * 9
    L = {'A': 1, 'B': 1}
    c = {'A': 1, 'B': 1}
    delta = {'A': 1, 'B': 1}
    W = {i: s * (b[i] + U * L[i]) for i in b}
    h = {i: s * (a - j[i] * k + U * c[i] - delta[i] - U * L[i]) for i in b}
    h['H'] = s * (a - K + 1) + 1 - K
    if not (min(h.values()) > 0):
        return False

    def unit(m: int, scale: int = 1) -> int:
        p = m * pow(scale, -1, E) % E
        return (p + (p % 2 == 0) * E) * scale

    def slope(x: int, y: int, m: int) -> F:
        return F(2) ** x * F(5) ** y * unit(m * pow(2, y - x, E), normalizer ** (N + K))

    S = slope(1, -s, 1)
    ratios = {'A': F(g), 'B': F(1), 'H': g ** j['B'] * (1 + (D ** (1 - K) - 1) / S)}
    factor = lcm(*(c.denominator for c in ratios.values()))
    if not (factor % 2 and factor % 5):
        return False
    oB = unit(1, factor * normalizer**N)
    o = {i: t * oB for i, t in ratios.items()}
    C = g ** j['B'] * oB
    if not (all(v.denominator == 1 for v in o.values())):
        return False
    if [o[i] % 10 for i in ('A', 'B', 'H')] != [2, 1, 9]:
        return False
    rows = {}

    def put(
        parity: int,
        col: int,
        name: str,
        u: F | int,
        v: F | int = 0,
        padded: bool = False,
    ) -> None:
        if padded:
            u *= D**N
            v *= D**N
        z = next(i for i in range(10) if i % 2 == parity and i % 5 == col)
        if (
            z in rows
            or u <= 1
            or (10 * u).denominator != 1
            or (z * u + v).denominator != 1
        ):
            raise ArithmeticError(f'invalid modulus-10 rule for {name} at {z}')
        rows[z] = (name, u, v)

    put(0, 0, 'N', 1 / D)
    put(1, 0, 'G', g)
    put(0, col_H, 'T', S, C * (1 - S), True)
    for i, parity, col, ep, ec in [
        ('H', 1, col_H, 0, 1),
        ('A', 0, 2, 1, col_A),
        ('B', 1, 1, 0, col_B),
    ]:
        if i == 'H':
            S_i = slope(-5 * U, s * U, pow(V, -4, E))
            S_in = slope(-a, h[i], 1)
        else:
            S_i = slope(-b[i], W[i], pow(V, L[i], E))
            S_in = slope(delta[i] - a, h[i], pow(V, c[i] - L[i], E) * pow(g, -j[i], E))
        put(parity, col, i, S_i, o[i] * (1 - S_i), True)
        p = K if i == 'A' else K - 1
        put(ep, ec, 'enter' + i, S_in * D**p, o[i] - S_in * C, True)
    if set(rows) != set(range(10)) - {7}:
        return False
    J = max([1] + [int(abs(v) / (u - 1)) + 1 for _, u, v in rows.values()])
    mB = -C * pow(V, 1 - r + c['B'] - L['B'], E) * pow(g, -2, E) % E
    modB = 5 ** h['B'] * E
    J = max(J, 1 + max(int(i) for i in o.values()))
    J += (oB + 10 ** h['B'] * mB - J) % modB
    J += modB * ((oB - 1 - J) * pow(modB, -1, 4) % 4)
    if J % 10 != 6:
        return False
    for i in range(1, 11):
        if i != 1:
            _, u, v = rows[(i + J) % 10]
            if not (u * (i + J) + v > i + J):
                return False

    visited = set()

    def lift(base: int, target: int, prime: int, mod: int) -> int:
        """Solve the exponent congruence by lifting one digit at a time."""
        n, period = 0, 1
        value, step = 1, base
        m = prime
        while m <= mod:
            for _ in range(prime):
                if (value - target) % m == 0:
                    break
                value = value * step % mod
                n += period
            if (value - target) % m:
                raise ArithmeticError('failed exponent lift')
            while step % m != 1:
                for j in range(2, prime + 1):
                    if pow(step, j, m) == 1:
                        period *= j
                        step = pow(step, j, mod)
                        break
                else:
                    raise ArithmeticError()
            m *= prime
        n += period * 100
        if (pow(base, n, mod) - target) % mod:
            raise ArithmeticError('wrong exponent')
        return n

    prime = next(
        p
        for p in (3, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)
        if all(u.numerator % p and u.denominator % p for _, u, _ in rows.values())
    )

    def trace(X: int, base: int | None = None) -> bool:
        i = {0: 'H', res_A: 'A', res_B: 'B'}[X % 5]
        if not (i != 'A' or res_A == X % 25):
            return False
        scale = 2 ** (a + U * X)
        mu = unit(-C * pow(V, X - r, E) * pow(scale, -1, E))
        mu += 2 * E * (1 + J // scale)
        power = prime**3
        mu += 2 * E * ((power - mu) * pow(2 * E, -1, power * prime) % (power * prime))
        y = C + scale * mu
        if not (y > J + 1):
            return False
        if i == 'H':
            n = out = X // 5
            depth = 0
        else:
            n, rem = divmod(U * X + delta[i], b[i])
            n += bool(rem)
            depth = (-rem) % b[i]
            out = X + c[i] + L[i] * (n - 1)
        seq = ['N'] * (K if i == 'A' else K - 1) + ['enter' + i] + ['N'] * N
        seq += ([i] + ['N'] * N) * (n - 1) + [i] + ['N'] * (N - depth)
        halt = i == 'A' and depth == 0
        if i == 'H':
            seq += ['T'] + ['N'] * (N - K + 1)
            start = K
        elif not halt:
            if not ((j[i] - 1) * k < depth < j[i] * k):
                return False
            seq += (['G'] + ['N'] * k) * (j[i] - 1)
            seq += ['G'] + ['N'] * (depth - (j[i] - 1) * k)
            start = j[i] * k - depth
        if not halt:
            seq += (['T'] + ['N'] * N) * (a + U * out - start)
        if base == 5:
            # Enter directly inside B, using the residues of the power.
            x = U * X + delta['B']
            m = 2 ** (x + 1)
            n = lift(5, oB - J + 2**x, 2, m)
            v = pow(5, n, m)
            v += m * ((pow(5, n, modB) - v) * pow(m, -1, modB) % modB)
            y = J + v
            if (v - pow(5, n, m * modB)) % (m * modB) != 0:
                return False
            seq = seq[seq.index('B') :]
        if base == 2:
            # Start at the exact H exit for the result X.
            v = h['H'] + s * U * X
            m = 5**v * E
            target = int(o['H']) - J - 10**v * C * pow(V, X - r, E)
            n = lift(2, target, 5, m)
            y = J + pow(2, n, 2 * m)
            seq = (
                ['T']
                + ['N'] * (N - K + 1)
                + (['T'] + ['N'] * N) * (a + U * X - K)
                + seq
            )
        for name in seq:
            visited.add(y % 10)
            actual, u, v = rows[y % 10]
            if actual != name:
                return False
            den = lcm(u.denominator, v.denominator)
            new, rem = divmod(int(den * u) * y + int(den * v), den)
            if not (rem == 0 and new > y):
                return False
            y = new
        visited.add(y % 10)
        if base is None:
            value = y - (o['A'] if halt else C)
            if value % power or value % (power * prime) == 0:
                return False
        if halt:
            if (y - J) % 10 != 1:
                return False
        else:
            mu, rem = divmod(y - C, 2 ** (a + U * out))
            if not (
                not rem
                and mu % 2
                and mu % 5
                and (y - C + C * pow(V, out - r, E)) % E == 0
            ):
                return False
        return True

    for x in examples:
        check(f'10 table, trace and output valuation for X={x}', trace(x))
    check('10 table, all residues visited', visited == set(range(10)))
    for base in (2, 5):
        check(f'10 table, entry on powers of {base}', trace(1, base))
    return True


def check_reset10(check: Callable[[str, bool], bool]) -> None:
    """Check local arithmetic and the scalar model."""
    check('10 word, jumps, switches and 37631 rotations', _word())
    check('10 word, exact counts on ordinary and exceptional edges', _counts())
    check('10 table, coefficients, translation and center residues', _table(check))
