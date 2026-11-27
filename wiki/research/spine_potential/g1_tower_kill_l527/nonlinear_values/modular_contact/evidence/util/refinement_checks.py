"""Recheck the saved final sources without lattice or discovery imports.

All assertions are exact. Decimal summaries are diagnostic only.
"""

from __future__ import annotations

from fractions import Fraction
from math import gcd



def coefficients(label, n):
    f = [0] * (n + 1)
    if label == 'digit_bank_7':
        state = -7
        for i in range(n + 1):
            f[i] = state % 2
            state = 3 * (state - f[i]) // 2
        return f
    f[0] = 1
    S = G = 0
    if label in ('strict', 'critical_floor', 'critical_ceil'):
        d, j = (2, 0)
        while n >= S:
            if label == 'strict':
                g = 1
            else:
                d = j + 4
                g = (3**d).bit_length() - 1 - d + int(label == 'critical_ceil')
            S += d
            if n < S:
                break
            f[S] = 2**G * (2**g - 1)
            G += g
            if label == 'strict':
                d += 1 + j.bit_count() % 2
            j += 1
    elif label == 'rough_filler':
        s = 1
        while n >= S:
            h = 2 * s + s.bit_count() ** 2 % (s // 2 + 1)
            for d in [4 * s] + [1] * h:
                S += d
                if n >= S:
                    f[S] = 2**G
                G += 1
            s += 1
    else:
        d, g = {'plus_cycle': (1, 1), 'minus_cycle': (2, 1), 'five_cycle': (2, 3)}[
            label
        ]
        while S + d <= n:
            S += d
            f[S] = 2**G * (2**g - 1)
            G += g
    return f


def evaluate(a, z, mod=None):
    v = 0
    for c in reversed(a):
        v = v * z + c
        if mod:
            v %= mod
    return v


def conv(a, b, n):
    out = [0] * (n + 1)
    for i, c in enumerate(a):
        if c:
            for j, d in enumerate(b[: n - i + 1]):
                out[i + j] += c * d
    return out


def v2(n):
    require(n, 'n')
    return (abs(n) & -abs(n)).bit_length() - 1


def floorlog(q):
    n, d = (q.numerator, q.denominator)
    h = n.bit_length() - d.bit_length()
    if n < d * 2**h if h >= 0 else n * 2 ** (-h) < d:
        h -= 1
    return h


def verify(w):
    label = w['label']
    p = w.get('p', 3)
    L, D, J, b, nu = (w[k] for k in ('L', 'D', 'J', 'b', 'nu'))
    f = coefficients(label, nu)
    source, image = (w['source'], w['image'])
    require(
        len(source) == D + 1 and all(len(row) == L + 1 for row in source),
        'len(source) == D + 1 and all((len(row) == L + 1 for row in source))',
    )
    powers = [[1] + [0] * L]
    for _ in range(D):
        powers.append(conv(powers[-1], f[: L + 1], L))
    for i in range(L + 1):
        require(
            source[0][i]
            + sum(
                source[k][j] * powers[k][i - j]
                for k in range(1, D + 1)
                for j in range(i + 1)
            )
            == 0,
            'source[0][i] + sum((source[k][j] * powers[k][i - j] for k in range(1, D + 1) for j in range(i + 1))) == 0',
        )
    require(source[1][0] == 1, 'source[1][0] == 1')
    require(
        all(
            source[k][j] == 0
            for k in range(1, D + 1)
            for j in range(J)
            if (k, j) != (1, 0)
        ),
        'all((source[k][j] == 0 for k in range(1, D + 1) for j in range(J) if (k, j) != (1, 0)))',
    )
    actual = [
        sum((a * 2**i * p ** (L - i) for i, a in enumerate(row))) for row in source
    ]
    require(actual == image, 'actual == image')
    r = evaluate(f, 2 * pow(p, -1, 1 << nu), 1 << nu)
    require(evaluate(image, r, 1 << nu) == 0, 'evaluate(image, r, 1 << nu) == 0')
    B = sum(f[i] * 2**i * p ** (L - i) for i in range(L + 1))
    require(
        image == [a + 2**J * c for a, c in zip([-B, p**L] + [0] * (D - 1), w['E'])],
        "image == [a + 2 ** J * c for a, c in zip([-B, p ** L] + [0] * (D - 1), w['E'])]",
    )
    image_guard = 2**J * sum((abs(a) * b**k for k, a in enumerate(w['E']))) < p**L + B
    sign = 1 if label == 'minus_cycle' else -1
    roots = [z for z in range(1, b + 1) if evaluate(image, sign * z) == 0]
    if image_guard and sign == -1:
        require(not roots, 'not roots')
        require(
            all(evaluate(image, -z) < 0 for z in range(1, b + 1)),
            'all((evaluate(image, -z) < 0 for z in range(1, b + 1)))',
        )
    cost = sum(
        (
            abs(a) * 2**i * p ** (L - i) * b**k
            for k, row in enumerate(source)
            for i, a in enumerate(row)
        )
    )
    g = gcd(*image)
    require(g > 0, 'g > 0')
    gain = Fraction(2**nu * (g >> v2(g)), cost)
    control = {
        'digit_bank_7': 7,
        'plus_cycle': 1,
        'minus_cycle': 5,
        'five_cycle': 3,
    }.get(label)
    if control and gain > 1:
        require(control in roots, 'control in roots')
    if label not in ('digit_bank_7', 'plus_cycle', 'minus_cycle', 'five_cycle'):
        require(image_guard and gain > 1, 'image_guard and gain > 1')
    return dict(
        label=label, image_guard=image_guard, gain_floor=floorlog(gain), roots=roots
    )


def require(condition, reason):
    if not condition:
        raise ArithmeticError(reason)
