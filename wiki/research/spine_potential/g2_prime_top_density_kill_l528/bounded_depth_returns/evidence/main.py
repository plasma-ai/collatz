"""Exact finite evidence for bounded-depth returns and L1010--L1019.

Run from the repository root with ``uv run --no-sync python`` and this path.
Dependencies are Python's standard library, python-flint and the shared tools harness.
The default checks all declared ranges, including joint P5 counts through
dyadic band 64. No files are written. The entry-point page states the finite
scope; none of these checks proves an asymptotic height or empty-scale bound.
"""

from fractions import Fraction
from itertools import product
from math import gcd
from pathlib import Path
import json
import random

from tools import Checker, evidence_parser
from util.arithmetic import (
    block_word, carry, completion_checks, deep_anchor_checks, exact_pd,
    fixed_seed_controls, integral_root, module_checks, order_image,
    quadratic_drift_checks, seed, step, valuation,
)
from util.bilateral import (
    crt_cylinders, forward_cylinders, p5_future, p5_past, quadratic_word, targets,
)
from util.checks import require
from util.hankel import control_cycles, form
from util.return_checks import run as return_extension_checks


def return_checks():
    """Compare affine formulas with literal iteration on all short words."""
    count = 0
    for length in range(1, 10):
        for word in product((0, 1), repeat=length):
            for a, b in ((3, 1), (3, -1), (5, 1)):
                n = seed(word, a, b) + (1 << length)
                x = n
                for bit in word:
                    require(x % 2 == bit, 'literal parity realizes the prescribed word')
                    x = step(x, a, b)
                odds, deposit = sum(word), carry(word, a)
                even_deposit = (a - 2) * deposit + (1 << length) - a**odds
                z, zz = (a - 2) * n + b, (a - 2) * x + b
                require((1 << length) * x == a**odds * n + b * deposit,
                        'affine x return')
                require((1 << length) * zz == a**odds * z + b * even_deposit,
                        'complete transformed return')
                if z and zz:
                    d, e = valuation(z), valuation(zz)
                    require((1 << (length + e)) * (zz // (1 << e))
                            == a**odds * (1 << d) * (z // (1 << d)) + b * even_deposit,
                            'both endpoint banks')
                for split in range(length + 1):
                    left, right = word[:split], word[split:]
                    require(deposit == a**sum(right) * carry(left, a)
                            + (1 << split) * carry(right, a), 'ordered composition')
                count += 1
    return count


def lift_checks():
    """Check retained polynomial coefficients independently of the kernel solver."""
    path = Path(__file__).parent / 'assets' / 'integral_lifts.json'
    records = json.loads(path.read_text())
    for record in records:
        word = list(map(int, record['word']))
        m, p, q = record['M'], record['p'], record['q']
        require(len(word) == m, 'retained word length')
        pp, qq = record['P_integer_coefficients'], record['Q_integer_coefficients']
        require(len(pp) == p + 1 and len(qq) == q + 1, 'polynomial degree bounds')
        odd, coefficients = 0, []
        for bit in word:
            odd += bit
            coefficients.append(Fraction(bit, 3**odd))
        for k in range(m):
            value = sum(qq[i] * coefficients[k-i] for i in range(q + 1) if 0 <= k-i < m)
            require(value == (pp[k] if k <= p else 0), 'literal order equation')
        evaluated = (sum(v * 2**i for i, v in enumerate(qq)),
                     sum(v * 2**i for i, v in enumerate(pp)))
        content = gcd(*evaluated)
        aa, bb = (v // content for v in evaluated)
        precision = m - valuation(content)
        expected = record.get('normalized_pair', record.get('primitive_pair'))
        require([aa, bb] == expected, 'primitive evaluated pair')
        require(not integral_root(aa, bb), 'no positive integer zero')
        require(precision == record.get('normalized_precision', m), 'full even content loss')
        require((aa * seed(word) + bb) % (1 << precision) == 0, 'seed divisibility')
        require(content == record.get('total_evaluation_content', record['odd_content']),
                'complete evaluated content')
        require(max(abs(v).bit_length() for v in pp + qq) == record['lift_coefficient_height_bits'],
                'retained coefficient-height bound')
        narrow = order_image(word, p - 1, list(range(q + 1)))
        joint = order_image(word, p, list(range(q + 1)))
        require(narrow['image_rank'] == record['narrow_family']['image_rank'],
                'complete narrow-family image rank')
        if narrow['image_rank'] == 1:
            require(list(narrow['image_generator']) == record['narrow_family']['image_generator'],
                    'complete narrow-family generator')
        require(joint['index_in_seed_lattice'] == record['joint_family']['index_in_seed_lattice'],
                'complete joint-family index at each retained lift')
        completion = record.get('positive_pd_completion')
        if completion:
            n, x = completion['seed'], completion['seed']
            for bit in word:
                require(x % 2 == bit, 'positive completion parity')
                x = step(x)
            require(exact_pd(n, 0) and exact_pd(n, m), 'actual pd endpoint labels')
            d, e = valuation(n + 1), valuation(x + 1)
            old, new = (n + 1) // 2**d, (x + 1) // 2**e
            ee = carry(word) + 2**m - 3**sum(word)
            require([d, e, old, new, ee] == [completion[k] for k in
                    ('left_depth', 'right_depth', 'left_bank', 'right_bank', 'E')],
                    'retained endpoint arithmetic')
            require(2**(m+e) * new == 3**sum(word) * 2**d * old + ee,
                    'complete bank identity at retained lift')
    return len(records)


def nested_image_checks():
    rng = random.Random(5281010)
    sources = {
        'fixed_p5': block_word([rng.choice((2, 3)) for _ in range(50)]),
        'quadratic': quadratic_word(160),
        'deep': block_word([2] * 6 + [14] + [3, 2] * 20),
    }
    p5_indices = {36: 1102417, 50: 13419287807, 61: 88911836228,
                  72: 2206686056907773668, 86: 2715643523896811268383,
                  96: 120209464776694093647646009}
    displayed_surpluses = {36: (14, 17), 50: (11, 25), 61: (12, 30),
                           72: (9, 35), 86: (12, 43), 96: (7, 48)}
    count = 0
    for name, source in sources.items():
        ends = [i + 1 for i, bit in enumerate(source) if not bit]
        cuts = sorted({next(t for t in ends if t >= m) for m in (24, 36, 48, 60, 72, 84, 96)})
        for m in cuts:
            for extra in (0, 1, 2):
                q, p = m // 2, m - m // 2 + extra
                result = order_image(source[:m], p, list(range(q + 1)))
                if name == 'fixed_p5' and m in p5_indices and extra == 0:
                    require(result['index_in_seed_lattice'] == p5_indices[m], 'balanced image index')
                if name == 'fixed_p5' and m in p5_indices and extra == 1:
                    require(result['index_in_seed_lattice'] == (2 if m == 61 else 1),
                            'one extra degree image index')
                if name == 'fixed_p5' and m in displayed_surpluses and extra < 2:
                    require(result['best_candidate']['quality_strict_lower_bound']
                            == displayed_surpluses[m][extra], 'displayed bounded-search surplus')
                count += 1
    return count


def hankel_checks():
    rng = random.Random(5281010)
    cases = {
        'fixed_p5': block_word([rng.choice((2, 3)) for _ in range(60)]),
        'quadratic': quadratic_word(220),
        'deep': block_word([2] * 6 + [14] + [3, 2] * 30),
    }
    for n in (1, 27, 101):
        x, word = n, []
        for _ in range(220):
            word.append(x % 2)
            x = step(x)
        cases[str(n)] = word
    count = 0
    for name, word in cases.items():
        for s in (2, 3, 4, 5, 6, 8, 10, 12, 16, 20, 24, 32, 40, 48):
            result = form(word, s, int(name) if name.isdigit() else None)
            if name == 'fixed_p5' and s == 48:
                require((result['mu'], result['content_v2'], result['precision'], result['height_bits'])
                        == (0, 1, 93, 108), 'finite all-index height failure at s=48')
            if name == 'deep' and s == 32:
                require((result['precision'], result['height_bits']) == (58, 84),
                        'deep-excursion height failure at s=32')
            count += 1
    require(len(control_cycles()) == 2, 'both control cycles')
    return count


def descent_checks():
    chain = (604, 680, 1148, 1292)
    for z, zz, d in zip(chain, chain[1:], (2, 3, 2)):
        require(valuation(z) == d, 'past witness depth')
        require((3**d * z + 2**d) // 2**(d+1) == zz, 'past witness transition')
    require(targets(10)[1] == 7, 'dyadic band past target')
    require(p5_past(1292, 7) and not p5_past(1148, 7), 'past predicate fails descent')
    require(p5_past(1148, 5) and not p5_past(1148, 6), 'maximum past odd count is five')
    require(not p5_past(1020, 1) and not p5_past(604, 1), 'terminal past branches')
    require(not p5_future(1292, 11), 'counterexample does not pass joint predicate')
    require(valuation(1454) == 1, 'next anchor leaves P5')
    return True


def cylinder_checks(checks):
    table_future = {8: 0, 10: 0, 12: 2, 14: 0, 16: 2, 18: 2, 20: 6, 22: 3}
    for bits in range(3, 65):
        result = crt_cylinders(bits)
        checks.check(f'joint P5 count is zero in dyadic band {bits}', not result['both'])
        if bits <= 40:
            forward = forward_cylinders(bits)
            checks.check(f'CRT agrees with forward cylinders at band {bits}',
                         result['both'] == forward['both'])
            if bits in table_future:
                require(len(forward['future']) == table_future[bits], 'displayed forward count')
                require(sum(p5_past(z, 1) for z in forward['future']) == (2 if bits == 20 else 0),
                        'displayed one-past-block count')
            if bits <= 22:
                brute = [z for z in range(1 << bits, 1 << (bits+1), 4) if p5_future(z, bits+1)]
                checks.check(f'forward cylinders agree with literal integers at band {bits}',
                             brute == forward['future'])
        if bits == 64:
            require((result['nodes'], result['singleton_tests']) == (497679, 80989),
                    'declared recursion state and singleton-test counts')
    p5_past.cache_clear()


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checks = Checker()
    groups = (
        ('return identities and controls', return_checks),
        ('312 finite positive completions and 3765 pd labels', completion_checks),
        ('complete order images on five finite families', module_checks),
        ('four retained integral polynomial lifts', lift_checks),
        ('fixed integer seeds and cycle-root controls', fixed_seed_controls),
        ('quadratic-drift prefix through length 4096', quadratic_drift_checks),
        ('deep interior return with both endpoint banks', deep_anchor_checks),
        ('63 nested complete order images', nested_image_checks),
        ('84 Hankel forms and two cycle controls', hankel_checks),
        ('past-only descent counterexample with its scope check', descent_checks),
    )
    for name, check in groups:
        try:
            result = check()
            if name.startswith('312'):
                require(result['completions'] == 312 and result['retained_pd_checks'] == 3765,
                        'declared completion range')
            if name.startswith('four'):
                require(result == 4, 'all four retained integral lifts')
            if name.startswith('63'):
                require(result == 63, 'all 63 nested images')
            if name.startswith('84'):
                require(result == 84, 'all 84 Hankel forms')
            if name.startswith('deep interior'):
                first = result['first_returns'][0]
                require([first[key] for key in ('old_depth', 'new_depth', 'length', 'odd_count',
                                               'interior_max_depth', 'E')]
                        == [2, 3, 29, 23, 14, 190820622636], 'displayed deep-return arithmetic')
            checks.check(name, bool(result))
        except Exception as error:
            checks.check(name, False, f'{type(error).__name__}: {error}')
    try:
        cylinder_checks(checks)
    except Exception as error:
        checks.check('joint interval recursion completes its declared range', False,
                     f'{type(error).__name__}: {error}')
    return_extension_checks(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
