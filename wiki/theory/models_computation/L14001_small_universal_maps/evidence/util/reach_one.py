"""Check the reset at 18 with the compact program.

Test congruences, address decisions and small lookups exactly. In each
prime field vary the offset at C and the marker independently. The
normalized identities are affine in each variable separately.
"""

from __future__ import annotations

from collections.abc import Callable

from . import short_program as source


def params(mod: int) -> dict[str, int]:
    """Lift N before divisions so every result is correct modulo mod."""
    lift = mod * 8 * 31**3
    gamma = pow(81, 28_831, mod)
    R = pow(81, 28_831 * source.C, lift) * pow(5, source.M, lift) % lift
    N = 11 * 5**source.DELTA * R % lift
    eta, rem = divmod(3 * N - 109, 8 * 31**3)
    if rem:
        raise ArithmeticError('inexact division in the transfer parameters')
    delta, rem = divmod(3 * N - 16, 31)
    if rem:
        raise ArithmeticError('inexact division in the transfer parameters')
    alpha = 11**2 * 5**source.DELTA * eta
    beta, W = 31**3 * eta, 31**2 * N * eta
    stride = 256 * gamma * alpha  # I in the proof
    g, k = 5 * delta, 5 * delta + 1093
    a, b = k + 16 * gamma, k - 1083 + 35 * N
    A, L = 5 * gamma, k + 4
    hH, hJ = 1 + 1100 * alpha - 2 * (A - 1100), 1 + 2 * beta
    hD = 1 + stride - 2 * L + alpha * (a - L - 25)
    values = {
        'gamma': gamma,
        'R': R,
        'N': N,
        'alpha': alpha,
        'beta': beta,
        'W': W,
        'I': stride,
        'g': g,
        'k': k,
        'a': a,
        'b': b,
        'A': A,
        'L': L,
        'hH': hH,
        'hJ': hJ,
        'hD': hD,
    }
    return {key: value % mod for key, value in values.items()}


def _selectors() -> bool:
    p = params(96)
    if p['N'] != 39:
        return False
    if not (p['gamma'] % 6 == 3 and p['I'] % 2 == 0):
        return False
    if [p[k] % 6 for k in ('g', 'k', 'a', 'b')] != [1, 2, 2, 2]:
        return False
    if (p['hH'] % 2, p['hJ'] % 2, p['hD'] % 2) != (1, 1, 0):
        return False
    # e/16 == -1 mod 2^26. The CRT fixes the exact 2-adic order to 25.
    mod = 2**26
    c = (-(1 + 2**25) * pow(9, -params(mod)['L'], mod)) % mod
    if (-1 - pow(9, params(mod)['L'], mod) * c) % mod != 2**25:
        return False
    if c % 2 != 1:
        return False

    # H, J, E, U use the large powers of 18 modulo 18. D-C is an
    # odd multiple of 9 after division by 2^25 and the odd marker.
    def two(n: int) -> int:
        return pow(2, n % 6 + 6, 18)

    o = {
        'H': 3,
        'J': 16,
        'C': 15,
        'D': (15 + 9) % 18,
        'E': -16 * two(p['k']) % 18,
        'U': 16 * two(p['k']) % 18,
    }
    if o != {'H': 3, 'J': 16, 'C': 15, 'D': 6, 'E': 8, 'U': 10}:
        return False
    if [(o[s] + 9) % 18 for s in 'HJD'] != [12, 7, 15]:
        return False
    if [(o['C'] + two(x + 1)) % 18 for x in (0, 3, 2, 4, 1)] != [17, 13, 5, 11, 1]:
        return False
    if (o['U'] + 3 * two(p['b'])) % 18 != 4:
        return False
    for x in (0, 3):
        for t in (0, 1):
            if (o['E'] + 3 * two(p['a'] + x) * 161**t) % 18 != (
                2 if (x + t) % 2 == 0 else 14
            ):
                return False
    if not (161 % 9 == 8 and (25 * p['gamma'] + p['I'] + 1) % 2 == 0):
        return False
    return True


def value(a: int, b: int, i: int, j: int, mod: int) -> int:
    """Working value upon exhausting the supply of gamma."""
    d = source.M + i
    v = j or d
    return (
        pow(11, a, mod) * pow(31, b, mod) * pow(16, d - v, mod) * pow(5, v + 1, mod)
    ) % mod


def _addresses() -> bool:
    """Check the request, depth and next value at every occupied address."""
    prime = 1_000_000_007
    p = params(prime)
    outcomes = set()
    for i, name in source.PLACED.items():
        j = source.C % (source.M + i)
        op, parity, yes, no = source.PROGRAM[name]
        if op == 'H':
            if not (i == source.STOP and j == 0):
                return False
            if not all(value(180 * n - 12, 3, i, j, 6) == 1 for n in (1, 2)):
                return False
            continue
        if j <= 0:
            return False
        for failed in range(1 + bool(no)):
            if failed:
                a, b = (0, 11) if op == 'A' else (11, 0)
            else:
                a, b = 2 + parity, 3
            if a % 2 != parity:
                return False
            V = value(a, b, i, j, 6 * 1705)
            if (2 if op == 'A' else 4) != V % 6:
                return False
            depth = ((0 if op == 'A' else 1100) - V) % 1705
            if depth != {'A': (0, 1085), 'B': (1100, 0)}[op][failed]:
                return False
            outcomes.add((op, failed))
            dest = j + (source.DELTA if depth else 0)
            if source.PLACED[dest] != (no if failed else yes):
                return False
            # Compare the rate and halving calculation against the next
            # encoded value without expanding 16^(M+i-j) or R.
            V = value(a, b, i, j, prime)
            rate = p['beta' if depth else 'alpha']
            out = V * p['W'] * pow(rate, -1, prime)
            out *= pow(16, j - source.M - i, prime)
            a, b = (a + 1, b - 1) if depth else (a - 1, b + 2)
            if min(a, b) < 0:
                return False
            want = 5 * p['R'] * 11**a * 31**b * pow(5, dest, prime)
            if (out - want) % prime != 0:
                return False
    return len(outcomes) == 4


def _lookup(gamma: int, max_length: int, max_count: int) -> bool:
    """Run short supply examples, storing Y/alpha to keep integers small."""
    if gamma % 30 != 81 % 30:
        return False
    for length in range(1, max_length + 1):
        for count in range(1, min(3 * length, max_count) + 1):
            data = 11**2 * 31**3
            V = data * 5 ** (length + 1) * gamma**count
            reload = True
            marker = 0
            for remaining in range(count - 1, -1, -1):
                while True:
                    x, y = (V - 5 * gamma, 16 * gamma) if reload else (V, 0)
                    if x % 2 != marker:
                        return False
                    turns = (x - 1) // (25 * gamma) + 1
                    marker = (marker + turns) % 2
                    x -= turns * 25 * gamma
                    if x % 2 != marker:
                        return False
                    y += turns * 80 * gamma
                    if 5 * y != 16 * (V - x):
                        return False
                    if x == 0:
                        if y % (256 * gamma) != 0:
                            return False
                        V = 25 * (y // (256 * gamma))
                        reload = V % 2 == 1
                        break
                    if not (x == -5 * gamma and reload):
                        return False
                    V = y - 16 * gamma
                    if (V + marker) % 2 != 1:
                        return False
                if (V % 3 == 0) != (remaining > 0):
                    return False
            v = count % length or length
            if data * 16 ** (length - v) * 5 ** (v + 1) != V:
                return False
    return True


def _field(prime: int) -> bool:
    p = params(prime)
    if (31 * p['W'] - p['N'] * p['beta']) % prime != 0:
        return False
    if (11 * p['W'] - p['R'] * 31**2 * p['alpha']) % prime != 0:
        return False
    if (p['g'] * (p['beta'] + 2) - 15 * (p['W'] + 2)) % prime != 0:
        return False
    p = params(prime - 1)
    gamma, stride, g, k, A, L = (p[s] for s in ('gamma', 'I', 'g', 'k', 'A', 'L'))
    a, b, alpha, beta, W = (p[s] for s in ('a', 'b', 'alpha', 'beta', 'W'))
    h, j, d = (p[s] for s in ('hH', 'hJ', 'hD'))
    scale = {
        'H': (0, h),
        'J': (0, j),
        'D': (0, d),
        'C': (1, 0),
        'E': (a, 1),
        'U': (b, 1),
    }

    # Raw slope exponents from the definition. The two right columns
    # independently specify the desired change of the working counters.
    table = {
        2: ('E', 'D', -a, d - 1, 0, 0),
        3: ('H', 'H', -25 * gamma, 80 * gamma * alpha, -25 * gamma, 80 * gamma * alpha),
        4: ('U', 'D', -b, d - 1, 0, 0),
        5: ('C', 'J', -1, j, 0, 0),
        6: ('D', 'D', -2, alpha, -2, alpha),
        7: ('J', 'E', a, 1 - j, 0, 0),
        8: ('E', 'E', 1, -alpha, 1, -alpha),
        10: ('U', 'U', 1, -beta, 1, -beta),
        11: ('C', 'J', -1101, j + 1100 * W, -1100, 1100 * W),
        12: ('H', 'C', 1, -h, 0, 0),
        13: ('C', 'H', -1 - A, h + 16 * gamma * alpha, -A, 16 * gamma * alpha),
        14: ('E', 'H', -a - A, h - 1 + 16 * gamma * alpha, -A, 16 * gamma * alpha),
        15: ('C', 'C', 25, -stride, 25, -stride),
        16: ('J', 'J', -1705, 1705 * W, -1705, 1705 * W),
        17: ('C', 'H', -1, h, 0, 0),
    }
    if set(table) != set(range(2, 18)) - {9}:
        return False

    def power(x: int, n: int) -> int:
        return pow(x, n, prime)

    B = 16 * (power(18, g) - power(18, 15))
    H = 3 - power(18, g + 2)
    e = power(18, A - 1100) * H + 16 * (power(18, g - 15) - 1)
    if power(161, 2) == power(161, 4):
        return False

    def transfers(C: int, P: int) -> bool:
        quotient = (e * power(16, -1) - power(9, L) * C) * power(2, -25)
        D = C + power(3, stride - 2 * L) * quotient * power(161, -stride)
        off = {
            'C': C,
            'D': D,
            'H': H,
            'J': 16 * (1 - power(18, g)),
            'E': power(2, k) * e,
            'U': 16 * power(2, k) * (1 - power(18, 15)),
        }

        def encode(s: str, x: int, y: int, t: int) -> int:
            i, j0 = scale[s]
            return (off[s] + power(2, i + x) * power(3, j0 + y) * power(161, t)) % prime

        def row(r: int, z: int) -> int:
            if r == 9:
                return power(2, k) * (z + power(18, 1085) * B) % prime
            s, dest, u, v, _, _ = table[r]
            marker = stride if r == 15 else P + (r == 3)
            slope = power(2, P + u) * power(3, 2 * P + v) * power(161, marker)
            return (slope * (z - off[s]) + power(18, P) * off[dest]) % prime

        for t in (0, 1):
            for r, (s, dest, _, _, dx, dy) in table.items():
                out = row(r, encode(s, 0, 0, t)) * power(18, -P) % prime
                if out != encode(
                    dest, dx, dy, t + (stride if r == 15 else P + (r == 3))
                ):
                    return False
            out = row(15, encode('D', 0, 0, t)) * power(18, L - P) % prime
            if out != encode('E', L + 25 - a, alpha * (a - L - 25), t + stride):
                return False
            over = power(18, A) * encode('H', -A, 16 * gamma * alpha, t)
            if row(9, over) * power(18, -1100) % prime != encode(
                'E', k - 1100 - a, alpha * (a + 1100 - k), t
            ):
                return False
            for depth, turns in ((1085, 1085), (1100, 1085 + g)):
                over = power(18, depth) * encode('J', -depth, W * depth, t)
                if row(9, over) * power(18, -turns) % prime != encode(
                    'U', k - b - turns, beta * (b + turns - k), t
                ):
                    return False
        return True

    return all(transfers(c, p0) for c in (0, 1) for p0 in (2, 4))


def check_reach_one(check: Callable[[str, bool], bool]) -> None:
    """Check both uses of row 15 and all three returns through row 9."""
    modulus = 31**3
    check(
        '18 reset, clock and program congruences for both versions',
        pow(81, 28_831, modulus) == 81
        and all(
            11 * pow(81, c, modulus) * pow(5, exponent, modulus) % modulus == 19_897
            for c, exponent in ((4258, 13), (source.C, source.M + source.DELTA))
        ),
    )
    check('18 reset, residue selectors including stop', _selectors())
    check('18 reset, short lookups across three blocks', _lookup(81, 8, 24))
    check('18 reset, short lookups with the full clock', _lookup(81**28_831, 2, 2))
    check('18 reset, all 3,968 address decisions', _addresses())
    for prime in (1_000_000_007, 998_244_353):
        check(f'18 reset, rates and shared rows modulo {prime}', _field(prime))
