"""Exact finite evidence for concave clocks and suffix-period shadow height.

From the repository root:
uv run --no-sync python wiki/research/g2_native_remainder/height_suppliers/evidence/main.py

Default: three fixed clock slopes on all binary prefixes through 18 blocks
and 544 retained longer inputs; joint shadow height on all prefixes through
12 blocks and 13 selected longer inputs; complete periodic controls, exact
facet comparisons, and finite tests of both conditional consumers.
Allow a few minutes. --quick reduces only the two exhaustive depths to
14 and 10. All arithmetic deciding obligations is integral or rational.
No check proves an all-length supplier or realizes an infinite ordinary source.
"""

from __future__ import annotations

import json
import random
from fractions import Fraction as Q
from pathlib import Path

from util import audit, concave, native, periodic, prices, selector
from util.obligations import require

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
INPUTS = json.loads((HERE / 'assets/native_words.json').read_text())


def bits(word):
    require(len(word) >= 2 and set(word) <= {'0', '1'}, 'binary input domain')
    return tuple(map(int, word))


def clock_prices(quick):
    depth = 14 if quick else 18
    tested = 0

    def check(word, original):
        u, v = native.clocks(word, original)
        require(u and v, 'nonempty comparable zero clocks')
        for a, b in ((4, 5), (5, 6), (6, 7)):
            debt = max(abs(b * y - a * x) for x, y in zip(u, v))
            require(2 ** (2 * debt) <= original**b, f'finite slope {a}/{b}')

    powers = [243**i for i in range(depth + 1)]
    inverses = [pow(p, -1, 128) for p in powers]
    stack = [(0, 0, ())]
    while stack:
        original, endpoint, word = stack.pop()
        n = len(word)
        if n >= 2:
            check(word, original)
            tested += 1
        if n == depth:
            continue
        for symbol, residue, deposit in ((0, 92, 172), (1, 40, 136)):
            lift = (residue - endpoint) * inverses[n] % 128
            new_original = original + (lift << (7 * n))
            new_endpoint = (243 * (endpoint + powers[n] * lift) + deposit) // 128
            stack.append((new_original, new_endpoint, word + (symbol,)))
    require(tested == 2 ** (depth + 1) - 4, 'complete clock-price cylinders')
    retained = HERE.parents[1] / 'evidence/assets/targeted_hb_cases.json'
    bank = json.loads(retained.read_text())
    require(len(bank) == 544, 'declared longer clock-price inputs')
    for row in bank:
        word = bits(row['bits'])
        require(native.source(word) == row['r'], 'retained ordinary source')
        check(word, row['r'])
    print(
        f'  three slopes: {tested} exhaustive prefixes and {len(bank)} retained inputs'
    )


def concave_certificates():
    rng = random.Random(91333)
    for _ in range(180):
        u, v, x, y = [], [], 0, 0
        for _ in range(rng.randrange(3, 22)):
            x += rng.randrange(1, 10)
            y += rng.randrange(1, 10)
            u.append(x)
            v.append(y)
        result = concave.hull_budget(u, v)
        budget = result['B']
        require(budget == concave.direct_budget(u, v), 'independent facet enumeration')
        require(concave.concave(u, v, 2 * budget), 'facet certificate is feasible')
        if budget > 0:
            require(
                not concave.concave(u, v, 2 * budget - Q(1, 100000)),
                'smaller facet budget fails',
            )
    require(len(INPUTS['facet_words']) == 24, 'declared ordinary facet bank')
    kinds = {}
    for word in INPUTS['facet_words']:
        word = bits(word)
        require(len(word) == 300, 'facet input length')
        original = native.source(word)
        u, v = native.clocks(word, original)
        result = concave.hull_budget(u, v)
        require(result['B'] <= Q(original.bit_length() - 1, 2), 'original price')
        kind = result['certificate']['kind']
        kinds[kind] = kinds.get(kind, 0) + 1
    require(kinds == {'lower_slope': 12, 'lower_secant': 12}, 'active ordinary facets')
    result = concave.ordinary_tests()
    require(
        result['tested'] == 60 and result['strict_concave_improvements'] == 20,
        'declared ordinary nonlinear-clock bank',
    )
    word = bits(INPUTS['nonlinear_word'])
    original = native.source(word)
    u, v = native.clocks(word, original)
    require(original.bit_length() - 1 == 2099, 'nonlinear witness original price')
    require(concave.minimum(concave.concave, u, v, 2099) == 173, 'nonlinear budget')
    require(concave.minimum(concave.affine, u, v, 2099) == 256, 'affine budget')
    require(
        concave.concave(u, v, 173, True)['scaled_hull']
        == [(0, 0), (1255, 1665), (2092, 1665)],
        'nonlinear hull witness',
    )
    formal = concave.word_tests()
    require(
        formal['formal_words'] == 81 and formal['pd_anchors'] == 33179,
        'formal consumers include their analytic infinite-tail bounds',
    )


def zero_lift_and_correlation():
    word = bits(INPUTS['zero_lift_word'])
    old, new = native.source(word[:-1]), native.source(word)
    require(old == new == 259769312342468814006639951016, 'zero-lift original')
    u, v = native.clocks(word[:-1], old)
    require((u[25], v[25]) == (90, 61), 'old forced endpoint')
    require(concave.hull_budget(u, v)['B'] == 11, 'old exact budget')
    u, v = native.clocks(word, new)
    require((u[27], v[27]) == (97, 63), 'new forced endpoint')
    require(concave.hull_budget(u, v)['B'] == Q(73, 5), 'new exact budget')
    for j in range(1, 12):
        first = [(i * i + 3 * i + 1) % 2 for i in range(14)]
        second = first[:]
        second[j] ^= 1
        x, y = native.source(first), native.source(second)
        delta = abs(x - y)
        require(
            (delta & -delta).bit_length() - 1 == 7 * j + 2,
            'first source-symbol difference',
        )
        x = (13 * x - (172 - 36 * first[0])) // 128
        y = (13 * y - (172 - 36 * second[0])) // 128
        for t in range(7 * j - 4):
            require(
                (x % 2 == y % 2) == (t < 7 * j - 5), 'first output parity difference'
            )
            x, y = native.step(x), native.step(y)


def word_and_sign_controls():
    first, second, starts = '', '', []
    for j in range(1, 61):
        starts.append(j)
        first += '0' * (15 * j) + ('1' * (10 * j) + '0') * 3 + '1' * (10 * j)
        second += '0' * (15 * j) + ('1' * (11 * j) + '0') * 3 + '1' * (11 * j)
    u = [t for t, letter in enumerate(first) if letter == '0']
    v = [t for t, letter in enumerate(second) if letter == '0']
    require(len(u) == len(v) == 27630, 'word control zero coverage')
    for i in range(1, len(u)):
        du, dv = u[i] - u[i - 1], v[i] - v[i - 1]
        require(du <= dv and 10 * dv <= 11 * du, 'word clock distortion')
    for j in starts:
        require(3 * 10 * j - 2 * 15 * j == 0, 'source anchor score')
        require(3 * 11 * j - 2 * 15 * j == 3 * j, 'output non-pd score')
    require(3**8 > 2**11, 'word source product growth')
    z, cycle = 4, []
    for _ in range(3):
        cycle.append(z)
        z = 3 * z // 2 if z % 2 == 0 else (z - 1) // 2
    require(cycle == [4, 6, 9] and z == 4 and 9 > 8, 'negative forcing control')
    require(256 - 5**5 == -2869, 'five multiplier remainder sign')


def rational_prices():
    require(2**539 > 3**339, '77/100 lies below the binary growth threshold')
    for n, expected in ((40, Q(333, 5)), (80, Q(652, 5)), (160, Q(246))):
        word = [i % 2 for i in range(n)]
        original, modulus = native.source(word), 128**n
        p, q = 65 * modulus - original, modulus - 1
        result = prices.verify(word, p, q)
        require(64 < Q(p, q) < 65, 'bounded positive real source')
        require(Q(result['B']) == expected > Q(7, 2), 'real-height price failure')
        require(result['product_half_height_pass'], 'finite product-height repair test')
    retained = INPUTS['rational_control']
    word = bits(retained['bits'])
    result = prices.verify(word, retained['p'], retained['d'])
    require(
        len(word) == 96 and result['real_interval'] == [2990, 2991],
        'positive projective witness',
    )
    require(max(retained['p'], retained['d']) < 2**376, 'projective height ceiling')
    require(
        result['critical_witness']
        == dict(k=189, U=664, V=274, lower_slope='77/100', deficit='5932/25'),
        'growth-slope price counterexample',
    )
    require(
        result['critical_slope_price_refuted'] and result['product_half_height_pass'],
        'projective failure and finite product repair',
    )
    u, v, x, y = [], [], 28, 14
    for t in range(500):
        if x % 2:
            u.append(t)
        if y % 2:
            v.append(t)
        x, y = native.step(x), native.step(y)
    require(
        (u[12], v[12]) == (45, 22) and x in (2, 3) and y in (2, 3),
        'ordinary convergent price counterexample',
    )


def periodic_controls():
    require(periodic.norm_checks() == 150, 'repeated-word norm test coverage')
    for first, lower, upper, threshold in (
        (0, '-627/25', '204/25', 19),
        (1, '-253/50', '1409/50', 11),
    ):
        result = periodic.periodic_case(first)
        require(
            (result['delta_min'], result['delta_max'], result['all_large_N_from'])
            == (lower, upper, threshold),
            'complete periodic and boundary certificate',
        )
    for word, quota, difference in (('01', 13, 10), ('10', 19, 8)):
        result = periodic.shadow_test(bits(word))
        require(
            result['actual_quota_time'] == quota
            and result['first_parity_difference'] == difference
            and not result['quota_clock_within_known_precision'],
            'illegal quota clock',
        )
    word = bits(INPUTS['rational_control']['bits'])
    result = periodic.shadow_test(word)
    require(
        result['actual_quota_time'] == 1076
        and result['first_parity_difference'] == 665
        and result['at_precision']['residual_denominator_exponent'] == 202,
        'long fixed-tail quota failure',
    )


def height_supplier(quick):
    depth, tested = (10 if quick else 12), 0
    largest_height = largest_denominator = Q(0)
    for n in range(2, depth + 1):
        for code in range(2**n):
            result = selector.selector([code >> j & 1 for j in range(n)])
            require(
                result['H'] <= result['r'] and result['D'] <= result['r'],
                'finite original-height supplier test',
            )
            largest_height = max(largest_height, Q(result['H'], result['r']))
            largest_denominator = max(largest_denominator, Q(result['D'], result['r']))
            tested += 1
    require(tested == 2 ** (depth + 1) - 4, 'complete shadow-price cylinders')
    require(
        largest_height == Q(43, 1175) and largest_denominator == Q(23, 940),
        'largest finite height and denominator ratios',
    )
    selected = []
    require(len(INPUTS['selected']) == 13, 'selected shadow bank coverage')
    for retained in INPUTS['selected']:
        result = selector.selector(bits(retained['bits']), True)
        for key in ('bits', 'r', 'R', 'D', 'H'):
            require(result[key] == retained[key], f'reconstructed shadow witness {key}')
        require(result['H'] <= result['r'], 'selected finite joint-height test')
        selected.append(result)
    fast, repaired = selected[3], selected[4]
    require(
        fast['N'] == 40
        and fast['r'].bit_length() == 280
        and fast['D'].bit_length() == 148
        and fast['D'] ** 2 > 115**2 * fast['r'],
        'square-root denominator price failure',
    )
    require(
        repaired['best']['L'] == 1
        and repaired['best']['initial_three_exponent'] == 183
        and repaired['best']['clearing_clock_within_precision'] == 470
        and repaired['best']['D'] == 115
        and repaired['T'] == 665,
        'adaptive suffix clock repair',
    )
    require(
        audit.state_identities(selected) == 13,
        'integer determinant and carry identities',
    )
    print(
        f'  shadow height: {tested} exhaustive prefixes and {len(selected)} selected inputs'
    )


def conditional_consumer():
    guards = audit.nonzero_guards()
    require(guards['periodic_words_checked'] == 510, 'all periods through eight blocks')
    require(
        [row['word'] for row in guards['denominator_thirteen_residues']]
        == ['0000011', '1000111', '0100001', '1111010'],
        'nonzero-shadow exceptions',
    )
    rng = random.Random(91388)
    banks = [
        bits(INPUTS['rational_control']['bits']),
        [rng.randrange(2) for _ in range(96)],
        [0] * 48 + [rng.randrange(2) for _ in range(48)],
    ]
    rows = [audit.audit(word) for word in banks]
    require(sum(row['neighbor_pairs'] for row in rows) == 282, 'close-shadow coverage')
    require(
        [row['shadow_changes'] for row in rows] == [29, 54, 27],
        'change inequality cases',
    )
    require(
        sum(row['aligned_one_runs'] for row in rows) == 4, 'aligned literal one-runs'
    )
    require(
        sum(row['large_K_cases'] for row in rows) > 0
        and sum(row['small_K_cases'] for row in rows) > 0,
        'both count-debt branches',
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    legs = [
        ('fixed clock prices, finite scope', lambda: clock_prices(args.quick)),
        (
            'concave hull, exact facets, and full-tail formal controls',
            concave_certificates,
        ),
        ('zero-lift failure and exact parity correlation', zero_lift_and_correlation),
        ('word distortion and arithmetic sign controls', word_and_sign_controls),
        ('positive rational and ordinary price counterexamples', rational_prices),
        (
            'periodic norms, all-length alternating boundary certificate, and quota failures',
            periodic_controls,
        ),
        (
            'finite suffix-height supplier and exact state identities',
            lambda: height_supplier(args.quick),
        ),
        (
            'conditional shadow consumer: close shadows and both one-run branches',
            conditional_consumer,
        ),
    ]
    for name, run in legs:
        try:
            run()
        except Exception as error:
            checker.check(name, False, str(error))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
