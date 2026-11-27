"""Replay normal-order, specialization-index and paid formal-head witnesses.

All input polynomials are witnesses, not saved verdicts. Every claimed
equation, primitive divisor, rank, head and source identity is reconstructed.
The infinite conclusions belong to the written proofs, not these tests.
"""

from collections import defaultdict
from fractions import Fraction
from functools import reduce
from math import gcd
from pathlib import Path
import json
import sys

from flint import fmpz_poly, nmod_mat

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools import Checker, evidence_parser
from util.checks import checks, require


HERE = Path(__file__).resolve().parent
SUPPORT = [0, 6, 10, 20, 23, 28, 35, 38, 50, 53, 63, 72, 82, 93, 100, 105]


def unit_coefficients(limit):
    """Literal unit tape with d_i=4+i+binary_digit_parity(i)."""
    out = [0] * limit
    s = i = 0
    while s < limit:
        out[s] = 1 << i
        i += 1
        s += 4 + i + (i.bit_count() % 2)
    return out


def powers(base, degree, limit):
    out = [None, base]
    for _ in range(2, degree + 1):
        result = defaultdict(int)
        for (s, e), v in out[-1].items():
            for (t, f), w in base.items():
                if s + t < limit:
                    result[s + t, e + f] += v * w
        out.append(dict(result))
    return out


def formal_matrix(n, contact, cap, support):
    ps = powers({(s, i): 1 for i, s in enumerate(support) if s < contact}, 4, contact)
    cols = [(j, a, b) for j in range(1, 5)
            for a in range(n - 1) for b in range(cap + 1)]
    coords = {}
    head = [0] * len(cols)
    for ci, (j, a, b) in enumerate(cols):
        for (s, e), v in ps[j].items():
            if n <= s + a < contact:
                coords.setdefault((s + a, e + b), {})[ci] = v
            if s + a == n - 1:
                head[ci] += v * (1 << (e + b))
    rows = [[row.get(ci, 0) for ci in range(len(cols))]
            for _, row in sorted(coords.items())]
    return cols, rows, head


def polynomial_determinant(mat):
    """Fraction-free Bareiss, retaining every exact polynomial division."""
    size = len(mat)
    if not size:
        return fmpz_poly([1])
    a = [[fmpz_poly(v) for v in row] for row in mat]
    previous = fmpz_poly([1])
    sign = 1
    for i in range(size - 1):
        if not a[i][i]:
            swap = next((j for j in range(i + 1, size) if a[j][i]), None)
            if swap is None:
                return fmpz_poly([])
            a[i], a[swap] = a[swap], a[i]
            sign = -sign
        pivot = a[i][i]
        for j in range(i + 1, size):
            for k in range(i + 1, size):
                quotient, remainder = divmod(pivot * a[j][k] - a[j][i] * a[i][k], previous)
                if remainder:
                    raise ArithmeticError('nonexact Bareiss division')
                a[j][k] = quotient
            a[j][i] = fmpz_poly([])
        previous = pivot
    return sign * a[-1][-1]


def linear_images():
    results = []
    expected = {32: (6, 1), 48: (18, 2), 64: (24, 5), 80: (40, 13)}
    records = json.loads((HERE / 'assets/linear_generators.json').read_text())
    require([rec['n'] for rec in records] == list(expected), 'all four named generator witnesses')
    for rec in records:
        n = rec['n']
        contact = 2 * n - 2
        m = n - 1
        c = unit_coefficients(contact)
        require(nmod_mat([[c[1 + r + t] for t in range(m)]
                          for r in range(m)], 3).rank() == m, 'normal scalar order')
        support = [s for s, v in enumerate(c) if v]
        cc = [fmpz_poly([]) for _ in c]
        for i, s in enumerate(support):
            cc[s] = fmpz_poly([0] * i + [1])
        v = [fmpz_poly(q) for q in rec['primitive_coefficients']]
        require(len(v) == m, 'generator dimension')
        require(reduce(lambda x, y: x.gcd(y), v, fmpz_poly([])) == fmpz_poly([1]),
                'entire polynomial and integer content removed')
        require(all(not sum((cc[l - a] * v[a] for a in range(m)), fmpz_poly([]))
                    for l in range(n, contact)), 'every formal linear equation')
        specialized = [int(q(2)) for q in v]
        head = sum((cc[n - 1 - a] * v[a] for a in range(m)), fmpz_poly([]))
        require(int(head(2)) % 3 != 0, 'primitive formal head is a ternary unit')
        removed = fmpz_poly(rec['removed_gcd_coefficients'])
        require(int(removed(2)) % 3 != 0, 'removed divisor retains its exact specialization')
        square = [[cc[l - a] for a in range(m)] for l in range(n - 1, contact)]
        require(removed * head == polynomial_determinant(square),
                'full cofactor divisor reconstructed by determinant')
        index = reduce(gcd, specialized)
        degree = max(q.degree() for q in v)
        require((degree, index) == expected[n], 'exact cap and full image index')
        primitive = [x // index for x in specialized]
        require(reduce(gcd, primitive) == 1, 'full scalar generator primitive')
        require(all(sum(c[l - a] * primitive[a] for a in range(m)) == 0
                    for l in range(n, contact)), 'full scalar kernel generator')
        results.append({'n': n, 'minimum_cap': degree, 'image_index': index,
                        'scalar_head_l1': sum(abs(x) for x in primitive),
                        'image_head_l1': sum(abs(x) for x in specialized),
                        'paid_generator_l1': sum(abs(int(q[b])) * (1 << b)
                                                 for q in v for b in range(q.degree() + 1))})
    return results


def paid_witness(rec):
    n, contact, cap = rec['n'], rec['N'], rec['L']
    support = rec['supports']
    require(support == sorted(set(support)) and support[0] == 0,
            'literal ordered support')
    ps = powers({(s, i): 1 for i, s in enumerate(support) if s < contact}, 4, contact)
    coeffs = defaultdict(int)
    q = [[0] * (n - 1) for _ in range(4)]
    seen = set()
    for j, a, b, value in rec['witness']:
        require(1 <= j <= 4 and 0 <= a <= n - 2 and 0 <= b <= cap,
                'formal degree bound')
        require((j, a, b) not in seen and value != 0, 'unique nonzero witness coefficient')
        seen.add((j, a, b))
        q[j - 1][a] += value * (1 << b)
        for (s, e), coefficient in ps[j].items():
            if s + a < contact:
                coeffs[s + a, e + b] += value * coefficient
    require(all(v == 0 for (l, _), v in coeffs.items() if n <= l < contact),
            'every formal graded cancellation equation')
    paid = sum(abs(v) * (1 << b) for _, _, b, v in rec['witness'])
    require(paid == rec['paid_l1'], 'complete formal norm including all weights')
    r = [sum(v * (1 << e) for (s, e), v in coeffs.items() if s == l)
         for l in range(contact)]
    require(r[n - 1] % 3 != 0, 'exact specialized head')
    require(all(r[l] == 0 for l in range(n, contact)), 'specialized cancellation')
    return q, r


def evaluate(coefficients, n):
    return sum(x * (2 ** a) * (3 ** (n - 1 - a)) for a, x in enumerate(coefficients))


def same_source(rec, q, r):
    """Both windows use this one positive exit, including every time prefix."""
    x0 = 582508896072274126537727430285749369726
    previous = 388339264048182751025151620190499579817
    require(previous % 4 == 1 and (3 * previous + 1) // 2 == x0,
            'original positive odd-run exit of depth one')
    c = x0 + 1
    x = x0
    odd = even = 0
    partial = Fraction(0)
    even_product = odd_product = Fraction(1)
    seen = set()
    coefficients = [0] * rec['N']
    word = [b for l in range(rec['N']) for b in ([0, 1] if l in SUPPORT else [1])]
    for b in word:
        require(x > 0 and x not in seen and x % 2 == b, 'same distinct positive source prefix')
        seen.add(x)
        if b:
            odd_product *= Fraction(3 * x + 1, 3 * x)
            x = (3 * x + 1) // 2
            odd += 1
        else:
            partial += Fraction(2 ** (even + odd), 3 ** odd)
            even_product *= Fraction(x + 2, x + 1)
            coefficients[odd] += 1 << even
            x //= 2
            even += 1
        require(c + partial == Fraction(2 ** (even + odd) * (x + 1), 3 ** odd),
                'literal identity at every complete time prefix')
        require(c + partial == c * even_product, 'even-chart exact source product')
        require(even_product ** 2 <= even + 1, 'distinct-even square bound')
        require(c + partial == x0 * odd_product * Fraction(x + 1, x),
                'odd-chart exact source product')
        require(odd_product ** 6 <= Fraction(4, 3) ** 6 * max(odd, 1),
                'distinct-odd sixth-power bound')
    require([l for l, v in enumerate(coefficients) if v] == rec['supports'],
            'no omitted internal even letter')
    require(all(coefficients[s] == 1 << i for i, s in enumerate(rec['supports'])),
            'complete literal coefficient weights')
    a = [evaluate([-v for v in r[:rec['n']]], rec['n'])]
    a += [evaluate(v, rec['n']) for v in q]
    value = sum(v * (-c) ** j for j, v in enumerate(a))
    require(value != 0 and value % (1 << rec['N']) == 0, 'nonzero fixed-source contact')
    require((value + (1 << (rec['n'] - 1)) * r[rec['n'] - 1]) % 3 == 0,
            'head congruence on the original source')
    valuation = (abs(value) & -abs(value)).bit_length() - 1
    expected = {112: (124, 596, 890383), 94: (104, 591, 156342)}
    specialized = sum(abs(v) for row in q for v in row)
    require((valuation, abs(value).bit_length(), specialized) == expected[rec['N']],
            'exact contact, size and specialization norm')
    return {'n': rec['n'], 'N': rec['N'], 'paid_l1': rec['paid_l1'],
            'specialized_l1': specialized, 'v2_value': valuation,
            'value_bits': abs(value).bit_length(), 'exit': x0, 'endpoint': x}


def graded_tests():
    cols, rows, _ = formal_matrix(48, 112, 2, SUPPORT)
    require((len(rows), len(cols)) == (758, 564), 'complete cap-two matrix dimensions')
    require(nmod_mat(rows, 3).rank() == 564, 'cap-two exact zero-kernel control')
    results = []
    expected = {'irregular_long.json': (48, 112, 4, 1477031),
                'irregular_normal.json': (48, 94, 2, 267502),
                'unit_small.json': (32, 74, 2, 1366)}
    for filename in ('irregular_long.json', 'irregular_normal.json', 'unit_small.json'):
        rec = json.loads((HERE / 'assets' / filename).read_text())
        require(tuple(rec[k] for k in ('n', 'N', 'L', 'paid_l1')) == expected[filename],
                'exact named formal witness domain and price')
        if filename == 'unit_small.json':
            literal_support = [i for i, c in enumerate(unit_coefficients(rec['N'])) if c]
        else:
            literal_support = [s for s in SUPPORT if s < rec['N']]
        require(rec['supports'] == literal_support, 'reconstructed literal word for each witness')
        q, r = paid_witness(rec)
        if filename == 'irregular_normal.json':
            c = [0] * rec['N']
            for i, s in enumerate(rec['supports']):
                c[s] = 1 << i
            m = rec['n'] - 1
            require(nmod_mat([[c[1 + a + b] for b in range(m)]
                              for a in range(m)], 3).rank() == m,
                    'irregular shorter contact is a normal order')
        if filename != 'unit_small.json':
            results.append(same_source(rec, q, r))
        else:
            require(rec['paid_l1'] == 1366, 'small unit paid formal witness')
    return results


def control_tests():
    y = -3
    partial = Fraction(0)
    c = []
    for l in range(200):
        digit = 1 if y % 2 else 2
        c.append(digit)
        y = 3 * (y - digit) // 2
        partial += digit * Fraction(2, 3) ** l
        require(partial + Fraction(2, 3) ** (l + 1) * y == -3,
                'nonrational positive control exact telescoping')
    require(c[2] < 4, 'positive rational-value control is not literal')
    for n in (14, 24, 32, 48, 65):
        m = n - 1
        require(nmod_mat([[c[1 + r + t] for t in range(m)] for r in range(m)], 3).rank() == m,
                'positive control has the retained normal orders')
    # The long dual direction is perpendicular to a head of norm one.
    n, contact = 50, 90
    coeff = [0] * (contact + 1)
    for a, v in ((0, 1), (2, 2), (50, 4), (52, 8)):
        coeff[a] = v
    long = [0] * (n - 1)
    for a in range(0, 40, 2):
        long[a] = (-2) ** (a // 2)
    long[48] = -2
    basis = [long] + [[int(a == j) for a in range(n - 1)] for j in range(40, 48)]
    matrix = [[coeff[l - a] for a in range(n - 1)] for l in range(n, contact)]
    require(all(all(sum(x * y for x, y in zip(row, v)) == 0 for row in matrix)
                for v in basis), 'literal character kernel equations')
    require(nmod_mat(matrix, 3).rank() == n - 1 - len(basis), 'literal full kernel rank')
    heads = [sum(coeff[n - 1 - a] * v[a] for a in range(n - 1)) for v in basis]
    require(heads == [0] * 8 + [2], 'selected head avoids the long direction')
    require(sum(x * x for x in long) > 2 ** 38, 'exponentially shorter unselected dual vector')
    return {'control_digits': len(c), 'literal_dual_norm_squared_inverse': sum(x * x for x in long)}


def profile_tests():
    def height(s):
        total = 0
        for j in range(s.bit_length()):
            lo, hi = 1 << j, min(s, 1 << (j + 1))
            if hi > lo:
                total += (hi - lo) * (1 if j % 2 == 0 else 3)
        return total // 8

    s = i = 0
    records = []
    while s <= 1 << 30:
        d, following = (i + 4) ** 2, (i + 5) ** 2
        r = height(s + following) - height(s)
        require(r > 0 and 3 * following > 2 * r, 'even times dominated by next anchor')
        require(3 * (following - d) < 2 * (d + r), 'strictly decreasing anchor scores')
        require(3 * following - 2 * r > d, 'all positional pd depths tend upwards')
        records.append((s, height(s)))
        s += following
        i += 1
    bounds = []
    for k in range(12, 30):
        u, v = 1 << (k - 1), 1 << k
        require(abs(abs(height(v) - 2 * height(u)) - Fraction(v, 12)) <= 3,
                'exact dyadic curvature within floor error')
        s, e = max((pair for pair in records if pair[0] <= u), key=lambda pair: pair[0])
        t, f = max((pair for pair in records if pair[0] <= v), key=lambda pair: pair[0])
        bound = Fraction(abs(t * e - s * f), s + t)
        bounds.append([k, bound.numerator, bound.denominator])
    return {'blocks': len(records), 'two_point_bounds': bounds}


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    summary = Checker()
    results = {}
    try:
        for name, run in [('linear_images', linear_images), ('graded', graded_tests),
                          ('controls', control_tests), ('profiles', profile_tests)]:
            print(f'checking {name}', flush=True)
            results[name] = run()
        summary.check('all exact normal-form obligations', checks.passed)
    except (ArithmeticError, ValueError, RuntimeError) as error:
        summary.check('normal-form evidence completed', False, str(error))
    output = HERE.parent / 'output'
    output.mkdir(exist_ok=True)
    (output / 'normal.json').write_text(json.dumps(results, indent=2) + '\n')
    print(checks.summary())
    return summary.finish()


if __name__ == '__main__':
    sys.exit(main())
