"""Small exact examples for the base-four program and modulus-12 table.

The word uses the original floors. The table uses reduced strides.
Power entries are tested on positive representatives of the required
congruences, so the large powers themselves need never be formed.
"""

from __future__ import annotations

from collections.abc import Callable
from fractions import Fraction as F
from itertools import groupby
from math import lcm


def _word() -> bool:
    """Check the base-four rotation and both switches on a short grid."""
    width = 24
    P, Q, R = 3, 5, 5
    K = width * P * Q
    m = K * R
    ka, kb = width * Q, width * P
    D = kb + 2 * K
    L = 4**m - 1
    M = 2 * L
    boost = 4**D
    h = L // (4**K - 1)
    ca, cb = [2 * h * 4 ** (k - 1) + (L - h) // 2 for k in (ka, kb)]
    U = 448
    ba, bb = U * M // 224, U * M * 15

    def rotate(word: int, count: int) -> int:
        count %= m
        return (word >> (2 * count)) | ((word << (2 * (m - count))) & L)

    def slot_one(word: int) -> int:
        marked = word + 2 * h
        return (marked + L * (marked % 4)) // 4

    def step(x: int) -> int:
        digit = x % 4
        if digit % 2 == 0:
            return (x + digit * L) // 4
        if digit == 1:
            if x % 16 != 1:
                raise ArithmeticError('illegal A digit')
            floor = 224 * x // M
            if (224 * x % M) * 1000 >= 95 * M:
                raise ArithmeticError('ordinary A fraction')
            depth = ba * (floor + 1) - U * x - delta_a
            if not (0 < depth < ba and depth % 2 == 0):
                raise ArithmeticError('A depth')
            return x + ca + M * floor
        floor = x // (15 * M)
        depth = bb * (floor + 1) - U * x - 1
        if not (0 < depth < bb and depth % 2):
            raise ArithmeticError('B depth')
        return x + cb + M * (boost - 15) * floor

    def run(src: str, n: int) -> bool:
        grid = ['N'] * (P * Q * R)
        grid[0] = src
        target = D // width
        if src == 'B':
            grid[target] = 'S'
        grid[target + 3] = 'A'
        grid[target + 10] = 'B'
        word = 0
        for i, symbol in enumerate(grid):
            block = {'A': 2, 'B': 10, 'S': 10, 'N': 0}[symbol]
            if grid[(i + 1) % len(grid)] == 'S':
                block += int('2022', 4) * 4 ** (width - 4)
            word += block * 4 ** (width * i)
        x = M * n + slot_one(word)
        if src == 'A' and n % 2 == 0:
            times, out = ka, 225 * n // 4**ka
        elif src == 'A':
            times, out = kb, boost * (n // 15) // 4**kb
        elif n % 15 == 0:
            times, out = D + kb, boost * (n // 225) // 4**kb
        else:
            times, out = D + ka, 15 * n // 4**ka
        for i in range(times):
            if i == 0 or (src == 'B' and i == D):
                if not (x % 2):
                    return False
                x = step(x)
            if x % 2 != 0:
                return False
            x = step(x)
        return x == M * out + slot_one(rotate(word, times))

    word = int('02', 4) * 4 ** (m - 2) + int('0202', 4)
    q0 = rotate(word + 2 * h * 4**width, 1)
    if q0 % 64 != 8:
        return False
    xh = step(M + q0)
    if not (xh == L + q0 // 4 and xh % 16 == 1):
        return False
    if 224 * xh // M != 126:
        return False
    if not (875 * M <= 1000 * (224 * xh % M) < 876 * M):
        return False
    delta_a = 127 * ba - U * xh
    if not (0 < delta_a < ba and delta_a % 2 == 0):
        return False
    return all(
        run('A', 4 ** (ka + 3) * 15**i)
        and run('A', 15**i)
        and run('B', 4 ** (ka + 3) * 225 * 15**i)
        and run('B', 4 ** (ka + 2 * i))
        for i in range(1, 11)
    )


def _table(*, sign: int = 1, cycle: bool = False) -> bool:
    """Trace a small table, with optional column exchange or cycle through 1."""
    U, k, a, N, L = (2, 23, 31, 55, 3) if cycle else (2, 15, 23, 45, 3)
    s = 2 * k + 2
    b = {'A': 10, 'B': 8}
    delta = {'A': 6, 'B': 1}
    # A: 2*1+6=8, 2*17+6=40 exactly. B: 2*3+1=7.
    w = {'A': 0, 'B': 1}
    K = {'A': 2, 'B': 2}
    c = {'A': 2, 'B': 2}
    W = {i: s * (b[i] + U * K[i]) for i in b}
    h = {i: s * (a - k + U * c[i] - delta[i] - U * K[i]) + w[i] for i in b}
    h['H'] = s * (a - k + 1) - 2 * (k - 1)
    if min(h.values()) < 2:
        return False
    D = 2 ** (2 * k + 4)
    V = 1 + 2 ** (2 * k)
    normalizer = 1 + 3 * D
    d = F(12, normalizer)
    precision = 6
    p3 = 3 ** (4 * U + 1)

    def crt(x: int, y: int, scale: int = 1, mod3: int = 3) -> int:
        # Residues x modulo D and y modulo mod3, divisible by scale
        m = x * pow(scale, -1, D) % D
        return scale * (
            m + D * ((y * pow(scale, -1, mod3) - m) * pow(D, -1, mod3) % mod3)
        )

    P = {'A': 5, 'B': 1}
    big = 5 * normalizer ** (N + k + 1)

    def slope(u: int, v: int, f2: int, f3: int) -> F:
        unit = crt(f2 * pow(3, -u, D), f3 * pow(2, -v, 3), big)
        return F(3) ** u * F(2) ** v * unit

    if sign == 1:
        m = pow(normalizer * pow(4, -1, p3), k - 1, p3)
        residue = (3 * m if cycle else 0) - 1 - 3 ** (4 * U)
        pT = m * 2**s * pow(residue, -1, p3) % p3
        S = F(3, 2**s) * crt(pow(3, -1, D), pT, big, p3)
    else:
        S = slope(1, -s, 1, -1)
    G = {i: F(3**k * P[i], 2 ** w[i]) for i in b}
    R = {'H': 1 + (d ** (1 - k) - 1) / S, 'A': 1 / G['A'], 'B': 1 / G['B']}
    away = lcm(*(t.denominator for t in R.values()))
    while away % 3 == 0:
        away //= 3
    while away % 2 == 0:
        away //= 2
    q = 1
    c2 = -1 if sign == 1 else -pow(3, a - k + U * q, D) * pow(V, -q - 7, D)
    C = 3**k * crt(c2, sign, away * big, p3)
    if sign == -1:
        for j in (1, 2, 3):
            X = q + 2 * L * 4 ** (16 * j)
            if (pow(3, a + U * X, D) + C * pow(V, X + 7, D)) % D != 0:
                return False
    o = {i: r * C for i, r in R.items()}
    if any(v.denominator != 1 for v in o.values()):
        return False
    if [(i, v % 4, sign * v % 3) for i, v in o.items()] != [
        ('H', 1, 2),
        ('A', 3, 2),
        ('B', 2, 2),
    ]:
        return False

    rows = {}

    def put(p: int, r: int, name: str, u: F, v: F | int = 0, pad: bool = False) -> None:
        if pad:
            u, v = u * d**N, v * d**N
        z = next(j for j in range(12) if j % 4 == p and j % 3 == (sign * r) % 3)
        if (
            z in rows
            or u <= 1
            or (12 * u).denominator != 1
            or (z * u + v).denominator != 1
        ):
            raise ArithmeticError(f'invalid modulus-12 rule for {name} at {z}')
        rows[z] = name, u, v

    put(0, 0, 'N', 1 / d)
    put(1, 0, 'T', S, C * (1 - S), True)
    for i, p in [('A', 3), ('B', 2), ('H', 1)]:
        if i == 'H':
            u = slope(-4 * U, s * U, pow(V, -3, D), 1)
        else:
            put(0, 1 if i == 'A' else 2, 'help' + i, G[i])
            u = slope(-b[i], W[i], pow(V, K[i], D), 1)
        put(p, 2, i, u, (1 - u) * o[i], True)
    for p, r, i, offset, f2, f3 in [
        (3, 1, 'H', 0, pow(3, 1 - k, D), -1),
        (1, 1, 'H', U * 2 * L, pow(V, 2 * L, D) * pow(3, 1 - k, D), -1),
        (
            2,
            0,
            'A',
            delta['A'],
            pow(V, c['A'] - K['A'], D) * pow(3**k * P['A'], -1, D),
            -1,
        ),
        (
            2,
            1,
            'B',
            delta['B'],
            pow(V, c['B'] - K['B'], D) * pow(3**k * P['B'], -1, D),
            1,
        ),
    ]:
        Q = d ** (-k) * (G['A'] / d if i == 'A' else 1)
        t = slope(offset - a, h[i], f2, f3)
        put(p, r, 'enter' + i, t / Q, o[i] - t * C, True)
    if set(rows) != set(range(12)) - {3}:
        return False
    J = max([1] + [int(abs(v) / (u - 1)) + 1 for _, u, v in rows.values()])
    if sign == 1:
        oH = int(o['H'])
        if (oH - residue) % p3 != 0:
            return False
        m3 = 3**precision * p3
        if cycle:
            Q0 = d ** (1 - k)
            Q0C = Q0 * C
            J = max(J, oH + 1)
            J += (Q0C.numerator * pow(Q0C.denominator, -1, m3) - 1 - J) % m3
            exit2 = 2 ** (h['H'] + s * U * 17)
            want = oH - 1 - exit2 * C * pow(3, 1 - k, D) * pow(V, 17 + 7, D)
            J += m3 * ((want - J) * pow(m3, -1, exit2 * D) % (exit2 * D))
            if J % 64 != 4:
                return False
        else:
            J += (-1 - J) % m3
            J += m3 * ((oH - 3 - J) * pow(m3, -1, 2**precision) % 2**precision)
    else:
        J += (2 - J) % 12
    reset = 7 if cycle else 1
    if (reset + J) % 12 != 3:
        return False
    for z in range(1, 13):
        if z == reset:
            continue
        _, u, v = rows[(z + J) % 12]
        if not ((u * (z + J) + v).denominator == 1 and u * (z + J) + v > z + J):
            return False

    visited: set[int] = set()

    # A string of m normalizations is legal exactly when 12**m divides y.
    # The numerator is prime to 12. Evaluate the whole string in one step.
    def follow(y: int, seq: list[str]) -> int:
        for want, group in groupby(seq):
            count = sum(1 for _ in group)
            if want == 'N':
                if rows[0] != ('N', 1 / d, 0):
                    raise ArithmeticError('normalization rule')
                part, r = divmod(y, 12**count)
                if r:
                    raise ArithmeticError('missing normalization factor')
                visited.add(0)
                y = part * normalizer**count
                continue
            for _ in range(count):
                visited.add(y % 12)
                name, u, v = rows[y % 12]
                if name != want:
                    raise ArithmeticError(f'expected {want}, got {name}')
                den = lcm(u.denominator, v.denominator)
                new, r = divmod(int(den * u) * y + int(den * v), den)
                if r or new <= y:
                    raise ArithmeticError('nonintegral or nonincreasing step')
                y = new
        return y

    def invariant(y: int, out: int) -> bool:
        new_mu, r = divmod(y - C, 3 ** (a + U * out))
        return (
            not r
            and new_mu > 0
            and (3 ** (a + U * out) * new_mu + C * pow(V, out + 7, D)) % D == 0
            and new_mu % 3 == (-sign) % 3
        )

    prime = next(
        p
        for p in (7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)
        if all(u.numerator % p and u.denominator % p for _, u, _ in rows.values())
    )

    def trace(X: int, entry: int | None = None) -> bool:
        scale = 3 ** (a + U * X)
        mu = crt(-C * pow(V, X + 7, D) * pow(3, -(a + U * X), D), -sign)
        mu += 3 * D * (1 + J // scale)
        power = prime**3
        mu += 3 * D * ((power - mu) * pow(3 * D, -1, power * prime) % (power * prime))
        y = C + scale * mu
        if y - J <= 1:
            return False
        i = 'H' if X % 2 == 0 else ('A' if X % 4 == 1 else 'B')
        if i == 'H':
            out = (X + (X % 4) * L) // 4
            n = out
            depth = 0
        else:
            n, rem = divmod(U * X + delta[i], b[i])
            n += bool(rem)
            depth = (-rem) % b[i]
            out = X + c[i] + K[i] * (n - 1)
        seq = ['N'] * k + (['helpA', 'N'] if i == 'A' else [])
        seq += ['enter' + i] + ['N'] * N
        seq += ([i] + ['N'] * N) * (n - 1) + [i] + ['N'] * (N - depth)
        if i == 'H':
            seq += ['T'] + ['N'] * (N - k + 1)
        elif depth:
            seq += ['help' + i] + ['N'] * depth
        stop = i == 'A' and depth == 0
        if not stop:
            seq += (['T'] + ['N'] * N) * (a - k + U * out + depth)
        if entry is not None:
            y = entry
            if i == 'A':
                seq = seq[seq.index('enterA') :]
            elif cycle and X % 4 == 0:
                seq = seq[k - 1 :]
            else:
                return False
        y = follow(y, seq)
        if entry is None:
            value = y - (o['A'] if stop else C)
            if value % power or value % (power * prime) == 0:
                return False
        if stop:
            if (y - J) % 12 != reset:
                return False
            visited.add(3)
            return True
        return invariant(y, out)

    def lift(base: int, target: int, p: int, mod: int) -> int:
        # Lift the required exponent one digit at a time.
        n = 0 if cycle else base % 2
        period = 2
        value = base**n
        step = base**period
        m = p
        while m <= mod:
            for _ in range(p):
                if (value - target) % m == 0:
                    break
                n += period
                value = value * step % mod
            if (value - target) % m:
                raise ArithmeticError('failed exponent lift')
            if step % m != 1:
                period *= p
                step = pow(step, p, mod)
            m *= p
        n += period * 100
        if (pow(base, n, mod) - target) % mod:
            raise ArithmeticError('wrong exponent')
        return n

    def check_powers(base: int, X: int) -> bool:
        # Use a positive representative matching the huge power input
        # to all the precisions used by the entry proof.
        if base % 2:
            e = int(base % 3 == 0)
            v = h['H'] + s * U * (X - e)
            m2 = -C * pow(3, 1 - k, D) * pow(V, X + 7 + 3 * e, D) % D
            mod = 2**v * D
            n = lift(base, oH - J + 2**v * m2, 2, mod)
            value = pow(base, n, mod)
            value += mod * ((pow(base, n, p3) - value) * pow(mod, -1, p3) % p3)
            if not (
                value % mod == pow(base, n, mod) and value % p3 == pow(base, n, p3)
            ):
                return False
            y = J + value + mod * p3 * (1 + oH)
            seq = (['H'] + ['N'] * N) * e + ['T'] + ['N'] * (N - k + 1)
            seq += (['T'] + ['N'] * N) * (a - k + U * X)
            return invariant(follow(y, seq), X)
        else:
            Q = Q0 if cycle else G['A'] * d ** (-k - 1)
            x0 = 4 * X if cycle else X
            x = a + U * x0
            mod = 3 ** (x + 2 - k if cycle else x)
            low = 64 if cycle else 4
            target = Q * (C - 3**x) - J
            n = lift(base, target.numerator * pow(target.denominator, -1, mod), 3, mod)
            value = pow(base, n, mod)
            value += mod * (-value * pow(mod, -1, low) % low)
            if not (
                value % mod == pow(base, n, mod) and value % low == pow(base, n, low)
            ):
                return False
            return trace(x0, J + value + low * mod * (1 + int(Q * C)))

    for x in (4, 2, 1, 3, 17, 33, 7):
        if not trace(x):
            return False
    if visited != set(range(12)):
        return False
    if sign == -1:
        return True
    if cycle:
        exit_seq = ['T'] + ['N'] * (N - k + 1) + (['T'] + ['N'] * N) * (a - k + U * 17)
        y = follow(J + 1, exit_seq)
        if not invariant(y, 17):
            return False
        z = follow(y, ['N'] * k + ['helpA', 'N'])
        if not trace(17, z):
            return False
    bases = (2, 3, 5, 7, 9, 10, 13, 80) if cycle else (2, 3, 10, 80)
    return all(check_powers(base, x) for base in bases for x in (1, 17))


def check_reset12(check: Callable[[str, bool], bool]) -> None:
    """Evaluate all three versions of the table."""
    check('12 word, rotations, switches, subtraction depths and halt', _word())
    check('12 table, all cells, output marker and exact-power entries', _table())
    check('12 table, exchanged columns and translated powers', _table(sign=-1))
    check('12 table, finite list of bases and cycle through 1', _table(cycle=True))
