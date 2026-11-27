"""Check retained finite integer relations, without rerunning their discovery.

Called by the owning evidence/main.py. Exact integer and Fraction arithmetic.
"""

from fractions import Fraction as F
from math import comb, gcd
from pathlib import Path
import json

P, Q, R = 243, 128, 115
RHO = F(P, Q)
ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def need(test, context):
    if not test:
        raise AssertionError(context)


def states(bits, v0=None):
    deposits = [0]
    for i, bit in enumerate(bits):
        deposits.append(P * deposits[-1] + Q**i * (bit - 9))
    modulus = Q ** len(bits)
    residue = -deposits[-1] * pow(P ** len(bits), -1, modulus) % modulus
    if v0 is None:
        v0 = residue or modulus
    need(v0 % modulus == residue, 'source congruence')
    vs = [v0]
    x = 36 * v0 - 5
    for bit in bits:
        word = '1101110' if bit else '1110110'
        for parity in word:
            need(x % 2 == int(parity), 'literal parity')
            x = (3 * x + 1) // 2 if x % 2 else x // 2
        numerator = P * vs[-1] - 9 + bit
        need(numerator % Q == 0, 'normalized integrality')
        vs.append(numerator // Q)
        need(x == 36 * vs[-1] - 5 and vs[-1] > vs[-2] > 0, 'ordinary positive block')
    return vs, deposits


def relation(bits, gamma, m, v0=None):
    d = len(gamma) - 1
    need(d + m <= len(bits), 'window length')
    columns = [sum(gamma[i] * bits[j + i] for i in range(d + 1)) for j in range(m)]
    need(len(set(columns)) == 1, 'constant columns')
    t = columns[0]
    height = sum(abs(c) for c in gamma)
    g = sum((F(c) * RHO**i for i, c in enumerate(gamma)), F(0))
    vs, deposits = states(bits, v0)
    n = R * sum(c * vs[i] for i, c in enumerate(gamma)) + t - 9 * sum(gamma)
    need(n % Q**m == 0, 'certificate precision')
    # Extend this finite tape by zeros solely to evaluate a real tail.
    a = F(9, R) - sum((F(bit) * F(Q, P) ** i / P for i, bit in enumerate(bits)), F(0))
    error = F(n) - R * (vs[0] - a) * g
    need(F(8, R) <= a <= F(9, R), 'real error interval')
    need(abs(error) <= height / RHO**m, 'exact small-error bound')
    selected = 106 * abs(g) > height / RHO**m
    if selected:
        need(n != 0, 'selected relation must be nonzero')
        lower = (Q**m - height / RHO**m) / (R * abs(g))
        need(vs[0] >= lower, 'same-source lower bound')
    else:
        lower = F(0)
    a_raw = R * sum(c * P**i * Q ** (d - i) for i, c in enumerate(gamma))
    b_raw = (
        R * sum(c * deposits[i] * Q ** (d - i) for i, c in enumerate(gamma))
        + (t - 9 * sum(gamma)) * Q**d
    )
    need(a_raw * vs[0] + b_raw == Q**d * n, 'complete original image')
    return {
        'gamma': gamma,
        'm': m,
        'd': d,
        't': t,
        'H': height,
        'G': str(g),
        'N': n,
        'selected': selected,
        'source_lower': str(lower),
        'v0': vs[0],
        'A': a_raw,
        'B': b_raw,
    }


def relation_checks():
    """Check full finite coverage, guards, nonvanishing and exact calibrations."""
    fixtures = json.loads((ASSETS / 'ge_bin_relations.json').read_text())
    fixture = fixtures['zero_line']
    bits = [int(c) for c in fixture['bits']]
    zero = relation(bits, fixture['gamma'], fixture['m'], fixture['v0'])
    need(zero['N'] == 0 and zero['G'] == str(F(1, Q**12)), 'zero-line scope')
    need(not zero['selected'], 'reject zero evaluation')
    alt = relation(bits, [0, 0, 0, 0, 1], 6, fixture['v0'])
    need(alt['selected'], 'alternative on the same prefix')
    expected = {
        (m, kind)
        for m in (4, 6, 8, 10, 12, 16, 20)
        for kind in ('constant', 'alternating', 'thue_morse', 'tail_defect', 'random')
    }
    seen = set()
    for case in fixtures['cases']:
        key = (case['m'], case['kind'])
        need(key in expected and key not in seen, 'fixture domain and uniqueness')
        seen.add(key)
        bits = [int(c) for c in case['bits']]
        need(len(bits) == 3 * case['m'] and set(bits) <= {0, 1}, 'binary prefix domain')
        need(len(case['gamma']) == 2 * case['m'] + 1, 'coefficient domain')
        need(all(isinstance(c, int) for c in case['gamma']), 'integer coefficients')
        need(0 < case['v0'] <= Q ** len(bits), 'least positive source representative')
        prescribed = {
            'constant': [0] * len(bits),
            'alternating': [i % 2 for i in range(len(bits))],
            'thue_morse': [i.bit_count() % 2 for i in range(len(bits))],
            'tail_defect': [0] * (2 * case['m']) + [i % 2 for i in range(case['m'])],
        }
        if case['kind'] in prescribed:
            need(bits == prescribed[case['kind']], 'specified word type')
        checked = relation(bits, case['gamma'], case['m'], case['v0'])
        need(checked['selected'] and checked['N'] != 0, 'selected finite certificate')
    need(seen == expected, 'all 35 finite certificates')
    for k in range(1, 13):
        span = (P**k - Q**k) // R
        need(
            span == sum(P ** (k - 1 - j) * Q**j for j in range(k)),
            'grouped alphabet span',
        )
        need(gcd(P ** (k - 1), Q ** (k - 1)) == 1, 'primitive alphabet differences')
        if k >= 8:
            need(Q**k < span, 'scalar coefficient allowance below one')
        if k >= 9:
            need(2 * Q**k < span, 'even doubled allowance below one')
    degree, weight, extra = 136, 127, 37
    height = 92313026185728607233394787502273970304
    need(comb(degree + 1 + weight, weight) > (weight + 1) ** extra, 'sparse count')
    denominator = P**degree * (degree + 3) * weight
    precision = Q ** (degree + extra + 1)
    need(
        height * denominator < precision <= (height + 1) * denominator,
        'exact height allowance',
    )
    need(
        (height + 9 * P) // (P * R) == 3303382579557294944834309805055429,
        'actual source price',
    )
    need(degree * (degree + 3) // 2 + 1 == 9453, 'finite recurrence dimension')
    value = 10
    for _ in range(100):
        epsilon = (3 * value - 9) % 2
        nxt = (3 * value - 9 + epsilon) // 2
        need(
            2 * nxt == 3 * value - 9 + epsilon and nxt > value >= 10,
            'full-binary control',
        )
        value = nxt
