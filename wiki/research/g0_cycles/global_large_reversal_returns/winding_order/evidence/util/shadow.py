"""Exact seed prefixes, shadow and carry laws, and literal control cycles.

The unbounded assertions are proved on the claim pages. These checks retain
their parameterized first tests and finite counterexamples without assuming
closure of any unbounded seed orbit.
"""

from fractions import Fraction
from math import gcd


def must(condition, message):
    if not condition:
        raise ArithmeticError(message)


def v2(value):
    must(value != 0, 'nonzero valuation')
    return (value & -value).bit_length() - 1


def first(d, seed):
    value = d - 3 * seed
    must(value > 0 and seed > 0 and seed % 2, 'positive odd crossing seed')
    return value >> v2(value)


def shadow(d, o, seed, expected):
    B = 1 << o
    r, remainder = divmod(B - 1, d)
    must(remainder == 0 and r % 2, 'height divisor and odd scale')
    must(
        all(pow(2, k, d) != 1 for k in range(1, o) if o % k == 0),
        'specified multiplicative order is exact',
    )
    z = r * first(d, seed)
    x, R, A, steps = z, 0, 0, 0
    while True:
        must(z - x == Fraction(B * R, 1 << A), 'exact shadow difference')
        must(A < o, 'common clock below height')
        a, b = v2(3 * z + B - 1), v2(3 * x - 1)
        if a != b:
            must(A + a >= o and min(a, b) == o - A, 'separation clock')
            must((steps, A, a, b) == expected, 'specified boundary witness')
            return
        must(A + a < o, 'common odd prefix cannot cross height')
        R = 3 * R + (1 << A)
        A += a
        steps += 1
        z = (3 * z + B - 1) >> a
        x = (3 * x - 1) >> b


shadow(2147483647, 31, 1926963, (17, 30, 1, 2))
shadow(3512030497, 52, 74001803, (37, 51, 1, 4))

for H in range(3, 102, 2):
    B = 1 << H
    z = 1
    must(first(B - 1, (B - 5) // 3) == 1, 'parameterized seed')
    for j in range(H - 1):
        must(z == 3**j * 2 ** (H - j) - B + 1, 'fixed-shadow family formula')
        must(v2(3 * z + B - 1) == 1, 'initial ones')
        z = (3 * z + B - 1) // 2
    must(
        z == 2 * 3 ** (H - 1) - B + 1 and v2(3 * z + B - 1) == 3,
        'compulsory disagreement in family',
    )

    P = (2 * B * B + 9 * B + 1) // 3
    s = B + 5
    X, Y = (10 * B * B - 1) // 3, 4 * B + 3
    must(3 * P + B - 1 == 2 * B * s and gcd(P, B - 1) == 1, 'local primitive family')
    must(X - B * Y == -P and X % 2 and Y % 2, 'ordinary family lift')
    must((v2(3 * X + 1), v2(3 * Y + 1)) == (2 * H + 1, 1), 'literal local clocks')
    must(
        ((3 * X + 1) >> (2 * H + 1), (3 * Y + 1) // 2) == (5, 6 * B + 5),
        'literal ordinary outputs',
    )
    if H == 3:
        must((X, Y, P, s) == (213, 35, 67, 13), 'required height-three witness')

for H in range(3, 11):
    B = 1 << H
    for z in range(1, 20001, 2):
        q, u = divmod(z, B)
        k, s = divmod(3 * u - 1, B)
        a = v2(3 * z + B - 1)
        zn = (3 * z + B - 1) >> a
        if a < H:
            c = 3 * q + k + 1
            qp = c >> a
            up = ((c % (1 << a)) << (H - a)) + (s >> a)
            must((qp, up) == divmod(zn, B) and v2(s) == a, 'low carry law')
        else:
            must(s == 0 and zn == (3 * q + k + 1) >> (a - H), 'high carry law')
            must(k == (1 if H % 2 else 2), 'high-event residue')
            if a >= H + 1 and H % 2:
                must(q % 2 == 0, 'odd-height high part even')
                m = q // 2
                must(a == H + 1 + v2(3 * m + 1), 'odd-height clock')
                must(zn == (3 * m + 1) >> v2(3 * m + 1), 'odd-height output')
                if a == H + 1:
                    must(m % 2 == 0, 'shifted input can be even')
            elif a >= H + 1:
                must(q % 2 == 1 and a == H + v2(q + 1), 'even-height clock')
                must(zn == 3 * ((q + 1) >> v2(q + 1)), 'even-height output')

must(
    [(z // 32, v2(3 * z + 31), ((3 * z + 31) // 2) // 32) for z in (33, 57)]
    == [(1, 1, 2), (1, 1, 3)],
    'high part not autonomous',
)
for H in range(6, 301):
    B = 1 << H
    must(9 * 3**H < 2 * B * B + 4 * B - 6, 'shadow-window bound')
    must(
        2 * (2 * B) ** 2 + 4 * (2 * B) - 6 - 3 * (2 * B * B + 4 * B - 6)
        == 2 * B * B - 4 * B + 12
        > 0,
        'induction identity',
    )

# The height-three seed closure is deliberately small and complete.
seen = set()
for seed in (1,):
    p = first(7, seed)
    while p not in seen:
        seen.add(p)
        p = (3 * p + 7) >> v2(3 * p + 7)
must(seen == {1, 5, 11}, 'local large event is not seed-reachable')

# Explicit prefixes only; no termination hypothesis is used.
for d, seed, target, expected in [
    (3949, 7, 6372904817, None),
    (8191, 1051, 1477515887, (68, 2, None)),
    (26777, 695, 922191821, (100, 16, 42215)),
]:
    raw = d - 3 * seed
    clock = v2(raw)
    p, steps = raw >> clock, 1
    while p != target:
        must(steps < 1000000, 'finite named witness reached')
        a = v2(3 * p + d)
        p = (3 * p + d) >> a
        clock += a
        steps += 1
    a = v2(3 * p + d)
    out = (3 * p + d) >> a
    if d == 3949:
        must(p > 408 * d * d, 'quadratic ceiling false')
    elif d == 8191:
        must(steps == expected[0] and a == expected[1], 'height-13 prefix')
        must(9 * p > (2 * 8192 - 3) * (8192 - 1), 'actual-modulus size ceiling false')
    else:
        must((steps, a, out) == expected, 'width counterexample prefix')
        must((steps + 1, clock + a) == (101, 166), 'width witness totals')
        must((1 << 15) % d != 1, 'width is not height divisibility')

for multiplier, forcing, start in [
    (3, -1, 5),
    (3, -1, 17),
    (5, 1, 13),
    (5, 1, 17),
    (3, 1, -1),
    (3, 1, -5),
    (3, 1, -17),
    (3, 59, 133),
]:
    x, R, Q = start, 0, 1
    values, word = [], []
    while x not in values:
        must(len(values) < 100, 'bounded literal control')
        values.append(x)
        raw = multiplier * x + forcing
        a = v2(raw)
        word.append(a)
        R = multiplier * R + Q
        Q <<= a
        x = raw >> a
    must(x == start, 'literal control closes')
    must(
        Fraction(forcing * R, Q - multiplier ** len(word)) == start,
        'affine cycle formula including forcing sign',
    )

must(first(11, 1) == first(11, 3) == 1, 'seed independence fails')
must((2 + 3**2) % 17 != 0, 'necessary prime filter not sufficient')

# The order-bound analogue fails for multiplier five on a seed path.
p = (7 - 5) // 2
for e in (2, 1, 1, 1, 2, 1, 5):
    must(v2(5 * p + 7) == e, 'multiplier-five seed clock')
    p = (5 * p + 7) >> e
must(
    p == 41 and 5 * p > 7 and pow(2, 3, 7) == 1,
    'large multiplier-five exit above the order',
)
