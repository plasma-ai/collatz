"""Exact torus spans after retaining the original residue class."""

from util.common import need
from fractions import Fraction as F
from itertools import product

P, Q, D = (243, 128, 115)
A, B, K = (79, 62, 131)
need(
    Q * B % D == 1 and (B * P - 1) // D == K, 'Q * B % D == 1 and (B * P - 1) // D == K'
)


def span(coeff):
    d = len(coeff) - 1
    modulus = D * P ** (d + 1)
    source = sum((h * Q ** (d - j) * P**j for j, h in enumerate(coeff)))
    length = abs(source)
    if length >= modulus:
        return (F(1), source)
    starts = [0]
    for l, h in enumerate(coeff):
        c = D * K * h * P**d + D * sum(
            (coeff[j] * Q ** (l - j - 1) * P ** (d - l + j) for j in range(l))
        )
        starts += [(s + c) % modulus for s in starts]
    starts.sort()
    gap = max(
        [v - u for u, v in zip(starts, starts[1:])] + [modulus + starts[0] - starts[-1]]
    )
    return (F(min(modulus, modulus - gap + length), modulus), source)


def reduce_leading(coeff):
    h = list(coeff)
    shifts = 0
    while h[0] % P == 0:
        q = h[0] // P
        h = h[1:] or [0]
        h[0] += Q * q
        shifts += 1
        need(any(h) and shifts < 100, 'any(h) and shifts < 100')
    return (h, shifts)


def canonical(source, d):
    coeff = []
    rem = source
    for j in range(d):
        h = rem * pow(Q, -(d - j), P) % P
        coeff.append(h)
        rem = (rem - h * Q ** (d - j)) // P
    coeff.append(rem)
    need(
        sum((h * Q ** (d - j) * P**j for j, h in enumerate(coeff))) == source,
        'sum((h * Q ** (d - j) * P ** j for j, h in enumerate(coeff))) == source',
    )
    return coeff


def run():
    count = 0
    best = F(1)
    best_coeff = None
    reduction_checks = 0
    domains = [list(h) for h in product(range(-3, 4), repeat=4) if any(h)]
    domains += [[k] for k in range(1, 244)]
    domains += [canonical(a, d) for d in (1, 2, 3) for a in range(1, 1001)]
    domains += [[P, -Q], [P, -P - Q, Q], [P**2, 0], [0, P * D, 0]]
    for h in domains:
        width, source = span(h)
        if source == 0:
            need(width == 0, 'width == 0')
            continue
        need(width > F(1, P), 'width > F(1, P)')
        reduced, shifts = reduce_leading(h)
        if shifts:
            need(span(reduced)[0] == width, 'span(reduced)[0] == width')
            reduction_checks += 1
        if width < best:
            best, best_coeff = (width, h)
        count += 1
    witnesses = []
    for coeff in ([1], [115], [128], [243], [243, 1, -128], [0, 243 * 115, 0]):
        h, shifts = reduce_leading(coeff)
        d = len(h) - 1
        source = sum((F(x) * F(P, Q) ** j for j, x in enumerate(h)))
        delta = F(K * h[0], P) % 1
        separation = min(delta, 1 - delta)
        late = d + 1
        while True:
            epsilon = (
                sum((F(x) * F(Q, P) ** (late - j - 1) for j, x in enumerate(h))) / P**2
            )
            if 0 < abs(epsilon) < min(separation / 4, F(1, 8)):
                break
            late += 1
        points = sorted((F(x) % 1 for x in (0, delta, epsilon, delta + epsilon)))
        gaps = [v - u for u, v in zip(points, points[1:])] + [
            1 + points[0] - points[-1]
        ]
        width = 1 - max(gaps)
        need(width > F(1, P), 'width > F(1, P)')
        witnesses.append(
            dict(
                coeff=coeff,
                reduced=h,
                shifts=shifts,
                late=late,
                separation=[separation.numerator, separation.denominator],
                four_point_width=[width.numerator, width.denominator],
            )
        )
    out = dict(
        sourceful_filters=count,
        reduction_checks=reduction_checks,
        minimum_width=[best.numerator, best.denominator],
        minimum_coeff=best_coeff,
        witnesses=witnesses,
    )
    p, q, d, target = (3125, 128, 2997, 881)
    b = pow(q, -1, d)
    a = target * b % d
    k = (b * p - 1) // d
    quinary = []
    for original in ([1], [d], [p], [p, 1, -q]):
        h = list(original)
        shifts = 0
        while h[0] % p == 0:
            quotient = h[0] // p
            h = h[1:] or [0]
            h[0] += q * quotient
            shifts += 1
        lam = F(p, q)
        source = sum((F(c) * lam**j for j, c in enumerate(h)))
        delta = F(k * h[0], p) % 1
        separation = min(delta, 1 - delta)
        late = len(h)
        while True:
            epsilon = F(q, p) ** (late - 1) * source / p**2
            if 0 < abs(epsilon) < separation / 4:
                break
            late += 1
        points = sorted((F(x) % 1 for x in (0, delta, epsilon, delta + epsilon)))
        gap = max(
            [v - u for u, v in zip(points, points[1:])] + [1 + points[0] - points[-1]]
        )
        width = 1 - gap
        need(width > F(1, p), 'width > F(1, p)')
        quinary.append(
            dict(
                coeff=original,
                reduced=h,
                shifts=shifts,
                late=late,
                width=[width.numerator, width.denominator],
            )
        )
    word = '011010'
    mod = q ** len(word)
    r = d * sum((int(s) * q**i * pow(p, -i - 1, mod) for i, s in enumerate(word))) % mod
    y = r + mod * ((target - r) * pow(mod, -1, d) % d)
    z, rem = divmod(300 * y - 564, d)
    need(rem == 0 and z % 3 == 1, 'rem == 0 and z % 3 == 1')
    x = (z - 1) // 3
    x_source = x
    for bit in word:
        for parity in '1101110' if bit == '0' else '1110110':
            need(x % 2 == int(parity), 'x % 2 == int(parity)')
            x = (5 * x + 1) // 2 if x % 2 else x // 2
            need(x > 0, 'x > 0')
    literal_replay = dict(x_source=x_source, x_terminal=x, z_terminal=3 * x + 1)
    quotients = []
    for s in map(int, word):
        aa, rem = divmod(y - s, q)
        need(
            rem == 0 and (aa - a + b * s) % d == 0,
            'rem == 0 and (aa - a + b * s) % d == 0',
        )
        quotients.append((aa - a + b * s) // d)
        y = (p * y - d * s) // q
    for i in range(len(word) - 1):
        s, t = map(int, word[i : i + 2])
        need(
            p * quotients[i] - q * quotients[i + 1]
            == -a + k * s + (1 - b * q) // d * t,
            'p * quotients[i] - q * quotients[i + 1] == -a + k * s + (1 - b * q) // d * t',
        )
    out['quinary'] = dict(
        A=a, B=b, K=k, witnesses=quinary, word=word, literal=literal_replay
    )
    return out
