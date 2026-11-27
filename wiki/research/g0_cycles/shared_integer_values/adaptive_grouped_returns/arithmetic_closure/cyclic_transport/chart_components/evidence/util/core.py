"""Exact arithmetic for localized charts on canonical shared-value returns."""

import json
from fractions import Fraction as F
from math import gcd
from pathlib import Path

BASE = Path(__file__).resolve().parents[4]
CHARTS = {
    'G': (F(3230, 2187), F(419, 2187)),
    'A': (F(6460, 2187), F(-377, 2187)),
    'B': (F(6460, 2187), F(109, 2187)),
    'J': (F(3230, 19683), F(11354, 19683)),
    'U': (F(301, 81), F(-146, 81)),
    'V': (F(301, 27), F(-92, 27)),
    'W': (F(301, 27), F(-119, 27)),
    'Z': (F(301, 9), F(-155, 9)),
    'Q': (F(301, 27), F(-200, 27)),
}
RESET = [0, 1, 1, 1, 1, 0, 0, 0, 2]
MACRO = [0, 4] + RESET
FIVE_EDGES = [
    ('U', 0, 'V', '11100011'),
    ('U', 2, 'U', '1011100011'),
    ('U', 3, 'U', '10101011011'),
    ('U', 4, 'U', '101001111011'),
    ('V', 0, 'W', '11101000'),
    ('V', 1, 'Z', '101011011'),
    ('V', 2, 'U', '1001100011'),
    ('V', 3, 'U', '10001011011'),
    ('V', 4, 'U', '100001111011'),
    ('W', 0, 'V', '01100011'),
    ('W', 2, 'U', '0011100011'),
    ('W', 3, 'U', '00101011011'),
    ('W', 4, 'U', '001001111011'),
    ('Z', 1, 'Q', '001110010'),
    ('Z', 2, 'U', '0000101011'),
    ('Q', 0, 'U', '11000100'),
    ('Q', 1, 'Q', '100110110'),
]


def need(condition, message):
    """A failed exact check must survive Python optimization."""
    if not condition:
        raise ArithmeticError(message)


def valuation(n, p):
    need(n != 0, 'valuation of zero')
    out = 0
    while n % p == 0:
        n //= p
        out += 1
    return out


def compose(padding):
    k = e = c = 0
    for a in padding:
        need(isinstance(a, int) and a >= 0, 'nonnegative padding')
        c = 3 ** (a + 4) * c + (3 ** (a + 4) + 2 ** (a + 1)) * 2**e
        k += a + 4
        e += a + 8
    return k, e, c


def numerator(bits):
    c = 0
    for t, b in enumerate(bits):
        need(b in (0, 1), 'binary branch')
        c = 3**b * c + b * 2**t
    return c


def decode(c, k, total):
    """Decode the unique binary word with given counts and numerator.

    The first one is located by v2(c); after removing its contribution,
    each successive gap is similarly forced. Leading/trailing zeros count.
    """
    if k == 0:
        return [0] * total if c == 0 and total >= 0 else None
    if c <= 0 or total < k:
        return None
    lead = (c & -c).bit_length() - 1
    total -= lead
    c >>= lead
    bits = [0] * lead
    if total < k:
        return None
    while k:
        tail = c - 3 ** (k - 1)
        bits.append(1)
        if k == 1:
            return bits + [0] * (total - 1) if tail == 0 else None
        if tail <= 0:
            return None
        gap = (tail & -tail).bit_length() - 1
        if gap < 1 or total - gap < k - 1:
            return None
        bits += [0] * (gap - 1)
        c = tail >> gap
        total -= gap
        k -= 1
    raise ArithmeticError('unreachable decoder state')


def source(padding):
    k, e, c = compose(padding)
    d = 2**e - 3**k
    need(d > 0, 'positive return determinant')
    x = F(c, d)
    n, q = x.numerator, x.denominator
    anchors = []
    for a in padding:
        anchors.append(F(n, q))
        top = 3 ** (a + 4) * n + (3 ** (a + 4) + 2 ** (a + 1)) * q
        need(top % 2 ** (a + 8) == 0, 'canonical parity division')
        n = top // 2 ** (a + 8)
    need(F(n, q) == x, 'canonical closure')
    need((c + d) % 258 == 0, 'full forcing-43 identity')
    return dict(K=k, E=e, C=c, D=d, q=q, anchors=anchors)


def physical(padding):
    need(len(padding) % 2 == 1, 'odd canonical block count')
    row = source(padding)
    n, q = row['anchors'][0].numerator, row['q']
    exponents = []
    for i, a in enumerate(padding * 2):
        exponents += [1] * a + ([3, 1, 2, 1] if i % 2 == 0 else [1, 2, 1, 5])
    values = []
    for e in exponents:
        need(n > 0 and n % 2 == 1, 'positive odd physical numerator')
        need(valuation(3 * n + q, 2) == e, 'full physical valuation')
        values.append(n)
        n = (3 * n + q) // 2**e
    need(n == values[0], 'physical closure')
    need((len(values), sum(exponents)) == (2 * row['K'], 2 * row['E']), 'two laps')
    row['values'] = values
    row['valuations43'] = tuple(
        valuation(v, 43) for v in (row['D'], row['C'], (row['C'] + row['D']) // 258)
    )
    return row


def chart(label, x):
    lam, mu = CHARTS[label]
    return lam * x + mu


def trace(y, steps, multiplier=3, forcing=1):
    need(y.denominator % 2 == 1, 'native rational parity domain')
    n, d = y.numerator, y.denominator
    values, bits = [y], []
    for _ in range(steps):
        bit = n & 1
        bits.append(bit)
        n = (multiplier * n + forcing * d) // 2 if bit else n // 2
        values.append(F(n, d))
    return values, bits


def edge(left, right, padding):
    """Literal affine identity, not only equality at a fixed point."""
    k, e, c = compose(padding)
    lam, mu = CHARTS[left]
    lp, mp = CHARTS[right]
    slope = lp / lam * F(3**k, 2**e)
    odd = valuation(slope.numerator, 3)
    clock = valuation(slope.denominator, 2)
    need(slope == F(3**odd, 2**clock), 'binary slope')
    target = (lp * F(c, 2**e) + mp) * 2**clock - 3**odd * mu
    if target.denominator != 1:
        return None
    bits = decode(int(target), odd, clock)
    if bits is not None:
        need(numerator(bits) == target, 'decoded unit forcing')
        need((sum(bits), len(bits)) == (odd, clock), 'decoded counts')
    return bits


def transport(coefficients, a):
    """The parity-forced aligned output chart for one canonical block."""
    lam, mu = coefficients
    k, e, c = compose([a])
    residue = -c * pow(3**k, -1, 2**e) % 2**e
    y = lam * residue + mu
    need(lam.denominator % 2 == y.denominator % 2 == 1, '2-adic chart')
    _, bits = trace(y, e)
    odds = sum(bits)
    lp = lam * F(3**odds, 3**k)
    mp = (3**odds * mu + numerator(bits) - lp * c) / 2**e
    need(lp.denominator % 2 == mp.denominator % 2 == 1, 'localized output')
    return (lp, mp), bits


def inputs():
    words = json.loads((BASE / 'matched_paths/evidence/assets/words.json').read_text())
    fixtures = json.loads((BASE / 'evidence/assets/fixtures.json').read_text())
    return {
        'run_zeros_39': words['run_zeros_39'],
        'coprime_contents_61': words['coprime_contents_61'],
        'square_free_179': list(map(int, fixtures['anchor_counterexample'])),
        'known_grouped_61': [3, 0, 4, 3, 1, 4] + [3] * 41 + [3, 2] * 7,
        'late_defect': [4] + [3] * 51 + [2] * 8 + [0],
        'reset_179': MACRO + [3] * 162 + [2] * 6,
        'negative_offset_179': [0, 4, 1, 1, 0, 0, 0, 0, 0, 2] + [3] * 162 + [2] * 7,
    }


def strict_roots(padding):
    row = source(padding)
    k, e = row['K'], row['E']
    g = gcd(k, e)
    times = {d * (e // g): d * (k // g) for d in range(1, 2 * g)}
    hits, eligible = [], 0
    for label in CHARTS:
        for phase, x in enumerate(row['anchors']):
            y = chart(label, x)
            if y <= 0 or gcd(y.denominator, 6) != 1:
                continue
            eligible += 1
            n0, d = y.numerator, y.denominator
            n, odd = n0, 0
            for t in range(1, max(times) + 1):
                b = n & 1
                odd += b
                n = (3 * n + d) // 2 if b else n // 2
                if t in times and n == n0 and odd == times[t]:
                    hits.append((label, phase, odd, t))
    return times, eligible, hits
