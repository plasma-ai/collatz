"""Whole-source charts, run targets, and sparse literal boundary repairs."""

from fractions import Fraction as F
from math import gcd

from .core import need, numerator, trace, transport

RUN_TARGETS = {
    'run_zeros_39': (3, 3, 15, 2),
    'coprime_contents_61': (1, 4),
    'square_free_179': (3, 1),
    'known_grouped_61': (1, 4),
    'late_defect': (1, 4),
    'reset_179': (3, 1),
    'negative_offset_179': (1, 1, 12, 10),
}
BOUNDARY_TARGETS = {
    'run_zeros_39': [(2, 4), (8, 1), (12, 4)],
    'coprime_contents_61': [(9, 4)],
    'square_free_179': [(8, 2)],
    'known_grouped_61': [(1, 3)],
    'late_defect': [(10, 3)],
    'reset_179': [(3, 3)],
    'negative_offset_179': [(0, 2), (177, 3)],
}


def companion(row, bits, word):
    k, e, c, d = (row[key] for key in ('K', 'E', 'C', 'D'))
    need((sum(bits), len(bits)) == (k, e), 'target totals')
    g, cb = gcd(c, d), numerator(bits)
    need(cb % g == 0, 'actual full-content payment')
    q = d // g
    lam = (cb // g) * pow(c // g, -1, q) % q if q > 1 else 1
    lam = lam or q
    mu = (cb - lam * c) // d
    need(lam > 0 and lam * c + mu * d == cb, 'integral companion equation')
    start = F(lam), F(mu)
    h, pos = start, 0
    values, actual = trace(F(cb, d), e)
    need(actual == bits and values[-1] == values[0], 'literal unit target closure')
    need(min(values) > 0 and len(set(values[:-1])) == e, 'positive primitive target')
    need(
        F(cb, d).denominator == q,
        'these fixtures retain exactly the source denominator',
    )
    for i, a in enumerate(word):
        need(h[0] * row['anchors'][i] + h[1] == values[pos], 'same actual source phase')
        h, block = transport(h, a)
        need(block == bits[pos : pos + a + 8], 'literal transported boundary')
        pos += a + 8
    need(h == start and pos == e, 'coefficientwise one-lap return')
    return {
        'minimum': min(values) // 1,
        'coefficient_bits': max(abs(lam).bit_length(), abs(mu).bit_length()),
        'q_bits': q.bit_length(),
    }


def run_bits(k, e, params):
    if len(params) == 2:
        u, v = params
        return [1] * u + [0] * v + [1] * (k - u) + [0] * (e - k - v)
    u, h, v, z = params
    return (
        [1] * u
        + [0] * v
        + [1] * h
        + [0] * z
        + [1] * (k - u - h)
        + [0] * (e - k - v - z)
    )


def run_formula(k, params):
    if len(params) == 2:
        u, v = params
        return 3**k + (2**v - 1) * 2**u * 3 ** (k - u) - 2 ** (k + v)
    u, h, v, z = params
    return (
        3**k
        + (2**v - 1) * 2**u * 3 ** (k - u)
        + (2**z - 1) * 2 ** (u + h + v) * 3 ** (k - u - h)
        - 2 ** (k + v + z)
    )


def no_two_run(k, e, g):
    rk = pow(3 * pow(2, -1, g), k, g)
    r = 3 * pow(2, -1, g) % g
    uvalues = [pow(r, k - u, g) for u in range(1, k)]
    vvalues = [pow(2, v, g) for v in range(1, e - k)]
    return all((rk + (vv - 1) * uu - vv) % g for uu in uvalues for vv in vvalues)


def weights(word, k):
    ks = es = 0
    out = []
    for a in word:
        out.append(3 ** (k - ks - a - 4) * 2 ** (es + a))
        ks += a + 4
        es += a + 8
    return out


def sparse(choices, target, g):
    for i, j, delta in choices:
        if delta == target:
            return [(i, j)]
    pairs = {}
    for h, (i, j, delta) in enumerate(choices):
        for k, ell, other in choices[h + 1 :]:
            if i == k:
                continue
            residue = (delta + other) % g
            if residue == target:
                return [(i, j), (k, ell)]
            pairs.setdefault(residue, []).append((i, j, k, ell))
    for i, j, delta in choices:
        for k, ell, m, n in pairs.get((target - delta) % g, []):
            if i not in (k, m):
                return [(i, j), (k, ell), (m, n)]
    return None


def boundary_bits(word, shifts):
    bits = []
    for i, a in enumerate(word):
        j = shifts.get(i, 0)
        bits.extend([1] * (a + 3) + [0] * j + [1] + [0] * (4 - j))
    return bits
