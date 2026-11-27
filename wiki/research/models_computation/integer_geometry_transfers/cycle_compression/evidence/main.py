"""Exact evidence for cycle-specific arithmetic compression and L5870--L5875.

From the repository root:
uv run --no-sync python wiki/research/models_computation/integer_geometry_transfers/cycle_compression/evidence/main.py

Default and --quick run the same finite checks: all eight native/rational
calibrations and all their 2/3-block to 1/2-block replacements; the modulo-21
decoder table; deletion bounds through 90 or 150 as specified in the research
page; shared-conductor pairs through 90; the complete 1819-letter rational
witness; all small swap pairs; and the stated short-necklace census through 18.
All arithmetic uses Python integers and Fraction. Runtime is normally below
two minutes. No network, private file, optional dependency, or cached output
is used. Required words are literal mathematical recipes in this entry point
and util/exact.py. Infinite conclusions rest on the retained proofs, not on
the finite count ranges. The source of the 1819-letter witness is rational.
No integer cycle exclusion beyond the stated template languages is checked.
Every failure remains active under python -O.
"""

from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
import sys

from tools import Checker, evidence_parser
from util.exact import (
    CALIBRATIONS, NEGATIVE_BLOCKS, affine, bits, conductor, has_double_zero,
    necklace, necklaces, orbit, parity_representative, point, primitive,
    require, rotations,
)


def partitions(length):
    seen = set()

    def visit(start, position, cuts):
        if position == start + length:
            key = frozenset(cut % length for cut in cuts)
            if key not in seen:
                seen.add(key)
                yield tuple(cuts)
            return
        for size in (2, 3):
            end = position + size
            if end <= start + length:
                following = cuts + [end] if end < start + length else cuts
                yield from visit(start, end, following)

    for start in range(length):
        yield from visit(start, start, [start])


def calibration_check():
    replacements = tuple(bits(text) for text in ('0', '1', '00', '01', '10', '11'))
    expected = (72, 180, 540, 12, 18, 99792, 1512, 1512)
    terminals = {(3, 1): necklace(bits('10')), (3, -1): bits('1'),
                 (5, 1): necklace(bits('11000'))}
    totals = []
    for (label, multiplier, unit, word, start), expected_pairs in zip(
            CALIBRATIONS, expected, strict=True):
        states = orbit(word, multiplier, unit)
        require(states[0] == start and min(states) > 0, label)
        require(len(primitive(word)) == len(word), 'source not primitive')
        pairs = survivors = terminal_strict = 0
        strict_nonterminal = set()
        for cuts in partitions(len(word)):
            for replacement in product(replacements, repeat=len(cuts)):
                pairs += 1
                target = sum(replacement, ())
                target_states = orbit(target, multiplier, unit)
                position = 0
                corrections = []
                for cut, block in zip(cuts, replacement, strict=True):
                    corrections.append(target_states[position] - states[cut % len(word)])
                    position += len(block)
                positive = min(target_states) > 0
                strict = len(primitive(target)) < len(word)
                terminal = necklace(target) == terminals[multiplier, unit]
                divisible = start.denominator % target_states[0].denominator == 0
                if positive and strict and all(
                        correction.denominator == 1 and correction.numerator % 21 == 0
                        for correction in corrections):
                    survivors += 1
                if positive and strict and terminal and start.denominator == 1:
                    require(all(correction.denominator == 1 for correction in corrections),
                            'integer sources and targets lack integer corrections')
                    terminal_strict += 1
                if positive and strict and divisible and not terminal:
                    strict_nonterminal.add(necklace(target))
        require(pairs == expected_pairs, f'partition count {label}: {pairs}')
        require(survivors == 0, f'modulo-21 calibration survivor: {label}')
        if start.denominator == 1 and label != '3+ terminal':
            require(terminal_strict > 0, f'missing native terminal control {label}')
        if multiplier == 3 and unit == 1 and start.denominator > 1:
            expected_nonterminal = {bits('001')} if start == F(19, 5) else set()
            require(strict_nonterminal == expected_nonterminal, label)
        totals.append(pairs)
    require(point(bits('001')) == F(4, 5), '19/5 target')
    require(point(bits('011011'), 3, -1) == 10, 'signed target')
    require(len(primitive(bits('011011'))) == 3, 'displayed versus least period')
    return f'partition/replacement counts {totals}; no modulo-21 survivor'


def terminal_table_check():
    expected = (
        (3, 7, 2, 6), (-1, 3, -4, 0), (0, 4, -3, 1), (-10, -6, -19, -15),
        (7, 15, 6, 14), (1, 9, -2, 6), (3, 11, 0, 8), (-11, -3, -20, -12),
        (4, 12, 1, 9), (-8, 0, -17, -9), (-6, 2, -15, -7), (-38, -30, -65, -57),
    )
    rows = []
    nonzero = []
    zeros = []
    for length in (2, 3):
        for word in product((0, 1), repeat=length):
            slope, numerator, scale = affine(word)
            row = tuple(scale * end - slope * start - numerator
                        for start, end in product((1, 2), repeat=2))
            rows.append(row)
            for (start, end), defect in zip(product((1, 2), repeat=2), row, strict=True):
                if defect:
                    nonzero.append(defect)
                else:
                    zeros.append((word, start, end))
    require(tuple(rows) == expected, 'terminal defect table')
    require(all(value % 21 for value in nonzero), 'nonzero multiple of 21')
    require(next(modulus for modulus in range(3, 100, 2)
                 if all(value % modulus for value in nonzero)) == 21, 'minimal modulus')
    for word, start, end in zeros:
        value = F(start)
        for bit in word:
            require(value.denominator == 1 and value.numerator % 2 == bit,
                    'zero-defect terminal path parity')
            value = (3 * value + 1) / 2 if bit else value / 2
        require(value == end, 'zero-defect endpoint')
    for length in range(1, 9):
        for word in product((0, 1), repeat=length):
            slope, numerator, scale = affine(word)
            require(numerator <= 3**length - 2**length, 'numerator maximum')
            for start, end in product((1, 2), repeat=2):
                require(abs(scale * end - slope * start - numerator)
                        <= 3**(length + 1) - 2**(length + 1), 'all-width defect bound')
    return '48 table entries; all words through width 8 for the general bound'


def deletion_check():
    for _, multiplier, unit, word, _ in CALIBRATIONS:
        states = orbit(word, multiplier, unit)
        for offset, value in enumerate(states):
            rotated = word[offset:] + word[:offset]
            for length in range(1, len(word)):
                retained = rotated[:length]
                target = point(retained, multiplier, unit)
                endpoint = states[(offset + length) % len(word)]
                denominator = conductor(retained, multiplier)
                require(target - value == F(2**length, denominator) * (endpoint - value),
                        'one-segment boundary formula')
                if value.denominator == endpoint.denominator == 1:
                    require((target.denominator == 1)
                            == ((endpoint - value).numerator % abs(denominator) == 0),
                            'one-segment integer criterion')
            for base in NEGATIVE_BLOCKS:
                for repeat in range(1, (len(word) - 1) // len(base) + 1):
                    block = base * repeat
                    if rotated[:len(block)] != block or not sum(rotated[len(block):]):
                        continue
                    retained = rotated[len(block):]
                    h = point(block, multiplier, unit)
                    z = point(retained, multiplier, unit)
                    d0, d1 = conductor(word, multiplier), conductor(retained, multiplier)
                    require(z - h == F(d0, 2**len(block) * d1) * (value - h),
                            'negative-block identity on native calibration')
                    if h.denominator == value.denominator == 1:
                        u = (value - h) / 2**len(block)
                        require(u.denominator == 1, 'original integer cylinder')
                        require((z.denominator == 1)
                                == (u.numerator % abs(d1 // gcd(d0, d1)) == 0),
                                'negative-block exact criterion')
    for block in NEGATIVE_BLOCKS:
        h = point(block)
        require(h.denominator == 1 and h < 0, 'negative dictionary fixed point')
        orbit(block)
        a, b = len(block), sum(block)
        delta = 3**b - 2**a
        for start, terminal in ((1, bits('10')), (2, bits('01'))):
            for repeats in range(1, 10):
                source = block + terminal * repeats
                d0 = conductor(source)
                if d0 <= 0:
                    continue
                d1 = 4**repeats - 3**repeats
                common = gcd(d0, d1)
                require(common <= delta, 'terminal cofactor bound')
                require((start - h).numerator % (d0 // common) != 0,
                        'primitive negative-block terminal counterexample')
                require(point(source).denominator > 1, 'terminal source is integral')
                if d0 > delta * (start - h):
                    break
            else:
                raise ArithmeticError('terminal finite tail bound was not reached')
    # Genuine joint cancellation with coprime conductors, at the native unit.
    source = bits('1110000')
    target = bits('11000')
    states = orbit(source, 5, 1)
    zs = orbit(target, 5, 1)
    require(conductor(source, 5) == 3 and conductor(target, 5) == 7, 'native conductors')
    require((states[1], states[5], states[4], states[0]) == (33, 52, 104, 13),
            'joint deletion endpoints')
    require((zs[0] - states[1], zs[3] - states[5]) == (-32, -48),
            'simultaneous integer corrections')
    require(point(source[1:], 5, 1) == F(7, 39), 'single deletion 0')
    require(point(source[:4] + source[5:], 5, 1) == F(-39, 61), 'single deletion 4')
    require(point(source) == F(19, 101) and point(target) == F(5, 23),
            'literal coefficient-3 replay')
    return 'all native one-segment and dictionary deletions; all primitive terminal cases'


def size_bounds_check():
    single = 0
    run_count = 0
    run_exceptions = []
    prefix_count = 0
    prefix_exceptions = []
    for n in range(3, 151):
        for k in range(2, n):
            if not 3**k < 2**n <= 4**k:
                continue
            d0 = 2**n - 3**k
            if d0 == 1:
                continue
            if n <= 90:
                d1 = 2**(n - 1) - 3**(k - 1)
                maximum = 3**(k - 1) + 2**(n - k + 1) * (3**(k - 1) - 2**(k - 1))
                require(maximum < d0 * (2 * d1 - 1), 'single-odd bound')
                single += 1
            for length in range(1, k):
                d1 = 2**(n - length) - 3**(k - length)
                common = gcd(d0, d1)
                maximum = (3**(k - length) * (3**length - 2**length)
                           + 2**(n - k + length)
                           * (3**(k - length) - 2**(k - length)))
                run_count += 1
                threshold = 2**length * d0 * (d1 // common)
                if maximum + d0 >= threshold:
                    run_exceptions.append((n, k, length))
                positive_multiple = 1 // (d0 // common) + 1
                require(maximum + d0 < threshold * positive_multiple,
                        'whole-odd-run positive integral size bound')
            if n > 90 or 2**n == 4**k:
                continue
            for base in NEGATIVE_BLOCKS:
                h = point(base)
                for repeat in range(1, (n - 1) // len(base) + 1):
                    a, b = len(base) * repeat, sum(base) * repeat
                    if b >= k or n - a < k - b:
                        continue
                    block = base * repeat
                    d1 = 2**(n - a) - 3**(k - b)
                    require(d1 > 0, 'retained negative-block conductor')
                    common = gcd(d0, d1)
                    maximum = (3**(k - b) * affine(block)[1]
                               + 2**(n - k + b) * (3**(k - b) - 2**(k - b)))
                    upper = F(maximum - h * d0, 2**a * d0)
                    positive_multiple = int((-h) // (d0 // common)) + 1
                    prefix_count += 1
                    if upper >= (d1 // common) * positive_multiple:
                        prefix_exceptions.append((n, k, block))
    require(single == 557 and run_count == 84036 and prefix_count == 67363,
            'bounded count totals')
    require(run_exceptions == [(5, 3, 2), (8, 5, 4)], 'odd-run exceptions')
    require({(n, k, block) for n, k, block in prefix_exceptions}
            == {(8, 5, block) for block in rotations(bits('110'))}, 'prefix exceptions')
    suffixes = tuple(word for word in product((0, 1), repeat=5) if sum(word) == 3)
    require(len(suffixes) == 10, 'exceptional suffix count')
    for _, _, block in prefix_exceptions:
        for suffix in suffixes:
            require(point(block + suffix).denominator == 13
                    and point(suffix).denominator == 5, 'exceptional suffix denominator')
    return f'{single} single-odd, {run_count} odd-run, {prefix_count} fixed-prefix cases'


def conductor_and_rotation_check():
    cells = [(n, k, 2**n - 3**k) for n in range(1, 91) for k in range(1, n + 1)
             if 3**k < 2**n <= 4**k]
    pairs = 0
    for n, _, denominator in cells:
        for shorter, _, other in cells:
            if shorter >= n:
                continue
            pairs += 1
            require(gcd(denominator, other)**500 < 2**(279 * n), 'conductor bound')
    require(len(cells) == 558 and pairs == 153425, 'conductor pair count')
    require(2**442 < 3**279, 'exact exponent comparison')
    identities = 0
    for length in range(2, 8):
        for word in product((0, 1), repeat=length):
            denominator = conductor(word)
            if not sum(word) or denominator <= 0:
                continue
            for first, second in product(range(length), repeat=2):
                a = word[first:] + word[:first]
                b = word[second:] + word[:second]
                weight = F(3**sum(word[:first]), 2**first) + F(
                    3**sum(word[:second]), 2**second)
                difference = (F(affine(a + b)[1])
                              - 2**length * weight * affine(word)[1])
                require(difference.numerator % denominator == 0, 'RCC numerator identity')
                identities += 1
    require(point(bits('1001')) + point(bits('0110')) == 3, 'balanced sum')
    require(point(bits('10010110')) == F(37, 25), 'balanced missed cofactor')
    return f'{pairs} conductor pairs; {identities} two-rotation identities'


def excision_residual_check():
    expected = (
        ('0000111111', 295, 10640, F(2128, 59)),
        ('0011011010110111', 6487, 603956, F(603956, 6487)),
    )
    for text, denominator, numerator, value in expected:
        word = bits(text)
        require(conductor(word) == denominator and affine(word)[1] == numerator
                and point(word) == value, 'residual exact inputs')
        for rotated in rotations(word):
            for length in range(1, len(word)):
                removed, retained = rotated[:length], rotated[length:]
                common = gcd(denominator, conductor(removed))
                available = gcd(common, affine(removed)[1])
                require(affine(retained)[1] % available == 0, 'all-moduli residual')
        orbit(word)
    require(min(orbit(bits(expected[1][0]))) == F(150989, 6487), 'higher minimum')
    return 'both complete all-modulus residual words'


def odd_subset_check():
    sources = [(m, c, w) for _, m, c, w, _ in CALIBRATIONS]
    sources += [(3, 1, bits('110' * 8 + '100')),
                (3, 1, bits('11101100110110110111000')),
                (3, 1, bits('11010'))]
    for multiplier, unit, word in sources:
        start = point(word, multiplier, unit)
        indices = tuple(index for index, bit in enumerate(word) if bit)
        live_transfers = 0
        for count in range(1, len(indices)):
            for subset in combinations(indices, count):
                removed = set(subset)
                target = tuple(bit for index, bit in enumerate(word) if index not in removed)
                value = point(target, multiplier, unit)
                if multiplier == 3 and unit == 1:
                    require(value > 0, 'odd deletion positivity')
                    if has_double_zero(word):
                        require(has_double_zero(target) and necklace(target) != bits('01'),
                                '00 terminal decoder')
                    if start.denominator % value.denominator == 0 and 2**len(target) <= 4**sum(target):
                        live_transfers += 1
        if word == bits('110' * 8 + '100'):
            require(live_transfers == 6, 'six long rational gadgets')
    source_count = candidates = survivors = 0
    for length in range(3, 19):
        for word in necklaces(length):
            if len(primitive(word)) != length:
                continue
            ones = sum(word)
            if not 3**ones < 2**length < 4**ones:
                continue
            source_count += 1
            denominator = point(word).denominator
            indices = tuple(index for index, bit in enumerate(word) if bit)
            for count in range(1, 2 * ones - length + 1):
                target_conductor = 2**(length - count) - 3**(ones - count)
                if gcd(denominator, target_conductor) == 1:
                    continue
                for subset in combinations(indices, count):
                    removed = set(subset)
                    target = tuple(bit for index, bit in enumerate(word) if index not in removed)
                    target_denominator = point(target).denominator
                    candidates += 1
                    survivors += (target_denominator > 1 and denominator % target_denominator == 0)
    require((source_count, candidates, survivors) == (9339, 191802, 0),
            'short necklace census with its shared-denominator filter')
    return f'{source_count} primitive sources; {candidates} eligible subsets; {survivors} transfers'


def large_witness_check():
    a, u = bits('110' * 8 + '100'), bits('1101101000')
    remove = {6, 9, 10, 12, 13, 21, 24}
    require(tuple(bit for index, bit in enumerate(a) if index not in remove) == u * 2,
            'seven-deletion gadget')
    require(point(a) == F(410819791, 5077565) and point(u) == F(29, 71),
            'gadget values')
    require(len(primitive(u * 2)) == 10 and point(a).denominator % 71 == 0,
            'actual period and initial denominator transfer')
    for block, translation in ((a, 21), (u, 13)):
        slope, numerator, scale = affine(block)
        require((slope * pow(scale, -1, 71)) % 71 == 1
                and (numerator * pow(scale, -1, 71)) % 71 == translation,
                'block affine translation modulo 71')
    for repeats in (2, 3):
        require(point(a + u * (repeats - 2)).denominator % 71 == 0, 'first finite lifts')
    require(2**47 * 3**27 > 10**27 and 2**10 * 3**5 > 10**5,
            'all t>=4 count-bound obstruction')
    first_failure = a + u * 53
    require(point(first_failure).denominator % 71 != 0, 't=55 transfer failure')
    require(conductor(first_failure) % 5041 == 3408
            and affine(first_failure)[1] % 5041 == 4473, 't=55 residues')
    word = a * 67 + u
    denominator, numerator = conductor(word), affine(word)[1]
    reduced = denominator // gcd(denominator, numerator)
    require((len(word), sum(word)) == (1819, 1144), 'large counts')
    require(gcd(len(word), sum(word)) == 1 and len(primitive(word)) == 1819,
            'large least period')
    states = orbit(word)
    require(18 < min(states) < 19, 'large minimum interval')
    require(2**1819 * 3**1144 < 10**1144, 'strong integer-feasible density')
    require((denominator % 5041, numerator % 5041, reduced % 71) == (923, 1704, 13),
            'large cancellation residues')
    balanced = 4**675 - 3**675
    require(gcd(denominator, balanced) == 71 and gcd(reduced, balanced) == 1,
            'balanced target full-conductor gcd')
    require(has_double_zero(word) and 2 * 1144 - 1819 == 469, 'balanced deletion invariants')
    for count in range(1, 68):
        require((21 * (67 - count) + 13 * (1 + 2 * count)) % 71 == (5 * count) % 71 != 0,
                'all atomic batch residue obstructions')
    require(parity_representative(a) == 33554427 and parity_representative(u) == 635,
            'dictionary least positive cylinders')
    require(0 < point(u) < point(a) < 81 < min(parity_representative(a), parity_representative(u)),
            'entire dictionary interval exclusion certificate')
    return 'complete 1819-step orbit, cancellation gcds, all atomic batches, interval certificate'


def swap_and_interval_check():
    maxima = [[0] * 3 for _ in range(3)]
    for size_u in range(1, 4):
        for size_v in range(1, 4):
            for u, v in product(product((0, 1), repeat=size_u), product((0, 1), repeat=size_v)):
                defect = conductor(u) * affine(v)[1] - conductor(v) * affine(u)[1]
                require(defect == affine(u + v)[1] - affine(v + u)[1], 'swap defect identity')
                require((defect == 0) == (u + v == v + u), 'zero defect gives identical words')
                maxima[size_u - 1][size_v - 1] = max(maxima[size_u - 1][size_v - 1], abs(defect))
    require(maxima == [[1, 5, 19], [5, 15, 57], [19, 57, 171]], 'all 196 swap pairs')
    for _, multiplier, unit, word, start in CALIBRATIONS:
        for rotated in rotations(word):
            for left in range(len(word)):
                for size_u, size_v in product(range(1, 4), repeat=2):
                    if left + size_u + size_v > len(word):
                        continue
                    p = rotated[:left]
                    u = rotated[left:left + size_u]
                    v = rotated[left + size_u:left + size_u + size_v]
                    s = rotated[left + size_u + size_v:]
                    defect = (conductor(u, multiplier) * affine(v, multiplier, unit)[1]
                              - conductor(v, multiplier) * affine(u, multiplier, unit)[1])
                    target = p + v + u + s
                    require(affine(rotated, multiplier, unit)[1] - affine(target, multiplier, unit)[1]
                            == 2**len(p) * multiplier**sum(s) * defect, 'native embedded defect')
                    if start.denominator == 1:
                        require((point(target, multiplier, unit).denominator == 1)
                                == (defect % abs(conductor(word, multiplier)) == 0),
                                'native integer-swap equivalence')
    require(point(bits('1001100'), 5, 1) == 27, 'native quinary swap target')
    require(17 in orbit(bits('1001100'), 5, 1), 'native other period-seven cycle')
    pairs = [(length, ones) for length in range(1, 27) for ones in range(length + 1)
             if 2**length > 3**ones]
    require(len(pairs) == 234 and all(8 * ones <= 5 * length for length, ones in pairs),
            'proper contracting count cover obstruction')
    value = 165
    actual = []
    states = [value]
    for _ in range(27):
        bit = value % 2
        actual.append(bit)
        value = (3 * value + 1) // 2 if bit else value // 2
        states.append(value)
    word = tuple(actual)
    require(word == bits('100011111010110111011110100') and value == 167, 'literal 165 path')
    require(affine(word)[1] == 1106233681 and parity_representative(word) == 165
            and point(word) > 165, 'contraction without descent')
    require(states[2] == 124 and 2**2 > 3**sum(word[:2])
            and 2 <= 3**word[0], 'first coefficient dip at 2')
    for start in (13, 17):
        value, slope = start, 1
        for length in range(1, 8):
            if value % 2:
                slope *= 5
                value = (5 * value + 1) // 2
            else:
                value //= 2
            require((2**length > slope) == (length == 7), 'quinary first coefficient dip')
        require(value == start, 'quinary first dip returns, not descends')
    return 'small swaps, all native controls, proper count cover, literal 165 and quinary paths'


def main():
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    stages = (
        calibration_check, terminal_table_check, deletion_check, size_bounds_check,
        conductor_and_rotation_check, excision_residual_check, odd_subset_check,
        large_witness_check, swap_and_interval_check,
    )
    for stage in stages:
        try:
            detail = stage()
            checks.check(stage.__name__, True, detail)
        except (ArithmeticError, KeyError, ValueError, TypeError, IndexError) as error:
            checks.check(stage.__name__, False, str(error))
    return checks.finish()


if __name__ == '__main__':
    sys.exit(main())
