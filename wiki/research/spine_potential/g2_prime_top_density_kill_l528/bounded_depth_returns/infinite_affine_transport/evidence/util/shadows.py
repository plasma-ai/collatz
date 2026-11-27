"""Exact retained binary-macro lifts, shadows and finite filter controls.

No discovery census or private input is read. All checks survive python -O.
The general width theorem and infinite dictionary are proved in text.
"""

from __future__ import annotations

from fractions import Fraction as Q
from itertools import product

from .carry import require, step as T

P, DEN, R = 243, 128, 115
ALPHA = Q(DEN, P)
MACROS = {1: (1, 1, 0, 1, 1, 1, 0), 0: (1, 1, 1, 0, 1, 1, 0)}


def lift(word):
    length = len(word)
    additive = 0
    for j, bit in enumerate(word):
        additive = P * additive + R * bit * DEN**j
    modulus = DEN**length
    base = -additive * pow(P**length, -1, modulus) % modulus
    y = base + modulus * ((106 - base) * pow(modulus, -1, R) % R)
    if y <= 0:
        y += R * modulus
    return y


def db_word(order):
    work = [0] * (2 * order)
    seq = []

    def recur(t, period):
        if t > order:
            if order % period == 0:
                seq.extend(work[1 : period + 1])
            return
        work[t] = work[t - period]
        recur(t + 1, period)
        for letter in range(work[t - period] + 1, 2):
            work[t] = letter
            recur(t + 1, t)

    recur(1, 1)
    return seq + seq[: order - 1]


def ge_bin_test(word):
    y = lift(word)
    start_y = y
    x = (36 * y - 251) // R
    require(
        R * x == 36 * y - 251 and x > 0 and (x % 36 == 31),
        'R * x == 36 * y - 251 and x > 0 and (x % 36 == 31)',
    )
    start_x = x
    ys, xs = ([y], [x])
    for bit in word:
        require(
            y % R == 106 and (y + bit) % DEN == 0,
            'y % R == 106 and (y + bit) % DEN == 0',
        )
        require(y % DEN in (0, DEN - 1), 'y % DEN in (0, DEN - 1)')
        yn = (P * y + R * bit) // DEN
        require(DEN * yn == P * y + R * bit, 'DEN * yn == P * y + R * bit')
        require(yn == -(-P * y // DEN), 'yn == -(-P * y // DEN)')
        for parity in MACROS[bit]:
            require(x & 1 == parity, 'x & 1 == parity')
            x = T(x)
            require(x >= start_x, 'x >= start_x')
        require(
            R * x == 36 * yn - 251 and x % 36 == 31,
            'R * x == 36 * yn - 251 and x % 36 == 31',
        )
        y = yn
        ys.append(y)
        xs.append(x)
    ms = [(y + bit) // DEN for y, bit in zip(ys, word)]
    differences = []
    for j in range(len(ms) - 1):
        difference = DEN * ms[j + 1] - P * ms[j]
        require(
            difference == word[j + 1] - word[j], 'difference == word[j + 1] - word[j]'
        )
        differences.append(difference)
        require(ys[j + 1] % P == -word[j] % P, 'ys[j + 1] % P == -word[j] % P')
    phi = Q(1, 2)
    phis = [phi]
    for bit in reversed(word):
        phi = Q(R, P) * bit + ALPHA * phi
        phis.append(phi)
    phis.reverse()
    real_c = start_y + phis[0]
    for j, bit in enumerate(word):
        require(
            real_c * Q(P, DEN) ** j - ys[j] == phis[j],
            'real_c * Q(P, DEN) ** j - ys[j] == phis[j]',
        )
        error = (phis[j] - bit) / DEN
        require(0 < abs(error) < Q(1, P), '0 < abs(error) < Q(1, P)')
        require((error > 0) == (bit == 0), '(error > 0) == (bit == 0)')
    complexities = {
        size: len(
            {
                tuple(differences[j : j + size])
                for j in range(len(differences) - size + 1)
            }
        )
        for size in range(1, 6)
    }
    return {
        'word': ''.join(map(str, word)),
        'blocks': len(word),
        'positive_y': start_y,
        'positive_x': start_x,
        'y_bits': start_y.bit_length(),
        'difference_alphabet': sorted(set(differences)),
        'difference_complexities': complexities,
    }


def paid_ge_bin_prefix(word):
    parameter = lift(word)
    n = (36 * parameter - 251) // R
    x, y = (n, n - 1)
    qx = qy = mismatches = selected_ones = 0
    max_k = 0
    bound_two = True
    records = []
    for t in range(10000):
        k = qx - qy
        ratio = Q(3) ** k * Q(y + 1, x + 1)
        bound_two = bound_two and ratio <= 2
        max_k = max(max_k, k)
        require(
            k == 2 * selected_ones - mismatches, 'k == 2 * selected_ones - mismatches'
        )
        if t in (0, 7, 49, 7 * len(word), n.bit_length()) or x < n:
            records.append(
                {
                    'clock': t,
                    'level': k,
                    'source_bits': x.bit_length(),
                    'output_bits': y.bit_length(),
                    'ratio_at_most_two': ratio <= 2,
                    'mismatches': mismatches,
                    'selected_ones': selected_ones,
                }
            )
        if x < n:
            return {
                'original_bits': n.bit_length(),
                'first_descent': t,
                'all_pre_descent_ratios_at_most_two': bound_two,
                'max_pre_descent_level': max_k,
                'records': records,
            }
        e, delta = (x & 1, y & 1)
        if e != delta:
            mismatches += 1
            selected_ones += e
        qx += e
        qy += delta
        x, y = (T(x), T(y))
    return {
        'cap': 10000,
        'records': records,
        'first_descent': None,
        'max_level': max_k,
        'all_checked_ratios_at_most_two': bound_two,
    }


def torus_filter_width(coeffs, coset=False):
    """Exact union of intervals: q/p > 1/2 makes the binary tail an interval."""
    h = Q(0)
    gs = []
    for c in coeffs:
        gs.append((1 - ALPHA) * h - c)
        h = ALPHA * h + c
    require(sum(gs, Q(0)) + h == 0, 'sum(gs, Q(0)) + h == 0')
    weights = (
        [(g / P + 62 * c) / R for g, c in zip(gs, coeffs)]
        if coset
        else [g / P for g in gs]
    )
    tail = h / (P * R if coset else P)
    if abs(tail) >= 1:
        return (Q(1), h)
    intervals = []
    for bits in product((0, 1), repeat=len(coeffs)):
        start = sum((g * bit for g, bit in zip(weights, bits)), Q(0))
        lo, hi = (min(start, start + tail), max(start, start + tail))
        a, b = (lo % 1, hi % 1)
        if lo // 1 == hi // 1:
            intervals.append((a, b))
        else:
            intervals.extend(((a, Q(1)), (Q(0), b)))
    merged = []
    for a, b in sorted(intervals):
        if merged and a <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(b, merged[-1][1]))
        else:
            merged.append((a, b))
    gaps = [merged[i + 1][0] - merged[i][1] for i in range(len(merged) - 1)]
    gaps.append(1 + merged[0][0] - merged[-1][1])
    return (1 - max(gaps), h)


def check_all(checker):
    short = ge_bin_test([0, 0, 1, 1, 0, 1])
    checker.check(
        'positive three-letter shadow-carry witness',
        (short['positive_y'], short['positive_x'], short['difference_alphabet'])
        == (26164011319296, 8190473108647, [-1, 0, 1]),
    )
    word = db_word(6)
    checker.check(
        'retained full-language digit word',
        ''.join(map(str, word))
        == '000000100001100010100011100100101100110100111101010111011011111100000',
    )
    rich = ge_bin_test(word)
    checker.check(
        'finite binary language and difference complexities',
        rich['blocks'] == 69
        and rich['y_bits'] == 490
        and rich['difference_complexities'] == {1: 3, 2: 7, 3: 15, 4: 31, 5: 63},
    )
    paid = paid_ge_bin_prefix(word)
    checker.check(
        'same 488-bit adjacent payment compensates level 108 through descent',
        paid.get('original_bits') == 488
        and paid['first_descent'] == 783
        and paid['max_pre_descent_level'] == 108
        and paid['all_pre_descent_ratios_at_most_two'],
    )
    endpoint = next(row for row in paid['records'] if row['clock'] == 483)
    checker.check(
        'level and selected counts at the designed prefix end',
        (
            endpoint['level'],
            endpoint['source_bits'],
            endpoint['output_bits'],
            endpoint['mismatches'],
            endpoint['selected_ones'],
        )
        == (97, 552, 398, 237, 167),
    )
    filters = [
        (1,),
        (243, -128),
        (244, -128),
        (19, -10),
        (13,),
        (115,),
        (-1, 1),
        (243, 115, -128),
        (1, 243, -128),
        (59049, -62208, 16384),
    ]
    rows = []
    for coeffs in filters:
        arc, h = torus_filter_width(coeffs)
        coset_arc, h2 = torus_filter_width(coeffs, coset=True)
        require(h == h2, 'both filters retain the same power coefficient')
        require(
            (arc >= Q(2, P) and coset_arc >= Q(2, P))
            if h
            else (arc == 0 and coset_arc == 0),
            'exact circle-width control',
        )
        rows.append(
            dict(
                coefficients=coeffs,
                arc=str(arc),
                coset_arc=str(coset_arc),
                power_annihilated=h == 0,
            )
        )
    widths = {tuple(row['coefficients']): row for row in rows}
    checker.check(
        'sharp and annihilating widths on the circle',
        widths[(1,)]['arc'] == '2/243'
        and widths[(243, -128)]['power_annihilated']
        and widths[(244, -128)]['arc'] == '2/243'
        and widths[(13,)]['coset_arc'] == '1/115'
        and widths[(115,)]['coset_arc'] == '2/243',
    )
    y = 1
    for _ in range(20):
        eps = y % 2
        require((y + eps) % 2 == 0, '3/2 native ceiling guard')
        y = (3 * y + eps) // 2
    checker.check('positive 3/2 ceiling control remains legal', y > 1)
    return dict(short=short, rich=rich, compensated_pair=paid, filters=rows)
