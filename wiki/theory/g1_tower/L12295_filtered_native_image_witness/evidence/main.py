"""Check native product images, complete fibers and source-quantifier controls.

Domain: one retained positive source with 1000 literal coefficients, native
orders 40 and 48, six cycle/exit controls, the source-28 transfer example,
three formal full-rank counterexamples, and the periodic clearance example.
Arithmetic: exact integers, rational numbers and python-flint matrices.
Checks: source replay; every selected scalar contact and admissible product;
full image HNF, rank and index; saturated native and zero-image kernels;
an explicit integral product combination; complete same-order digit repair;
an exact real orthogonal projection; profile divisors and all original values.
No discovery search or cached PASS result is used. Lattice-reduction results
are upper bounds; directional stationarity is not a global integer minimum.
Run from the repository root:
  uv run --no-sync python wiki/theory/g1_tower/L12295_filtered_native_image_witness/evidence/main.py
The --quick option checks the same domain. Expected runtime: under two minutes.
The checks do not establish a cofinal price bound or an actual divergent H1 orbit.
"""

import json
import math
import sys
from fractions import Fraction
from pathlib import Path

from flint import fmpq_mat, fmpz_mat

from tools import Checker, evidence_parser
from util.native import (
    Contact, balanced_digits, convolution, generators, image, make_library,
    mass, multiply_linear, nominal_generators, norm, orbit_series, profile,
    row_hnf, value,
)

ASSETS = Path(__file__).resolve().parent / 'assets'


def load(name):
    return json.loads((ASSETS / (name + '.json')).read_text())


def scalar_residual(a, b, coefficients, length):
    result = convolution(b, coefficients, length)
    for i, x in enumerate(a[:length]):
        result[i] += x
    return result


def check_source(check):
    record = load('literal_source')
    word, odd, j = [], 0, 0
    while odd < 2000:
        d = (j + 1).bit_length() - 1 + 10
        shallow = d // 4
        count = d + shallow
        evens = (3**count).bit_length() - 1 - count - 1 - j % 2
        word += [1] * d + [bit for _ in range(shallow) for bit in (0, 1)]
        word += [0] * (evens - shallow)
        odd += count
        j += 1
    a, b = 1, 0
    for t, bit in enumerate(word):
        if bit:
            a, b = 3 * a, 3 * b + 2**t
    modulus = 2**len(word)
    start = (-b * pow(a, -1, modulus)) % modulus or modulus
    check.check('fixed positive source and full word',
                start > 0 and start == record['x0'] and start + 1 == record['C']
                and word == record['word'] and record['C'].bit_length() == 2953)
    x = start
    parities = []
    for _ in word:
        parities.append(x % 2)
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    check.check('actual shortcut parity replay', parities == word)
    check.check('all 1000 literal coefficients from the same source',
                len(record['c']) == 1000 and orbit_series(start, 1000) == record['c'])
    return record['c'], record['C']


def check_transfer(check):
    r = load('source_quantifier')
    c, n, source = r['c'], r['n'], r['C']
    contact = Contact(c, n)
    q = contact.vector(r['full_Q'])
    check.check('source-28 literal orbit and full contact',
                source == 28 and n == 43 and orbit_series(27, len(c)) == c
                and not any(contact.residual(r['full_Q']))
                and contact.full(q) == r['full_Q'] and norm(q) == 3)
    check.check('source-28 original image', image(r['full_Q'], n) == r['image']
                == [-28 * 3**41, -3**41, 0, 0, 0])
    mu = profile(c, n)
    check.check('source-28 root and candidate-source escape',
                value(r['image'], source) == 0 and value(r['image'], 2) != 0)
    check.check('source-28 exact consumer allowance exceeds cost three',
                mu == 96 and 3 * 3**42 * mass(c, source, n) < 2**mu)
    x, odd = 27, 0
    for _ in range(70):
        if x % 2:
            x = (3 * x + 1) // 2
            odd += 1
        else:
            x //= 2
    check.check('source-28 eventual rational tail', x == 1 and odd == 41
                and all(c[i] == 2 * c[i - 1] for i in range(43, len(c))))


def check_formal_counters(check):
    for v in (1, 2, 4):
        d, n = 10 * v, 40 * v + 2
        k, exponent = n - 1, n
        order = 2 * k
        following = 2 * exponent + order + 10 * v
        amplitude = 2 * (2**exponent - 1)
        c = [0] * (order + 3)
        c[d], c[k] = 1, amplitude
        h = fmpz_mat([[c[i + j + 1] for j in range(k)] for i in range(k)])
        check.check(f'formal counter V={v} normal Hankel',
                    int(h.det()) == (-1)**(k * (k - 1) // 2) * amplitude**k)
        check.check(f'formal counter V={v} clearance and certificate cutoff',
                    k >= 2 * d and following > order
                    and 3 * (k - d) - 2 > 5 * v
                    and 3 * following - 2 * exponent > 5 * v)
        check.check(f'formal counter V={v} exact profile and allowance below one',
                    profile(c, n) == order + 1
                    and 2**(order + 1) < 3**k * mass(c, 2, n))


def check_carry(check):
    word = [1] * 10 + [0, 1] + [0] * 6
    length, seed = len(word), Fraction(176123, 84997)
    x, seen = seed, []
    for _ in word:
        if x.denominator % 2 == 0:
            raise ValueError('periodic rational parity has an even denominator')
        bit = x.numerator % 2
        seen.append(bit)
        x = (3 * x + 1) / 2 if bit else x / 2
    check.check('periodic rational source and parity', seen == word and x == seed)
    depth = []
    repeated = word * 3
    for t in range(2 * length):
        a = 0
        while repeated[t + a]:
            a += 1
        depth.append(a)
    scores = [3 * d - 2 * t for t, d in enumerate(depth)]
    pd = [t for t in range(length) if scores[t] == max(scores[t:])]
    clearance = lambda t: max(0, max(scores[s] + 2 * t for s in range(t, 2 * length)))
    check.check('periodic pd depths exceed two', [depth[t] for t in pd] == list(range(10, 2, -1)))
    check.check('periodic carried clearance skips the shallow anchor',
                clearance(10) == 14 and clearance(12) == 18
                and 3 * depth[11] - 2 == 1 and 18 - 2 * (1 + 1) == 14)


def check_adjacent(coefficients, check):
    for r in load('adjacent_relations'):
        m = r['m']
        pairs = [r['previous_contact'], r['contact'], r['next_contact']]
        for order, (a, b) in zip((m - 1, m, m + 1), pairs, strict=True):
            check.check(f'adjacent m={m} full scalar contact {order}',
                        len(a) <= order and len(b) <= order - 1 and any(b)
                        and not any(scalar_residual(a, b, coefficients, 2 * order - 2)))
        determinants = []
        for order, left, right in zip((m - 1, m), pairs, pairs[1:]):
            cross = [a - b for a, b in zip(
                convolution(left[0], right[1], 2 * order - 1),
                convolution(right[0], left[1], 2 * order - 1), strict=True)]
            check.check(f'adjacent m={m} monomial determinant {order}', not any(cross[:-1]))
            determinants.append(cross[-1])
        previous, current = determinants
        floor = abs(previous) // math.gcd(previous, current)
        check.check(f'adjacent m={m} all denominator factors',
                    previous == r['previous_determinant'] and current == r['determinant']
                    and floor == r['denominator_lower_bound'])
        columns = []
        for (a, b), shift in ((pairs[2], 0), (pairs[1], 0), (pairs[1], 1), (pairs[0], 2)):
            columns.append(([0] * shift + a + [0] * (m + 2))[:m + 2]
                           + ([0] * shift + b + [0] * (m + 2))[:m + 2])
        relations = r['relations']
        check.check(f'adjacent m={m} primitive complete relation',
                    len(relations) == 1 and math.gcd(*relations[0]) == 1
                    and fmpz_mat(columns).rank() == 3
                    and not any((fmpz_mat(relations) * fmpz_mat(columns)).tolist()[0]))
        check.check(f'adjacent m={m} stated denominator obstruction',
                    floor == 12534817681 if m == 12 else floor.bit_length() == 431)


def check_library(coefficients, n, library, check):
    for i, row in enumerate(library):
        residual = scalar_residual(row['A'], row['B'], coefficients, 2 * n - 1)
        first = next((a for a, x in enumerate(residual) if x), 2 * n - 1)
        check.check(f'library n={n} factor {i}', first == row['contact_at_least']
                    and max(len(row['A']), len(row['B'])) - 1 == row['degree'])


def check_native(coefficients, source, scalars, check):
    n = 48
    contact = Contact(coefficients, n)
    record = load('native_bases')
    native, zero = fmpz_mat(record['native_basis']), fmpz_mat(record['zero_basis'])
    matrix = fmpz_mat(contact.rows)
    images = [contact.image(row) for row in record['native_basis']]
    for label, basis, rank in (('native', native, 142), ('zero-image', zero, 137)):
        diagonal = basis.snf()
        check.check(label + ' complete primitive lattice',
                    basis.nrows() == rank and basis.rank() == rank
                    and all(diagonal[i, i] == 1 for i in range(rank))
                    and matrix * basis.transpose() == fmpz_mat(matrix.nrows(), rank))
    check.check('native exact nullity and image rank',
                188 - matrix.rank() == 142 and fmpz_mat(images).rank() == 5)
    check.check('complete zero-image kernel',
                all(not any(contact.image(row)) for row in record['zero_basis']))
    native_image = row_hnf(images)
    native_det = abs(int(fmpz_mat(native_image).det()))
    check.check('full native original-value content',
                math.gcd(*(value(row, source) for row in images)) == 2**105)
    library = make_library(coefficients, scalars, n)
    check_library(coefficients, n, library, check)
    rows = generators(coefficients, n, library)
    gm = fmpz_mat(rows)
    check.check('all filtered contacts retain the complete head',
                len(library) == 35 and len(rows) == 1603
                and gm * matrix.transpose() == fmpz_mat(1603, matrix.nrows()))
    witness = load('filtered_coordinates')
    chosen = [rows[i] for i in witness['independent_rows']]
    columns = witness['projection_columns']
    square = fmpz_mat([[row[j] for j in columns] for row in chosen])
    restore = square.solve(fmpz_mat(chosen))
    projected = fmpz_mat([[row[j] for j in columns] for row in rows])
    check.check('filtered full rational rank 132',
                len(chosen) == len(columns) == 132 and int(square.det()) != 0
                and fmpq_mat(projected) * restore == fmpq_mat(gm))
    filtered_images = [contact.image(row) for row in rows]
    hi = row_hnf(filtered_images)
    det = abs(int(fmpz_mat(hi).det()))
    check.check('complete filtered original image has native index two',
                hi == witness['image_hnf'] and det == 2 * native_det)
    check.check('chosen independent coefficient submodule has the same image',
                row_hnf([contact.image(row) for row in chosen]) == hi)
    selected_q = contact.vector(witness['selected_Q'])
    coordinates = square.transpose().solve(fmpz_mat([[selected_q[j]] for j in columns]))
    check.check('chosen coefficient submodule explicit price-6016 upper bound',
                all(x.denominator == 1 for row in coordinates.tolist() for x in row)
                and coordinates.transpose() * fmpq_mat(chosen) == fmpq_mat([selected_q])
                and contact.full(selected_q) == witness['selected_Q'] and norm(selected_q) == 6016
                and value(contact.image(selected_q), source) != 0)
    check.check('filtered complete original-value content and profile',
                math.gcd(*(value(row, source) for row in filtered_images)) == 2**105
                and profile(coefficients[:120], n) == 102)
    orders, nominal = nominal_generators(scalars, n)
    nominal_images = [contact.image(row) for row in nominal]
    nominal_det = abs(int(fmpz_mat(row_hnf(nominal_images)).det()))
    signed = {tuple(row) for row in rows} | {tuple(-a for a in row) for row in rows}
    check.check('all 588 nominal products retained without saturation',
                len(nominal) == 588 and all(tuple(row) in signed for row in nominal))
    check.check('nominal complete image index and value content',
                nominal_det == 840479776858391445504 * native_det
                and math.gcd(*(value(row, source) for row in nominal_images)) == 2**105)
    combination = load('nominal_combination')
    q = load('image_fiber')['original_q']
    check.check('explicit integral product combination costs 2560',
                combination['orders'] == orders and norm(q) == 2560
                and (fmpz_mat([combination['coefficients']]) * fmpz_mat(nominal)).tolist()[0] == q)
    return contact, zero


def check_fiber(contact, zero, source, check):
    record = load('image_fiber')
    q, full = record['original_q'], record['original_Q']
    check.check('original complete contact, coefficients and nonzero value',
                contact.full(q) == full and not any(contact.residual(full))
                and image(full, 48) == record['original_J']
                and value(record['original_J'], source) != 0
                and value(record['original_J'], source) % 2**105 == 0)
    digits = [balanced_digits(v, 47 if j == 0 else 46, 47)
              for j, v in enumerate(record['original_J'])]
    digits = [p + [0] * (48 - len(p)) for p in digits]
    residual = contact.residual(digits)
    check.check('bounded digit section has price 56 but fails at degree 30',
                digits == record['digit_Q'] and image(digits, 48) == record['original_J']
                and norm(contact.vector(digits)) == 56
                and next(i for i, x in enumerate(residual) if x) == 30)
    correction = record['integral_correction_Q']
    restored = [[a + b for a, b in zip(p, convolution([-2, 3], r, 48), strict=True)]
                for p, r in zip(digits, correction, strict=True)]
    check.check('complete integral repair at the same order 94',
                all(len(p) <= 47 for p in correction)
                and all(not p[46] for p in correction[1:])
                and sum(norm(p) for p in correction[1:]) == 2238
                and restored == full and not any(contact.residual(restored)))
    w = fmpq_mat([record['real_projected_q']])
    coordinates = fmpq_mat([[x] for x in record['zero_projection_coordinates']])
    check.check('whole-image exact orthogonal quotient representative',
                w == fmpq_mat([q]) - coordinates.transpose() * fmpq_mat(zero)
                and fmpq_mat(zero) * w.transpose() == fmpq_mat(zero.nrows(), 1))
    squared = (w * w.transpose())[0, 0]
    check.check('whole-image exact real squared norm',
                str(squared) == record['real_price_squared'] and 0 < squared < 1)
    stationary = True
    for basis_vector in zero.tolist():
        points = sorted((Fraction(-a, int(b)), abs(int(b)))
                        for a, b in zip(q, basis_vector, strict=True) if b)
        total, partial = sum(weight for _, weight in points), 0
        for t, weight in points:
            partial += weight
            if 2 * partial >= total:
                break
        floor = t.numerator // t.denominator
        stationary &= all(norm([a + shift * int(b) for a, b in zip(q, basis_vector, strict=True)])
                          >= 2560 for shift in (floor, floor + 1))
    check.check('stationary in every retained full-kernel basis direction only', stationary)


def check_other_orders(coefficients, source, scalars, check):
    library = make_library(coefficients, scalars, 40)
    rows = generators(coefficients, 40, library)
    contact = Contact(coefficients, 40)
    images = [contact.image(row) for row in rows]
    q = [0] * len(contact.columns)
    q[contact.columns.index((4, 38))] = 1
    check.check('order 40 enlarged image and price-one contact',
                len(rows) == 923 and q in rows and fmpz_mat(images).rank() == 5
                and value(contact.image(q), source) == 3 * 2**38 * source**4
                and math.gcd(*(value(row, source) for row in images)) == 2**78
                and profile(coefficients[:120], 40) == 78)
    controls = load('controls')
    check.check('all six native cycle and exit controls',
                {(r['name'], r['n']) for r in controls}
                == {('positive_cycle', 5), ('positive_cycle', 8),
                    ('negative_cycle', 5), ('negative_cycle', 8), ('exit62', 8), ('exit62', 12)})
    for r in controls:
        c, n, source = r['c'], r['n'], r['C']
        check.check(f'{r["name"]} n={n} literal source', orbit_series(source - 1, len(c)) == c)
        check_library(c, n, r['library'], check)
        rows = generators(c, n, r['library'])
        contact = Contact(c, n)
        images = [contact.image(row) for row in rows]
        values = [value(row, source) for row in images]
        check.check(f'{r["name"]} n={n} every generated contact',
                    not any(x for row in (fmpz_mat(rows) * fmpz_mat(contact.rows).transpose()).tolist() for x in row))
        if r['selected_Q'] is None:
            check.check(f'{r["name"]} n={n} whole generated module has source root', not any(values))
        else:
            q = contact.vector(r['selected_Q'])
            expected = 6 if source == -9 else (3 if n == 8 else 5)
            mu = profile(c[:120], n)
            check.check(f'{r["name"]} n={n} explicit upper price and divisor',
                        norm(q) == expected == r['selected_cost']
                        and contact.full(q) == r['selected_Q'] and not any(contact.residual(r['selected_Q']))
                        and value(contact.image(q), source) != 0
                        and all(v % 2**mu == 0 for v in values))


def check_scalar_power(coefficients, check):
    record = load('scalar_power')
    a, b, n, candidate = record['A'], record['B'], record['n'], record['candidate_C']
    check.check('large fourth power original scalar contact',
                record['m'] == 48 and len(a) <= 48 and len(b) <= 47
                and not any(scalar_residual(a, b, coefficients, 94)))
    full = [[1]]
    for _ in range(4):
        full = multiply_linear(full, a, b)
    full = [p + [0] * (n - len(p)) for p in full]
    contact = Contact(coefficients, n)
    original_image = image(full, n)
    check.check('large fourth power exact native image and full head',
                n == 189 and contact.full(contact.vector(full)) == full
                and not any(contact.residual(full)) and original_image == record['image'])
    scalar_value = value(image([a, b], 48), candidate)
    original_value = value(original_image, candidate)
    mu = profile(coefficients[:512], n)
    price = mass(coefficients, candidate, n)
    floor = Fraction(abs(original_value), 3**(n - 1)) / price
    allowance = Fraction(2**mu, 3**(n - 1)) / price
    check.check('entire fixed-image floor at the explicit comparison candidate',
                candidate == 1024 and original_value == scalar_value**4 and mu == 441
                and floor > 2**851 and allowance < 2**104)


def main():
    evidence_parser(__doc__).parse_args()
    sys.set_int_max_str_digits(0)
    check = Checker()
    coefficients, source = check_source(check)
    scalars = load('scalar_contacts')
    check.check('all selected scalar orders retained', set(scalars) == {str(m) for m in range(3, 49)})
    for m in range(3, 49):
        a, b = scalars[str(m)]
        check.check(f'scalar order {m} original caps and full contact',
                    len(a) <= m and len(b) <= m - 1 and any(b)
                    and math.gcd(*(a + b)) == 1
                    and not any(scalar_residual(a, b, coefficients, 2 * m - 2)))
    check_transfer(check)
    check_formal_counters(check)
    check_carry(check)
    check_adjacent(coefficients, check)
    check_scalar_power(coefficients, check)
    contact, zero = check_native(coefficients, source, scalars, check)
    check_fiber(contact, zero, source, check)
    check_other_orders(coefficients, source, scalars, check)
    return check.finish()


if __name__ == '__main__':
    sys.exit(main())
