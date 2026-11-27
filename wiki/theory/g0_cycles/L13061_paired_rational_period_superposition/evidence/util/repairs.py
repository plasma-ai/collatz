"""Polynomial repairs and their exact scope for paired rational cycles."""

from fractions import Fraction
from itertools import product
from math import gcd
from random import Random

from .superposition import CS, PS, QS, affine, prefix_interval, primitive, require, tall_macros


def reduced_cycle(word):
    p, q, tau = affine(word)
    require(p > q and tau > 0, 'positive contracting word')
    common = gcd(tau, p - q)
    a, d = tau // common, (p - q) // common
    current = low = high = a
    for label in word:
        raw = QS[label] * current + CS[label] * d
        require(raw % PS[label] == 0, 'exact block division')
        current = raw // PS[label]
        low, high = min(low, current), max(high, current)
    require(current == a, 'same reduced rational point closes')
    return {'d': d, 'g': common, 'low': low, 'high': high}


def macro_separation_checks():
    u, v = tall_macros()
    p, q, c = affine(u)
    _, _, cv = affine(v)
    delta = Fraction(cv - c, p - q)
    require(0 < delta < 1, 'two-letter invariant interval is shorter than one')
    small = 0
    for n in range(1, 4):
        for bits in product((0, 1), repeat=n):
            if not primitive(bits):
                continue
            word = tuple(label for bit in bits for label in (u, v)[bit])
            row = reduced_cycle(word)
            require(row['d'] > len(word)**20, 'short primitive macro exceptions')
            small += 1
    require(4**202 > 2**222 * 41**20, 'all n>=4 polynomial comparison')
    rows = []
    for n in (50, 127, 257):
        rng = Random(23 + n)
        bits = tuple(rng.randrange(2) for _ in range(n))
        word = tuple(label for bit in bits for label in (u, v)[bit])
        require(primitive(bits) and primitive(word), 'mixed primitive cycle')
        row = reduced_cycle(word)
        require(row['d'] > len(word)**20 and row['low'] > 11 * row['d'],
                'arbitrary mixing passes the polynomial bound and guard')
        # The proved separation bound d*delta >= (n/2)^222 is checked
        # without fractional powers or floating logarithms.
        require(row['d'] * delta.numerator * 2**222
                >= delta.denominator * n**222, 'exact prefix separation bound')
        rows.append({'macros': n, 'blocks': len(word),
                     'denominator_bits': row['d'].bit_length()})
    return {'short_primitive_words': small, 'mixed_cycles': rows,
            'two_letter_exponent': 222}


def wide_alphabet_check():
    # Endpoint monotonicity covers every independent choice of 21 or 12
    # in the seventeen pairs; enumeration of 2^17 macros is unnecessary.
    u = (2, 1) * 17 + (1,) * 7
    v = (1, 2) * 17 + (1,) * 7
    p, q, c = affine(u)
    _, _, cv = affine(v)
    left, right = Fraction(c, p - q), Fraction(cv, p - q)
    low, high = left, right
    for _ in range(17):
        bounds = [prefix_interval(pair, left, right) for pair in ((2, 1), (1, 2))]
        low = min(low, *(x[0] for x in bounds))
        high = max(high, *(x[1] for x in bounds))
        endpoints = []
        for pair in ((2, 1), (1, 2)):
            pp, qq, cc = affine(pair)
            endpoints.append(((qq * left + cc) / pp, (qq * right + cc) / pp))
        left = min(x[0] for x in endpoints)
        right = max(x[1] for x in endpoints)
    tail = prefix_interval((1,) * 7, left, right)
    low, high = min(low, tail[0]), max(high, tail[1])
    require(low > 11 and 222 < 15 * 17, 'guarded alphabet and insufficient count exponent')
    return {'alphabet_size': 2**17, 'prefix_exponent': '222/17',
            'lower_block_bound': str(low), 'upper_block_bound': str(high)}


def mechanical(n, r):
    return tuple(((i + 1) * r) // n - (i * r) // n for i in range(n))


def commutator(u, v):
    p, q, c = affine(u)
    pp, qq, cc = affine(v)
    return (p - q) * cc - (pp - qq) * c


def mechanical_checks():
    rows = []
    for a, b in ((0, 1), (0, 2), (1, 2)):
        value = abs(commutator((a,), (b,)))
        count = positive = largest = 0
        for n in range(2, 61):
            for r in range(1, n):
                if gcd(n, r) != 1:
                    continue
                word = tuple((a, b)[bit] for bit in mechanical(n, r))
                p, q, tau = affine(word)
                common = gcd(tau, p - q)
                require(value % common == 0, 'rotation-transposition divisor')
                count += 1
                largest = max(largest, common)
                if p > q:
                    require((p - q) // common > 1, 'binary mechanical ordinary exclusion')
                    positive += 1
        rows.append({'letters': [a, b], 'commutator': value, 'words': count,
                     'positive': positive, 'largest_gcd': largest})
    return rows


def longest_agreement(word):
    n = len(word)
    best = (-1, None, None)
    for shift in range(1, n):
        require(word != word[shift:] + word[:shift], 'primitive word for rotation search')
        current = 0
        for i in range(2 * n):
            current = current + 1 if word[i % n] == word[(i + shift) % n] else 0
            if current > best[0]:
                best = (current, shift, (i - current + 1) % n)
    return best


def localized_check(word):
    length, shift, start = longest_agreement(word)
    n = len(word)
    cut = (start + length) % n
    other = word[shift:] + word[:shift]
    left, right = word[cut:] + word[:cut], other[cut:] + other[:cut]
    ell = n - length
    require(left[ell:] == right[ell:] and sorted(left[:ell]) == sorted(right[:ell]),
            'matching exterior and equal local counts')
    p, q, tau = affine(left)
    _, _, other_tau = affine(right)
    _, _, c = affine(left[:ell])
    _, _, cc = affine(right[:ell])
    _, suffix_q, _ = affine(left[ell:])
    common = gcd(tau, p - q)
    require(c != cc and tau - other_tau == suffix_q * (c - cc), 'localized exact difference')
    require((c - cc) % common == 0 and 17 * abs(c - cc) < 5 * 81**ell,
            'localized cancellation bound')
    row = reduced_cycle(left)
    require(row['low'] > 11 * row['d'], 'guarded native rational cycle')
    return {'blocks': n, 'longest_agreement': length, 'shortest_disagreement_arc': ell,
            'shift': shift, 'agreement_start': start, 'denominator_bits': row['d'].bit_length(),
            'gcd_bits': common.bit_length(), 'local_difference_bits': abs(c - cc).bit_length(),
            'three_quarter_condition': 4 * ell <= 3 * n,
            'Y_ge_B20': 17 * row['low'] + 5 * row['d'] >= n**20}


def localized_checks():
    u, v = tall_macros()
    rng = Random(73)
    bits = tuple(rng.randrange(2) for _ in range(50))
    mixed = tuple(label for bit in bits for label in (u, v)[bit])
    defect = list(u * 50)
    defect[16], defect[17] = defect[17], defect[16]
    rows = [localized_check(mixed), localized_check(tuple(defect))]
    require(rows[0]['shortest_disagreement_arc'] == 1683
            and not rows[0]['three_quarter_condition'], 'localized supplier is not automatic')
    require(rows[1]['shortest_disagreement_arc'] == 43
            and rows[1]['three_quarter_condition'], 'localized single-defect repair')
    b = 2048
    require(17 * 32**b > 7200 * 4**14 * 27**b * b**34,
            'qualified B20 boundary for three-quarter arcs')
    require(32 * (b + 1 - 34) > 27 * (b + 1), 'integer monotonicity beyond boundary')
    return {'cycles': rows, 'mixed_macro_bits': ''.join(map(str, bits)),
            'qualified_B20_threshold': b}
