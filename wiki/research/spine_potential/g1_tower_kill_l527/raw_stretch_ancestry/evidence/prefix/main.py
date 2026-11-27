"""Replay finite prefix-preserving lifts and their complete integral indices.

The retained vectors are upper bounds, not minimum-height certificates.
No LLL, floating optimization, or discovery search is needed for replay.
"""

import json
import sys
from fractions import Fraction
from functools import reduce
from math import comb, gcd
from pathlib import Path

from flint import fmpz_mat

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
RHO = Fraction(2, 3)
CHECKS = Checker(quiet=True)


def require(condition, name):
    if not CHECKS.check(name, bool(condition)):
        raise ArithmeticError(name)


def convolution(a, b, length):
    out = [0] * length
    for i, x in enumerate(a[:length]):
        if x:
            for j, y in enumerate(b[:length - i]):
                out[i + j] += x * y
    return out


def evaluate(q, degree):
    return sum(x * 2**a * 3**(degree - a) for a, x in enumerate(q))


def kernel(rows, columns):
    """A unimodular HNF transformation certifies the whole integer kernel."""
    transposed = fmpz_mat([[row[j] for row in rows] for j in range(columns)])
    h, u = transposed.hnf(transform=True)
    require(u * transposed == h and abs(u.det()) == 1,
            'exact unimodular transformation of the complete matrix')
    zeros = [i for i in range(columns)
             if not any(h[i, j] for j in range(len(rows)))]
    require(len(zeros) + h.rank() == columns,
            'nonzero HNF rows are independent; zero rows give the full kernel')
    basis = [[int(u[i, j]) for j in range(columns)] for i in zeros]
    require(all(sum(x * y for x, y in zip(v, row)) == 0
                for v in basis for row in rows), 'complete kernel equations')
    return basis


def literal_source(record, length):
    """Replay every parity and source identity at the one retained exit."""
    start = int(record['exit'])
    depth = record['initial_depth']
    blocks = record['blocks']
    require(start > 0 and start % 2 == 0 and (start + 1) % 3**depth == 0,
            'one positive original deep exit')
    x, odd, even = start, 0, 0
    power2 = power3 = 1
    numerator = 0
    coefficients = [0] * length
    for r, d in blocks:
        require(r > 0 and d > 0, 'positive literal block lengths')
        if odd < length:
            coefficients[odd] = 2**even * (2**r - 1)
        for parity, count in ((0, r), (1, d)):
            for _ in range(count):
                require(x > 0 and x % 2 == parity, 'literal positive parity')
                if parity:
                    x = (3 * x + 1) // 2
                    odd += 1
                    power3 *= 3
                    numerator *= 3
                else:
                    x //= 2
                    numerator += power2
                    even += 1
                power2 *= 2
                require((start + 1) * power3 + numerator == power2 * (x + 1),
                        'unchanged original-source identity at every time')
        require(x % 2 == 0 and (x + 1) % 3**d == 0, 'complete odd-run exit')
    require(odd >= length, 'literal word covers every requested coefficient')
    return coefficients, start + 1


def families(sources, length):
    out = {name: literal_source(record, length) for name, record in sources.items()}
    y, digits = -3, []
    for _ in range(length):
        digit = 1 if y % 2 else 2
        digits.append(digit)
        require((y - digit) % 2 == 0, 'integral nonliteral control recurrence')
        y = 3 * (y - digit) // 2
    out['nonliteral'] = (digits, 3)
    out['native_cycle'] = ([2**i for i in range(length)], 3)
    out['negative_cycle'] = ([2**(i // 2) if i % 2 == 0 else 0
                              for i in range(length)], -9)
    for c, source in out.values():
        require((evaluate(c, length - 1) + source * 3**(length - 1)) % 2**length == 0,
                'original source agrees with the full retained dyadic prefix')
    return out


def powers(c, length):
    ps = [[1] + [0] * (length - 1)]
    for _ in range(4):
        ps.append(convolution(ps[-1], c, length))
    return ps


def full_form(record, ps, source):
    n, q = record['n'], record['Q']
    degree, contact = n - 1, 2 * n - 2
    require(len(q) == 5 and all(len(p) == n for p in q), 'complete degree-four vector')
    require(all(p[-1] == 0 for p in q[1:]), 'normal coefficient degree defect')
    value = [0] * contact
    for p, f in zip(q, ps):
        value = [x + y for x, y in zip(value, convolution(p, f, contact))]
    require(not any(value), 'full polynomial contact at the exact normal order')
    images = [evaluate(p, degree) for p in q]
    integer = sum(a * (-source)**j for j, a in enumerate(images))
    require(integer % 2**contact == 0, 'complete source evaluation divisibility')
    norm = sum(abs(x) for p in q[1:] for x in p)
    return images, integer, norm


def check_affine(record, c, source):
    n, cutoff, s = record['n'], record['T'], record['s']
    degree, contact = n - 1, 2 * n - 2
    require(s in (1, 3) and 1 <= cutoff <= n - 2, 'anchor and cutoff domain')
    ps = powers(c, contact)
    anchors = [0] + [(-1)**j * comb(s, j) * c[0]**(s - j) if j <= s else 0
                     for j in range(1, 5)]
    columns = [(j, a) for j in range(1, 5) for a in range(cutoff, n - 1)]
    rhs = [-sum(anchors[j] * ps[j][l] for j in range(1, 5))
           for l in range(n, contact)]
    rows = [[ps[j][l - a] for j, a in columns] + [-rhs[l - n]]
            for l in range(n, contact)]
    basis = kernel(rows, len(columns) + 1)
    chi = reduce(gcd, (v[-1] for v in basis), 0)
    require(chi == int(record['anchor_index']), 'complete anchor image, every divisor retained')
    if chi == 0:
        require('Q' not in record, 'infeasible anchor has no proposed witness')
        return {'family': record['family'], 'n': n, 'T': cutoff, 's': s, 'index': '0'}
    _, integer, norm = full_form(record, ps, source)
    q = record['Q']
    require(all(q[j][0] == chi * anchors[j] and not any(q[j][1:cutoff])
                for j in range(1, 5)), 'prescribed low prefix at the least integral anchor')
    relative = sum(abs(q[j][a]) * RHO**a for j, a in columns) / chi
    require(relative == Fraction(record['correction_ratio']), 'exact relative weighted correction')
    thresholds = {('unit', 32, 12, 1): 7, ('unit', 48, 19, 1): 12,
                  ('unit', 32, 12, 3): 5, ('unit', 48, 19, 3): 10,
                  ('primitive', 32, 11, 1): 1, ('primitive', 48, 19, 1): 16}
    key = record['family'], n, cutoff, s
    if key in thresholds:
        require(relative < Fraction(1, 2**thresholds[key]), 'displayed exact correction bound')
    if key == ('primitive', 32, 12, 3):
        require(relative == 0, 'cubic feasibility repair has zero late correction')
    require(norm == record['unweighted_total'], 'original unweighted coefficient price')
    require(norm <= chi * (sum(abs(a) for a in anchors) + relative * RHO**(-(n - 2))),
            'anchor and correction jointly pay the unweighted norm')
    low = list(c[:n])
    low[0] = 0
    power = [1] + [0] * (n - 1)
    for _ in range(s):
        power = convolution(power, low, n)
    baseline = chi * ((source + c[0])**s + sum(x * RHO**a for a, x in enumerate(power)))
    partial = sum(c[a] * RHO**a for a in range(n))
    bound = abs(source)**4 + max(Fraction(1), partial)**4
    error = Fraction(integer, 3**degree) - baseline
    require(abs(error) <= chi * relative * bound, 'complete finite-truncation error bound')
    if source > 0 and relative * bound < (source + c[0])**s:
        require(integer > 0, 'positive source certificate with every correction paid')
    if record['family'] in ('native_cycle', 'negative_cycle', 'nonliteral'):
        require(integer == 0, 'displayed control remains captured')
    else:
        require(integer != 0, 'displayed literal finite-source escape')
    return {'family': record['family'], 'n': n, 'T': cutoff, 's': s,
            'index': str(chi), 'relative_correction': str(relative), 'norm': norm}


def check_image(record, c, source):
    n = record['n']
    degree, contact = n - 1, 2 * n - 2
    ps = powers(c, contact)
    columns = [(j, a) for j in range(1, 5) for a in range(n - 1)]
    rows = [[ps[j][l - a] for j, a in columns] for l in range(n, contact)]
    basis = kernel(rows, len(columns))
    weights = [2**a * 3**(degree - a) for a in range(n)]
    functional = [weights[a] * (-source)**j
                  - sum(ps[j][l - a] * weights[l] for l in range(a, n))
                  for j, a in columns]
    image = reduce(gcd, (sum(x * y for x, y in zip(v, functional)) for v in basis), 0)
    require(image == int(record['image_gcd']), 'complete source-evaluation image gcd')
    if image == 0:
        require('Q' not in record and record['family'] in ('native_cycle', 'negative_cycle'),
                'complete rational-cycle image is zero')
        return {'family': record['family'], 'n': n, 'image_gcd': '0'}
    images, integer, norm = full_form(record, ps, source)
    positive = [(-1)**j * a for j, a in enumerate(images)]
    require(source > 0 and all(a >= 0 for a in positive) and any(positive),
            'positive evaluated cone with signed internal coefficients')
    require(integer > 0 and integer % image == 0 and (integer // image) % 3 != 0,
            'nonzero complete normalized source character')
    require(norm == record['qnorm'], 'retained image-cone coefficient price')
    return {'family': record['family'], 'n': n, 'image_gcd': str(image), 'norm': norm}


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    summary, results = Checker(), {}
    try:
        data = json.loads((HERE / 'assets' / 'witnesses.json').read_text())
        require(set(data['sources']) == {'unit', 'primitive'}, 'both unchanged literal sources')
        unit = [[1, 4 + i + i.bit_count() % 2] for i in range(1, 21)]
        primitive = [[2 * max(p for p in (1, 3, 9) if p <= i + 1), (i + 5)**2]
                     for i in range(20)]
        for family, blocks, depth in [('unit', unit, 4), ('primitive', primitive, 16)]:
            record = data['sources'][family]
            require(record['blocks'] == blocks and record['initial_depth'] == depth,
                    'the stated complete literal word and initial depth')
        series = families(data['sources'], 100)
        expected = {(family, 32, 12, s) for family in series for s in (1, 3)}
        expected.update({('unit', 48, 19, 1), ('unit', 48, 19, 3),
                         ('primitive', 32, 11, 1), ('primitive', 48, 19, 1)})
        actual = [(r['family'], r['n'], r['T'], r['s']) for r in data['affine']]
        require(len(actual) == len(expected) and set(actual) == expected, 'complete affine domain')
        results['affine'] = [check_affine(r, *series[r['family']]) for r in data['affine']]
        expected_images = {(family, 32) for family in series} | {('unit', 48)}
        actual_images = [(r['family'], r['n']) for r in data['images']]
        require(len(actual_images) == len(expected_images) and set(actual_images) == expected_images,
                'complete image-cone domain')
        results['images'] = [check_image(r, *series[r['family']]) for r in data['images']]
        summary.check('all finite affine and complete-image obligations', CHECKS.passed)
    except (ArithmeticError, ValueError, KeyError, RuntimeError) as error:
        summary.check('finite prefix evidence completed', False, str(error))
    output = HERE.parent / 'output'
    output.mkdir(exist_ok=True)
    (output / 'prefix.json').write_text(json.dumps(results, indent=2) + '\n')
    print(CHECKS.summary())
    return summary.finish()


if __name__ == '__main__':
    sys.exit(main())
