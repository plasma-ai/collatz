#!/usr/bin/env python3
"""Exact checks of the literal parse, its scope, and the K=2 gcd template.

Run from the repository root with:
  uv run --no-sync python <this path>

Dependencies: the repository's Checker only; otherwise Python standard library.
Arithmetic: integers and rational numbers; GF(2)[t] uses coefficient bitmasks.
Deterministic coverage: 300 positive-conductor parses (60 at each r=2..6),
all linear parses at four named cells in two adjacent bases, one complete
306-position necklace-distance calculation, the two retained function-field
witnesses, 300 prefixes of a bounded-height block schedule, and every K=2
pair 2<=A<=256, 1<=b<A. Expected runtime: a few seconds. No quick reduction.

The universal statements are proved on the accompanying pages. These checks
corroborate identities and exact witnesses; no finite sample establishes a
uniform cap or a global Collatz exclusion. No files are written.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt

from tools import Checker, evidence_parser


# a_2,...,a_7 of log_2(3); exact interval certification is checked below.
CF_DIGITS = (1, 2, 2, 3, 1, 5)
FOUR_CELLS = (
    (17, 27, 1, 1),
    (29, 46, 2, 1),
    (41, 65, 3, 1),
    (46, 73, 3, 2),
)
FIELD_WITNESSES = (
    ((6, 2, 1, 1, 1, 1, 2), 8),
    ((1, 1, 1, 1, 1, 1, 1, 2, 2, 6, 5, 2, 2, 3, 1), 18),
)


def standard_words():
    words = [(1,), (2,)]
    for a in CF_DIGITS:
        words.append(words[-1] * a + words[-2])
    return words


WORDS = standard_words()


def rho(word):
    """Horner evaluation of the defining LETTER sum, without a block parse."""
    value, prefix = 0, 0
    for letter in word:
        value = 3 * value + (1 << prefix)
        prefix += letter
    return value


def conductor(word):
    return (1 << sum(word)) - 3 ** len(word)


def corridor(word):
    """Full letter corridor at 0<=i<K, tested by integer comparison."""
    prefix = 0
    for i, letter in enumerate(word):
        if (1 << prefix) >= 2 * 3**i:
            return False
        prefix += letter
    return True


def primitive(word):
    return all(word != word[:d] * (len(word) // d)
               for d in range(1, len(word)) if len(word) % d == 0)


def parse_data(r, labels):
    u, v = WORDS[r - 1], WORDS[r - 2]
    blocks = [u if label else v for label in labels]
    word = tuple(letter for block in blocks for letter in block)
    length, total = len(word), sum(word)
    delta = (1 << total) - 3**length
    prefix = position = block_sum = telescoping = block_carry = 0
    boundary_corridor = True
    for label, block in zip(labels, blocks):
        weight = (1 << prefix) * 3 ** (length - position - len(block))
        telescoping += weight * conductor(block)
        block_carry += weight * rho(block)
        if label:
            block_sum += weight
            boundary_corridor &= (1 << prefix) < 2 * 3**position
        prefix += sum(block)
        position += len(block)
    wronskian = conductor(v) * rho(u) - rho(v) * conductor(u)
    multiplicity = sum(labels)
    return {
        'r': r,
        'labels': labels,
        'u': u,
        'v': v,
        'word': word,
        'K': length,
        'A': total,
        'delta': delta,
        'W': wronskian,
        'S': block_sum,
        'M': multiplicity,
        'boundary_corridor': boundary_corridor,
        'telescoping': telescoping,
        'block_carry': block_carry,
        'bar': delta > 0 and delta * 3 ** len(u) > 2 * multiplicity * 3**length,
    }


def check_parse(checker, row):
    w, u, v = row['word'], row['u'], row['v']
    delta, su, count = row['delta'], row['S'], row['M']
    key = f"r={row['r']} labels={row['labels']}"
    checker.check(key + ' letter/block carry', row['block_carry'] == rho(w))
    checker.check(key + ' telescoping conductor', row['telescoping'] == delta)
    checker.check(
        key + ' identity',
        conductor(v) * rho(w) - rho(v) * delta == row['W'] * su,
    )
    checker.check(
        key + ' standard Wronskian',
        row['W'] == (-1) ** (row['r'] - 1) * 2 ** (sum(u) + sum(v) - 2),
    )
    checker.check(key + ' W is a conductor unit', gcd(row['W'], delta) == 1)
    if count and row['boundary_corridor']:
        checker.check(key + ' size', 0 < su < 2 * count * 3 ** (len(w) - len(u)))
        if row['bar']:
            checker.check(key + ' cap exclusion', 0 < su < delta and rho(w) % delta != 0)


def label_words(a, b):
    """Every linear block word, counted once, with a u's and b v's."""
    for positions in combinations(range(a + b), a):
        selected = set(positions)
        yield tuple(int(i in selected) for i in range(a + b))


def sample_parses():
    """First 60 positive-Delta mixed-or-pure-u parses per basis; no cap filter."""
    for r in range(2, 7):
        seen = 0
        for n in range(1, 11):
            for labels in product((0, 1), repeat=n):
                row = parse_data(r, labels)
                if row['delta'] > 0 and row['M']:
                    yield row
                    seen += 1
                    if seen == 60:
                        break
            if seen == 60:
                break
        if seen != 60:
            raise ValueError(f'r={r}: incomplete deterministic sample')


def necklace_area(w, base):
    """Minimum over rotations of both words; cyclic cuts reduce to a median."""
    if len(w) != len(base) or sum(w) != sum(base):
        raise ValueError('necklace area requires a common cell')
    best = None
    for shift in range(len(w)):
        rotated = base[shift:] + base[:shift]
        height = 0
        differences = []
        for a, b in zip(w, rotated):
            differences.append(height)
            height += a - b
        median = sorted(differences)[len(w) // 2]
        area = sum(abs(h - median) for h in differences)
        best = area if best is None else min(best, area)
    return best


def brute_necklace_area(w, base):
    """Definition-first check of the median reduction on small cells."""
    best = None
    for i in range(len(w)):
        for j in range(len(base)):
            height = area = 0
            for a, b in zip(w[i:] + w[:i], base[j:] + base[:j]):
                height += a - b
                area += abs(height)
            best = area if best is None else min(best, area)
    return best


def pmul(a, b):
    value = 0
    while b:
        if b & 1:
            value ^= a
        a <<= 1
        b >>= 1
    return value


def ppow(a, n):
    value = 1
    while n:
        if n & 1:
            value = pmul(value, a)
        a = pmul(a, a)
        n >>= 1
    return value


def pmod(a, b):
    if not b:
        raise ValueError('zero polynomial divisor')
    while a.bit_length() >= b.bit_length():
        a ^= b << (a.bit_length() - b.bit_length())
    return a


def pgcd(a, b):
    while b:
        a, b = b, pmod(a, b)
    return a


def prho(word):
    value = prefix = 0
    for letter in word:
        value = pmul(3, value) ^ (1 << prefix)
        prefix += letter
    return value


def pconductor(word):
    return (1 << sum(word)) ^ ppow(3, len(word))


def polynomial_parse(r, labels):
    row = parse_data(r, labels)
    u, v, w = row['u'], row['v'], row['word']
    prefix = position = su = 0
    for label in labels:
        block = u if label else v
        if label:
            su ^= ppow(3, len(w) - position - len(u)) << prefix
        prefix += sum(block)
        position += len(block)
    wt = pmul(pconductor(v), prho(u)) ^ pmul(prho(v), pconductor(u))
    lhs = pmul(pconductor(v), prho(w)) ^ pmul(prho(v), pconductor(w))
    return wt, su, lhs, pconductor(w)


def greedy_prefixes(n):
    """h -> h+xi mod d, using exact sign of h-eta to choose the block."""
    labels = []
    length = total = 0
    for _ in range(n):
        label = int((1 << (total + 19)) > 3 ** (length + 12))
        labels.append(label)
        block = WORDS[4] if label else WORDS[3]
        length += len(block)
        total += sum(block)
        yield tuple(labels), length, total


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    c = Checker()
    checks = Checker(quiet=True)

    # The rational interval (485/306, 1054/665) has reversed orientation:
    # 1054/665 < alpha < 485/306. Its two CF expansions agree through a_7.
    # Integer power comparisons prove the bracket; Euclid proves the digits.
    c.check('CF bracket', 2**1054 < 3**665 and 2**485 > 3**306)
    expected = (1, 1) + CF_DIGITS
    for endpoint in (Fraction(1054, 665), Fraction(485, 306)):
        digits = []
        value = endpoint
        while value.denominator != 1:
            a = value.numerator // value.denominator
            digits.append(a)
            value = 1 / (value - a)
        digits.append(value.numerator)
        c.check(f'CF digits at {endpoint}', tuple(digits[:8]) == expected)

    sample = list(sample_parses())
    for row in sample:
        check_parse(checks, row)
    c.check('300 independent letter/parse comparisons', len(sample) == 300 and checks.passed)
    c.check('sample exercises cap and missed cap', any(x['bar'] for x in sample)
            and any(not x['bar'] for x in sample))
    print('sample coverage:', {r: sum(x['r'] == r for x in sample) for r in range(2, 7)})

    expected_deep = (2, 3, 4, 10)
    expected_shallow = (4, 21, 120, 165)
    for index, (k, a, nu, nv) in enumerate(FOUR_CELLS):
        for r, counts, expected_count in (
            (5, (nu, nv), expected_deep[index]),
            (4, (2 * nu + nv, nu), expected_shallow[index]),
        ):
            rows = [parse_data(r, labels) for labels in label_words(*counts)]
            for row in rows:
                check_parse(checks, row)
            c.check(f'cell ({k},{a}) r={r} coverage', len(rows) == expected_count
                    and all((x['K'], x['A']) == (k, a) for x in rows))
            boundary = sum(x['boundary_corridor'] for x in rows)
            full = sum(corridor(x['word']) for x in rows)
            firing = sum(x['bar'] and x['boundary_corridor'] for x in rows)
            hits = sum(rho(x['word']) % x['delta'] == 0 for x in rows)
            expected_full = 164 if r == 4 and index == 3 else expected_count
            expected_firing = expected_count if r == 5 or index == 0 else 0
            c.check(f'cell ({k},{a}) r={r} table',
                    (boundary, full, firing, hits) ==
                    (expected_count, expected_full, expected_firing, 0))
            print(f'cell ({k},{a}), r={r}: total={len(rows)}, block corridor={boundary}, '
                  f'full corridor={full}, cap={firing}, divisibility hits={hits}')
    c.check('all named-cell identities and cap implications', checks.passed)

    witness = parse_data(5, (1, 1, 1, 0))
    c.check('literal exhibited numbers',
            (rho(witness['v']), conductor(witness['v']), rho(witness['u']),
             conductor(witness['u']), witness['W'], witness['S'], witness['delta']) ==
            (421, 13, 2349463, -7153, 33554432, 203132346531219, 420491770248316829))
    c.check('wrong W sign is detected',
            conductor(witness['v']) * rho(witness['word']) -
            rho(witness['v']) * witness['delta'] != -witness['W'] * witness['S'])
    c.check('shifted block sum is detected',
            conductor(witness['v']) * rho(witness['word']) -
            rho(witness['v']) * witness['delta'] != witness['W'] * (witness['S'] + 1))
    nonunit = parse_data(5, (1,) * 12 + (0,) * 4)
    c.check('Dv need not be a conductor unit', nonunit['delta'] > 0
            and gcd(conductor(nonunit['v']), nonunit['delta']) == 13)
    pure = parse_data(5, (0, 0, 0))
    c.check('pure-v case has zero block sum', pure['M'] == pure['S'] == 0)

    # Check the area algorithm against its definition before using it at 306.
    for labels in label_words(3, 2):
        small = parse_data(2, labels)['word']
        c.check(f'median area agrees at {labels}',
                necklace_area(small, WORDS[3]) == brute_necklace_area(small, WORDS[3]))
    shell = parse_data(6, (1,) * 6 + (0,) * 5)
    rotations = [rho(shell['word'][i:] + shell['word'][:i]) for i in range(306)]
    c.check('shell witness is in cap domain', (shell['K'], shell['A']) == (306, 485)
            and corridor(shell['word']) and shell['bar'])
    c.check('shell witness has necklace area 6', necklace_area(shell['word'], WORDS[7]) == 6)
    c.check('shell witness spans more than one binade', max(rotations) > 2 * min(rotations))
    c.check('shell witness is still at top m', sum(e >= 2 for e in shell['word']) == 179)
    cyclic_pairs = zip(shell['word'], shell['word'][1:] + shell['word'][:1])
    c.check('shell witness needs at least 52 circuit defects',
            set(shell['word']) == {1, 2}
            and all(pair != (1, 1) for pair in cyclic_pairs)
            and shell['word'].count(1) == 127
            and shell['word'].count(2) - shell['word'].count(1) == 52)

    for j, m in ((5, 1), (7, 92)):
        k, a = len(WORDS[j]), sum(WORDS[j])
        omitted = (1, 2) * (m - 1) + (1,) * (k - 2 * m + 1) + (a - k - m + 2,)
        c.check(f'global parse omission j={j}, m={m}', len(omitted) == k and sum(omitted) == a
                and conductor(omitted) > 0 and corridor(omitted)
                and sum(e >= 2 for e in omitted) == m and a - k - m > 2
                and max(omitted) > 2)
        if m >= 2:
            defect_k, defect_h = k - 2 * m + 2, a - k - m + 1
            c.check(f'omitted family is one-defect j={j}, m={m}',
                    defect_k >= 1 and defect_h >= 1
                    and (defect_k, defect_h) != (2, 1)
                    and omitted == (1, 2) * (m - 1)
                    + (1,) * (defect_k - 1) + (defect_h + 1,))

    last = None
    min_height_ratio = None
    for labels, k, a in greedy_prefixes(300):
        # 0<h<d=7 alpha-11, without logarithms.
        checks.check('greedy boundary strip', 3**k < 2**a and 2 ** (a + 11) < 3 ** (k + 7))
        ratio = Fraction(2**a, 3**k)
        min_height_ratio = ratio if min_height_ratio is None else min(min_height_ratio, ratio)
        if len(labels) in (10, 100, 300):
            row = parse_data(5, labels)
            check_parse(checks, row)
            checks.check('greedy full corridor', corridor(row['word']))
            checks.check('greedy sum lower bound', row['S'] >= row['M'] * 3 ** (k - 12))
            print(f'greedy N={len(labels)}: cell=({k},{a}), M={row["M"]}')
            last = row
    c.check('greedy finite strip and sum checks', checks.passed and last is not None)
    c.check('greedy named endpoint', last is not None
            and (last['K'], last['A'], last['M']) == (3166, 5018, 238))
    if min_height_ratio is not None:
        largest_t = 1 / (min_height_ratio - 1)
        print('greedy largest floor(T):', largest_t.numerator // largest_t.denominator)

    u, v = WORDS[4], WORDS[3]
    c.check('optional block swap is one height change',
            (u + v)[:-2] == (v + u)[:-2] and (u + v)[-2:] == (1, 2)
            and (v + u)[-2:] == (2, 1) and 3**17 < 2**27)
    for j in (5, 7):
        k, a = len(WORDS[j]), sum(WORDS[j])
        count_u, count_v = 8 * k - 5 * a, 12 * a - 19 * k
        labels, actual_k, actual_a = list(greedy_prefixes(count_u + count_v))[-1]
        c.check(f'greedy convergent counts j={j}',
                (actual_k, actual_a, sum(labels), len(labels) - sum(labels)) ==
                (k, a, count_u, count_v) and gcd(k, a) == 1)

    for r in range(2, 8):
        wt, su, lhs, delta = polynomial_parse(r, (1, 0, 1))
        exponent = sum(WORDS[r - 1]) + sum(WORDS[r - 2]) - 2
        c.check(f'polynomial identity r={r}', lhs == pmul(wt, su))
        c.check(f'polynomial W includes (1+t), r={r}', wt == 3 << exponent
                and wt != 1 << exponent and pgcd(wt, delta) == 1)
    for word, degree in FIELD_WITNESSES:
        k, a = len(word), sum(word)
        g = pgcd(prho(word), pconductor(word))
        c.check(f'field witness ({k},{a})', (k, a) in ((7, 14), (15, 30))
                and g.bit_length() - 1 == degree and 2 * degree >= a
                and max(word) > 2 and primitive(word))
        # At these A=2K cells the only standard-parse word is the all-2 word.
        # r=2 labels all u; r=3 labels all v; r>=4 have slope strictly below 2.
        all_two = (2,) * k
        wt, su, lhs, delta = polynomial_parse(2, (1,) * k)
        norm_corridor = all(2 * i < i + 1 for i in range(k))
        norm_bar = 2 > 2 * k * Fraction(2**k, 2**a)
        c.check(f'field cap domain ({k},{a})', lhs == pmul(wt, su)
                and not norm_corridor and norm_bar
                and all(sum(WORDS[r - 1]) < 2 * len(WORDS[r - 1])
                        and sum(WORDS[r - 2]) < 2 * len(WORDS[r - 2]) for r in range(4, 8)))
        c.check(f'field trivial-power control ({k},{a})',
                pgcd(prho(all_two), pconductor(all_two)).bit_length() - 1 == 2 * k - 2)
        print(f'field ({k},{a}): witness gcd degree={degree}; parser rejects witness; '
              'all-2 parse fails degree corridor')

    off_diagonal = diagonal = 0
    positive_hits = []
    for a in range(2, 257):
        for b in range(1, a):
            d = gcd(2**b + 3, 2**a - 9)
            n = abs(a - 2 * b)
            if n:
                off_diagonal += 1
                checks.check(f'K2 divisibility {a},{b}', (2**n - 1) % d == 0)
                checks.check(f'K2 square-root bound {a},{b}', d < 6 ** isqrt(2 * n))
            else:
                diagonal += 1
                checks.check(f'K2 exceptional line {a},{b}', d == 2**b + 3)
            if a >= 4 and (2**b + 3) % (2**a - 9) == 0:
                positive_hits.append((a, b))
    c.check('K2 complete finite grid', off_diagonal + diagonal == 32640 and checks.passed)
    c.check('K2 positive cycle control', positive_hits == [(4, 2)])
    c.check('K2 tail inequality base', 17**2 >= 18 * 16 and 2**17 < 2**18 - 9)
    c.check('K2 diagonal must be excepted', gcd(2**32 + 3, 2**64 - 9) > 6**0)
    print(f'K2: off-diagonal={off_diagonal}, diagonal={diagonal}, positive hits={positive_hits}')
    if not checks.passed:
        print('Detailed failures:', checks.failures)
    return c.finish()


if __name__ == '__main__':
    raise SystemExit(main())
