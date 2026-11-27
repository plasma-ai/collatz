"""Check exact finite source filters and their complete original prices.

From the repository root:
uv run --no-sync python wiki/research/models_computation/source_jet_filters/evidence/main.py

The default checks all retained windows, both jet orders, symbolic polynomial
identities, saturation and weighted Gram comparisons, primitive native forms,
positive separators and four signed/quinary cycles. Arithmetic is integer or
Fraction arithmetic, with python-flint for exact matrices. No discovery search,
floating optimizer, external source, or private path is required. This finite
evidence supplements the proofs of L11168-L11170; it proves no uniform useful
row bound. There is no reduced mode. Expected runtime is a few minutes or less.
"""

from __future__ import annotations

import json
import math
from fractions import Fraction as F
from pathlib import Path

from flint import fmpz_mat

from tools import Checker, evidence_parser

BASE = Path(__file__).resolve().parent
CHECK = Checker(quiet=True)
CHARTS = {
    (243, 128): (36, 251, ('1110110', '1101110')),
    (9, 8): (2, 5, ('110', '101')),
    (2187, 2048): (128, 2363, ('11110111000', '11110110100')),
}


def require(name, condition):
    """Fail immediately, including under optimized Python."""
    if not CHECK.check(name, bool(condition)):
        raise ValueError(name)


def dot(left, right):
    require('dot product dimensions', len(left) == len(right))
    return sum(a * b for a, b in zip(left, right))


def clear(row):
    row = list(map(F, row))
    denominator = math.lcm(*(a.denominator for a in row))
    integers = [int(a * denominator) for a in row]
    content = math.gcd(*integers)
    return [a // content for a in integers] if content else integers


def rank(rows):
    return int(fmpz_mat(rows).rank()) if rows else 0


def divisor(rows):
    if not rows:
        return 1
    normal = fmpz_mat(rows).snf()
    values = [abs(int(normal[i, i]))
              for i in range(min(normal.nrows(), normal.ncols()))]
    return math.prod(a for a in values if a)


def saturated_basis(rows, constraints, n):
    require('basis coefficient lengths', all(len(g) == n for g in rows))
    require('kernel membership', all(dot(g, c) == 0 for g in rows
                                     for c in constraints))
    require('full rational kernel rank', rank(rows) == len(rows)
            == n - rank(constraints))
    require('primitive integer row lattice', divisor(rows) == 1)


def endpoints(p, q, word, y0):
    require('binary alphabet', all(e in (0, 1) for e in word))
    y = [int(y0)]
    for e in word:
        numerator = p * y[-1] + (p - q) * e
        require('integral next endpoint', numerator % q == 0)
        y.append(numerator // q)
    require('positive actual endpoints', min(y) > 0)
    return y, [a + 1 for a in y], [1 - e for e in word]


def native_replay(p, q, word, original, y):
    delta, c0, blocks = CHARTS[p, q]
    n = int(original)
    require('original native chart', (p - q) * n + c0 == delta * y[0])
    x = n
    for j, e in enumerate(word):
        for digit in blocks[e]:
            require('native guard and halt', x > 1 and x % 2 == int(digit))
            x = (3 * x + 1) // 2 if x % 2 else x // 2
        require('native endpoint chart', (p - q) * x + c0 == delta * y[j + 1])


def primitive_check(coefficients, original, value, bound, precision):
    coefficients = list(map(F, coefficients))
    denominator = math.lcm(*(a.denominator for a in coefficients))
    integers = [int(a * denominator) for a in coefficients]
    content = math.gcd(*integers)
    if not content:
        require('zero pair has zero value', value == 0)
        return
    primitive = [a // content for a in integers]
    require('primitive coefficient content', math.gcd(*primitive) == 1)
    actual = sum(a * int(original) ** i for i, a in enumerate(primitive))
    require('full primitive identity', F(actual) == F(value * denominator, content))
    v2 = lambda a: (a & -a).bit_length() - 1
    exponent = precision + v2(denominator) - v2(content)
    require('primitive dyadic precision', exponent < 0 or actual % 2**exponent == 0)
    require('complete primitive size', abs(actual) <= F(denominator, content) * bound)
    if actual and exponent >= 0:
        require('no false primitive contradiction', abs(actual) >= 2**exponent)


def actual_constraints(w, s, t, length):
    rows = []
    for j in range(1, length):
        rows.append([s[i + j] - s[i] for i in range(t + 1)])
        rows.append([w[i + j] * s[i + j] - w[i] * s[i]
                     for i in range(t + 1)])
    return rows


def symbolic_rows(p, q, word, t, length):
    a, b = [F(1)], [F(0)]
    s = [1 - e for e in word]
    for bit in s:
        a.append(F(p, q) * a[-1])
        b.append(F(p, q) * b[-1] - F(p - q, q) * bit)
    rows = []
    for j in range(1, length):
        for row in ([s[i + j] - s[i] for i in range(t + 1)],
                    [a[i + j] * s[i + j] - a[i] * s[i]
                     for i in range(t + 1)],
                    [b[i + j] * s[i + j] - b[i] * s[i]
                     for i in range(t + 1)]):
            integer_row = clear(row)
            if any(integer_row):
                rows.append(integer_row)
    return a, b, rows


def symbolic_polynomial(g, p, q, a, b, s, shift=0):
    t = len(g) - 1
    ta = dot(g, [a[i] * s[i] for i in range(t + 1)])
    tb = dot(g, [b[i] * s[i] for i in range(t + 1)])
    mass = dot(g, s[:t + 1])
    return [(p + q) * sum(g[i] * b[i + shift]**2 for i in range(t + 1))
            - 2 * p * tb + (p - q) * mass,
            2 * (p + q) * sum(g[i] * a[i + shift] * b[i + shift]
                              for i in range(t + 1)) - 2 * p * ta,
            (p + q) * sum(g[i] * a[i + shift]**2 for i in range(t + 1))]


def sign_certificate(poly):
    c, b, a = poly
    if a and b * b - 4 * a * c < 0:
        return True
    if not a and not b:
        return bool(c)
    if not a and b:
        return (c + b) * b >= 0
    return -b / (2 * a) <= 1 and (a + b + c) * a >= 0


def check_symbolic(case, p, q, word, w, s):
    t, length = case['T'], case['L']
    a, b, constraints = symbolic_rows(p, q, word, t, length)
    rows = case['symbolic_rows']
    saturated_basis(rows, constraints, t + 1)
    image, signs = [], 0
    for g in rows + case['constant_rows']:
        require('symbolic row membership', all(dot(g, c) == 0 for c in constraints))
        poly = symbolic_polynomial(g, p, q, a, b, s)
        shifted = [symbolic_polynomial(g, p, q, a, b, s, j)
                   for j in range(length + 1)]
        require('symbolic homogeneous propagation',
                all(q * q * shifted[j + 1][k] == p * p * shifted[j][k]
                    for j in range(length) for k in range(3)))
        value = sum(poly[k] * w[0]**k for k in range(3))
        require('symbolic original divisor', value.denominator == 1
                and value.numerator % q**(2 * length) == 0)
        aa = [v * q**(2 * t) for v in poly]
        require('full polynomial denominator', all(v.denominator == 1 for v in aa))
        c0, c1, c2 = map(int, aa)
        m = t + length
        require('source polynomial conductor',
                (c0 + c1 * w[0] + c2 * w[0]**2) % q**(2 * m) == 0)
        require('derivative conductor', (c1 + 2 * c2 * w[0]) % q**m == 0)
        require('discriminant conductor', (c1 * c1 - 4 * c2 * c0) % q**(2 * m) == 0)
        h2 = sum(abs(g[i]) * a[i]**2 for i in range(t + 1))
        price = (p + q) * w[0]**2 * h2
        require('symbolic full price', abs(value) <= price)
        delta, chart_c0, _ = CHARTS[p, q]
        u, v = F(p - q, delta), F(chart_c0 + delta, delta)
        native = [poly[0] + poly[1] * v + poly[2] * v * v,
                  poly[1] * u + 2 * poly[2] * u * v, poly[2] * u * u]
        primitive_check(native, case['original'], value, price,
                        2 * length * (q.bit_length() - 1))
        if g in rows:
            image.append(clear(poly))
            signs += sign_certificate(poly)
        else:
            require('nonzero constant extraction', poly[0] != 0 and poly[1:] == [0, 0])
            require('constant price obstruction', q**(2 * length) <= abs(poly[0])
                    <= (p + q) * h2)
    expected_rank = 3 if case['kind'] == 'random' else 1
    require('symbolic image rank', rank(image) == expected_rank)
    kernel = fmpz_mat(rows)
    gram = int((kernel * kernel.transpose()).det())
    require('positive saturated covolume', gram > 0)
    if constraints and rank(constraints) == len(constraints):
        matrix = fmpz_mat(constraints)
        row_gram = int((matrix * matrix.transpose()).det())
        require('exact saturation refund', row_gram == divisor(constraints)**2 * gram)
    weights = [(64 * p**(2 * i) + q**(2 * i) - 1) // q**(2 * i)
               for i in range(t + 1)]
    weighted = fmpz_mat([[g[i] * weights[i] for i in range(t + 1)] for g in rows])
    weighted_gram = int((weighted * weighted.transpose()).det())
    if case['kind'] == 'random' and length == 8:
        k = len(rows)
        # Compare the Minkowski upper bound to the target without logarithms.
        require('tested first-minimum upper bound misses source-free target',
                ((t + 1) * k)**k * weighted_gram * (p + q)**(2 * k)
                > 64**(2 * k) * q**(4 * length * k))
    return signs if case['kind'] == 'random' else 0


def check_jets(case, p, q, word, w, s):
    t, length = case['T'], case['L']
    a = [F(p, q)**i for i in range(t + length + 1)]
    shadow = [F(0)] * len(a)
    for i in range(t + length - 1, -1, -1):
        shadow[i] = F(q, p) * shadow[i + 1] + F(p - q, p) * s[i]
    require('bounded same-word shadow', all(0 <= x <= 1 for x in shadow))
    require('shadow is exact algebraic decomposition',
            all(w[i] == a[i] * (w[0] - shadow[0]) + shadow[i] for i in range(len(w))))
    jet2 = [a[i]**2 for i in range(t + 1)]
    jet1 = [2 * a[i] * ((p + q) * w[i] - p * s[i]) for i in range(t + 1)]
    constraints = actual_constraints(w, s, t, length)
    zeros = identities = roots = 0
    for order, rows in case['jet_rows'].items():
        matrix = constraints + [clear(jet2)]
        if order == '2':
            matrix.append(clear(jet1))
        saturated_basis(rows, matrix, t + 1)
        for g in rows:
            mass = sum(map(abs, g))
            c = dot(g, [w[i] * s[i] for i in range(t + 1)])
            small_t = dot(g, s[:t + 1])
            values = [(p + q) * sum(g[i] * w[i + j]**2 for i in range(t + 1))
                      - 2 * p * c + (p - q) * small_t for j in range(length + 1)]
            value = values[0]
            require('actual homogeneous quadratic propagation',
                    all(q * q * values[j + 1] == p * p * values[j] for j in range(length)))
            require('actual quadratic divisor', value % q**(2 * length) == 0)
            derivative = dot(g, jet1)
            h1 = sum(abs(g[i]) * a[i] for i in range(t + 1))
            bounded_part = sum(g[i] * ((p + q) * shadow[i]**2
                                       - 2 * p * shadow[i] * s[i] + (p - q) * s[i])
                               for i in range(t + 1))
            require('jet decomposition identity',
                    value == derivative * (w[0] - shadow[0]) + bounded_part)
            require('bounded remainder price', abs(bounded_part) <= (p + q) * mass)
            require('derivative price', abs(derivative) <= 2 * (p + q) * h1)
            price = (p + q) * (2 * w[0] + 1) * h1
            if order == '2':
                require('second jet cancellation', derivative == 0)
                price = F((p + q) * mass)
            require('complete jet price', abs(value) <= price)
            if abs(derivative) * (w[0] - 1) > (p + q) * mass:
                require('sufficient useful derivative', value != 0)
            if value:
                require('nonzero price pays conductor', price >= q**(2 * length))
            if case['original'] is not None:
                delta, c0, _ = CHARTS[p, q]
                constant = value - derivative * w[0]
                native = [constant + derivative * F(c0 + delta, delta),
                          derivative * F(p - q, delta)]
                primitive_check(native, case['original'], value, price,
                                2 * length * (q.bit_length() - 1))
            zeros += value == 0
            identities += value == 0 and derivative == 0
            roots += value == 0 and derivative != 0
    return zeros, identities, roots


def check_native(case, pairs):
    n, a, c, length, degree, t = [case[k] for k in ('n', 'a', 'c', 'L', 'D', 'T')]
    xs, bits = [n], []
    for _ in range(t + length):
        x = xs[-1]
        require('positive native endpoint', x > 0 and (case['cycle'] or x > 1))
        bit = x % 2
        bits.append(bit)
        xs.append((a * x + c) // 2 if bit else x // 2)
    if case['cycle']:
        period = {(5, 3, -1): 3, (17, 3, -1): 11,
                  (13, 5, 1): 7, (17, 5, 1): 7}[n, a, c]
        require('literal control period', xs[period] == n
                and all(xs[i + period] == xs[i] for i in range(len(xs) - period)))
        g = [0] * (t + 1)
        g[0], g[period] = 1, -1
    else:
        g = case['gamma']
    require('native gamma length', len(g) == t + 1)
    linear_value = linear_price = None
    for d in range(1, degree + 1):
        corr = [bits[i] * ((a * xs[i] + c)**d - xs[i]**d)
                for i in range(t + length)]
        require('literal power correction', all(2**d * xs[i + 1]**d
                == xs[i]**d + corr[i] for i in range(t + length)))
        constant = dot(g, corr[:t + 1])
        require('native constant correction sums',
                all(dot(g, corr[j:j + t + 1]) == constant for j in range(length)))
        values = [(2**d - 1) * sum(g[i] * xs[i + j]**d for i in range(t + 1))
                  - constant for j in range(length + 1)]
        price = sum(abs(g[i] * ((2**d - 1) * xs[i]**d - corr[i]))
                    for i in range(t + 1))
        require('native homogeneous filter', all(2**d * values[j + 1] == values[j]
                                                for j in range(length)))
        require('native filter precision and price', values[0] % 2**(d * length) == 0
                and abs(values[0]) <= price)
        if d == 1:
            linear_value, linear_price = values[0], price
        if case['cycle']:
            require('native cycle value vanishes', values[0] == 0)
    if not case['cycle']:
        aa, bb = 1, 0
        endpoint_coefficients = []
        for i in range(t + 1):
            endpoint_coefficients.append((aa, bb))
            if bits[i]:
                aa, bb = a * aa, a * bb + c * 2**i
        original_a = sum(g[i] * (1 - (a - 1) * bits[i])
                         * endpoint_coefficients[i][0] * 2**(t - i) for i in range(t + 1))
        original_b = sum(g[i] * ((1 - (a - 1) * bits[i])
                         * endpoint_coefficients[i][1] * 2**(t - i)
                         - c * bits[i] * 2**t) for i in range(t + 1))
        expected = pairs[n, degree, t, length]
        require('unchanged original linear identity',
                original_a * n + original_b == 2**t * linear_value)
        require('retained full primitive numerator', original_a == int(expected['A'])
                and original_b == int(expected['B']))
        content = math.gcd(original_a, original_b)
        require('retained entire content', content == int(expected['content']))
        value = (original_a * n + original_b) // content
        require('retained primitive value', value == int(expected['value']))
        require('full original primitive price', abs(value) <= F(2**t, content) * linear_price)
        precision = t + length - ((content & -content).bit_length() - 1)
        require('retained precision', precision == expected['precision']
                and value % 2**precision == 0)


def check_controls(controls):
    for case in controls['cone_separators']:
        p, q, t, length = [case[k] for k in ('p', 'q', 'T', 'L')]
        word = case['word']
        y, w, s = endpoints(p, q, word, case['y0'])
        if case['native_n'] != 'None':
            native_replay(p, q, word, case['native_n'], y)
        matrix = actual_constraints(w, s, t, length)
        require('exact positive cone separator',
                all(sum(case['dual'][j] * matrix[j][i] for j in range(len(matrix))) > 0
                    for i in range(t + 1)))
    for case in controls['fixed_separators']:
        p, q, t, h = [case[k] for k in ('p', 'q', 'T', 'h')]
        word = list(map(int, case['word']))
        y, w, s = endpoints(p, q, word, case['y0'])
        native_replay(p, q, word, case['source'], y)
        require('no adjacent ones', not any(a * b for a, b in zip(word, word[1:])))
        ratio = F(p, q)**h
        require('positive operator threshold', ratio > 2 and w[0] > (ratio - 1) / (ratio - 2))
        for i in range(t + 1):
            column = w[i + h] * s[i + h] + w[i + h + 1] * s[i + h + 1] - 2 * w[i] * s[i]
            require('fixed separator exact margin', column >= (ratio - 2) * w[i] - (ratio - 1) > 0)
    case = controls['unit_coordinate']
    word = list(map(int, case['word']))
    n, length, g = case['N'], case['L'], case['unit_coordinate_row']
    y, _, _ = endpoints(3, 2, word, 1)
    require('fixed ceiling source', all(y[i + 1] == (3 * y[i] + 1) // 2 for i in range(len(word))))
    require('unit leading-coordinate witness', len(g) == n + 1 and g[0] == 1)
    require('backward kernel witness',
            all(sum(g[i] * word[n + 1 + j - i] for i in range(n + 1)) == 0
                for j in range(length)))
    require('unit dominance contradiction', 2**(length + n + 1) > 3**(n + 2))
    pairs = {(c['n'], c['D'], c['T'], c['L']): c for c in controls['native_primitive_pairs']}
    for case in controls['native_filters']:
        check_native(case, pairs)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    windows = json.loads((BASE / 'assets/windows.json').read_text())
    controls = json.loads((BASE / 'assets/controls.json').read_text())
    require('complete retained domains', len(windows) == 15
            and sum('symbolic_rows' in c for c in windows) == 12
            and sum(len(c['jet_rows']) for c in windows) == 24
            and len(controls['cone_separators']) == 3
            and len(controls['fixed_separators']) == 3
            and len(controls['native_filters']) == 16
            and len(controls['native_primitive_pairs']) == 8)
    signs, control_counts = 0, [0, 0, 0]
    nested = {}
    for case in windows:
        p, q, t, length = [case[k] for k in ('p', 'q', 'T', 'L')]
        word = list(map(int, case['word']))
        require('window length', len(word) == t + length and t == 4 * length)
        y, w, s = endpoints(p, q, word, case['y0'])
        if case['original'] is not None:
            native_replay(p, q, word, case['original'], y)
        if case['kind'] == 'random':
            nested.setdefault((p, q), []).append(case)
        if 'symbolic_rows' in case:
            signs += check_symbolic(case, p, q, word, w, s)
        counts = check_jets(case, p, q, word, w, s)
        if (p, q) == (3, 2):
            control_counts = [x + y for x, y in zip(control_counts, counts)]
    require('generic sign certificates', signs == 83)
    require('positive-source zero controls', control_counts == [41, 28, 13])
    fixture = next(c for c in windows if c['p'] == 3 and c['L'] == 3)
    named_row = [27, 24, -25, 4, 45, -74, 15, -14, 8, 0, 0, 0, 0]
    require('named positive-root row retained', named_row in fixture['jet_rows']['1'])
    _, w, s = endpoints(3, 2, list(map(int, fixture['word'])), 1)
    derivative = sum(2 * named_row[i] * F(3, 2)**i * (5 * w[i] - 3 * s[i])
                     for i in range(13))
    value = sum(named_row[i] * (5 * w[i]**2 - 6 * w[i] * s[i] + s[i])
                for i in range(13))
    require('named affine polynomial', derivative == F(-45, 8)
            and value - derivative * w[0] == F(45, 4) and value == 0)
    for cases in nested.values():
        ordered = sorted(cases, key=lambda c: c['L'])
        require('unchanged original on nested finite prefixes', len(ordered) == 3
                and len({c['original'] for c in ordered}) == 1
                and all(ordered[-1]['word'].startswith(c['word']) for c in ordered))
    check_controls(controls)
    print('Checked 12 symbolic windows, 24 jet lattices, complete native prices,')
    print('three cone certificates, three fixed separators and four control cycles.')
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
