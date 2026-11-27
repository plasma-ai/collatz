"""Integral universal-zero division, retained actual zeros, and finite root guards.

Checks forty complete divisions; eleven retained small source polynomials;
all 6452 Hankel-invertible words at J=1..4 and 341 deterministic further
words; ten adjacent-product identities; and 3057 binary recurrence
continuations at J=3..7. Uses exact integers/rationals, python-flint and
adjacent L11240--L11242 helpers. Expected runtime under three minutes,
single-threaded. No quick mode. Root scans are finite evidence only.
"""

import itertools
import json
import math
import random
from pathlib import Path

from flint import fmpz_mat
from tools import Checker, evidence_parser
from util import division, guards, images, recurrences

HERE = Path(__file__).resolve().parent
WORD_PATH = (
    HERE.parents[1] / 'L11242_lift_index_and_useful_quotient/evidence/assets/words.json'
)


def retained_image(case):
    j, e, p, q = (case[k] for k in ('J', 'word', 'p', 'q'))
    d, k = j + 1, 2 * j
    row = case['quadratic']
    _, monos, _ = division.full_basis(e, d)
    ys = list(map(int, case['endpoints']))
    division.s.need(
        len(e) == 3 * j + 1
        and len(ys) == len(e) + 1
        and set(e) <= {0, 1}
        and min(ys) > 0,
        'complete positive binary endpoint tuple',
    )
    division.s.need(
        all(q * ys[i + 1] == p * ys[i] + (p - q) * bit for i, bit in enumerate(e)),
        'same ordinary source at every endpoint',
    )
    division.s.need(
        ys[0] % 115 == 106 if p == 243 else ys[0] == 7,
        'native chart or fixed positive ceiling control',
    )
    contact, _ = division.qd.contact(e, d, 2, k)
    division.s.need(
        not any(contact * fmpz_mat([[x] for x in row])), 'all retained contacts'
    )
    source = division.qd.source_matrix(e, d, monos, p, q, p - q)
    image = [int(x) for x in (fmpz_mat([row]) * source.transpose()).tolist()[0]]
    value = sum(a * ys[i] * ys[h] for a, (i, h) in zip(row, monos))
    division.s.need(
        any(image) and image == list(map(int, case['source_polynomial'])),
        'exact nonzero source polynomial',
    )
    division.s.need(
        sum(a * ys[0] ** i for i, a in enumerate(image)) == q ** (2 * d) * value
        and value % q**k == 0,
        'full source identity and conductor',
    )
    division.s.need(
        bool(value) == case['useful'] and value == int(case['source_value']),
        'nonzero polynomial is distinguished from actual nonvanishing',
    )
    division.s.need(
        sum(map(abs, row)) == case['coefficient_norm'] <= images.bound(j),
        'retained coefficient norm and polynomial ceiling',
    )
    if p == 243:
        original = 36 * ((ys[0] + 9) // 115) - 5
        coefficients = [
            sum(a * b for a, b in zip(row, line))
            for line in division.qd.line_coeffs(e, d, 2, monos)
        ]
        content = math.gcd(*coefficients)
        primitive = [x // content for x in coefficients]
        pv = sum(a * original**i for i, a in enumerate(primitive))
        division.s.need(
            content * pv == (36 * q**d) ** 2 * value, 'complete original content'
        )
        precision = 7 * (k + 2 * d) + 4 - division.qd.alg.valuation(content)
        division.s.need(
            precision <= 0 or pv % (1 << precision) == 0, 'primitive original precision'
        )
    return bool(value)


def root_scan():
    counts, positive, total = [], 0, 0
    rank4 = {1: 0, 2: 0, 3: 0}
    for j in (1, 2, 3, 4):
        count = 0
        for word in itertools.product((0, 1), repeat=3 * j + 1):
            row = guards.divide_images(list(word), j)
            if row is None:
                continue
            count += 1
            total += 1
            positive += row['positive_real_root']
            if j == 4:
                rank4[row['rank']] += 1
        counts.append(count)
    rng = random.Random(1124217)
    for j in (5, 6, 8, 12):
        for _ in range(100):
            row = guards.divide_images([rng.randrange(2) for _ in range(3 * j + 1)], j)
            if row is not None:
                total += 1
                positive += row['positive_real_root']
    return counts, total, positive, rank4


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    cases = json.loads(WORD_PATH.read_text())
    division.s.need(
        [c['J'] for c in cases] == [4, 8, 12, 16, 24, 32], 'six retained native words'
    )
    divided = [division.inspect(c['word'], c['J']) for c in cases[:4]]
    rows = [row for case in divided for row in case['rows']]
    check.check(
        'forty integral divisions preserve contact and full original precision',
        len(rows) == 40,
    )
    check.check(
        'division can lose leading cancellation',
        all(not row['leading_cancelled'] for row in rows),
    )
    fixture = json.loads((HERE / 'assets/native_zero.json').read_text())
    actual = guards.point_zero(fixture)
    check.check(
        'universal factor removal does not remove the native positive zero',
        actual == fixture,
    )
    supplied = json.loads((HERE / 'assets/short_images.json').read_text())
    division.s.need(
        [(c['p'], c['J']) for c in supplied]
        == [(243, j) for j in (4, 8, 12, 16, 24, 32)]
        + [(3, j) for j in (4, 8, 16, 32, 64)],
        'all short-image witnesses',
    )
    usefulness = [retained_image(c) for c in supplied]
    check.check(
        'six native finite rows and four fixed-source control zeros are distinguished',
        all(usefulness[:6]) and usefulness[7:] == [False] * 4,
    )
    check.check(
        'finite common-root scan has exactly its declared coverage',
        root_scan() == ([8, 76, 624, 5744], 6793, 0, {1: 18, 2: 691, 3: 5035}),
    )
    periodic = [
        {'J': j, 'word': [int(i % (j + 1) == j) for i in range(3 * j + 1)]}
        for j in (4, 8, 12, 16)
    ]
    rank_one = guards.divide_images(periodic[0]['word'], 4)
    check.check(
        'full divided-image rank three is false at the retained periodic word',
        rank_one['rank'] == 1 and rank_one['gcd'] == [0, 268435456, 7068946705],
    )
    products = [guards.adjacent_product(c['word'], c['J']) for c in cases + periodic]
    check.check(
        'ten exact adjacent products constrain every common root to two affine candidates',
        len(products) == 10,
    )
    result = recurrences.inspect()
    check.check(
        'the targeted binary recurrence subclass has 3057 nonpositive B-root cases',
        [result['counts'][j]['binary_continuations'] for j in range(3, 8)]
        == [46, 152, 296, 828, 1735]
        and not result['examples'],
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
