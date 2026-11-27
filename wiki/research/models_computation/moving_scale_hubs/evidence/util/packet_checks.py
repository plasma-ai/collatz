"""Replay whole-packet identities, literal paths and rational dual witnesses."""

from __future__ import annotations

import json
from collections import Counter, defaultdict
from fractions import Fraction
from math import gcd
from pathlib import Path

from . import packet as p


def clean(vector):
    return {key: value for key, value in vector.items() if value}


def dot(vector, dual):
    return sum(value * dual.get(key, 0) for key, value in vector.items())


def walk_check(values, q=3, c=1):
    p.require(bool(values), 'empty path witness')
    p.require(all(n > 0 for n in values), 'nonpositive path member')
    p.require(
        all(p.T(a, q, c) == b for a, b in zip(values, values[1:])),
        'path is not a literal shortcut orbit',
    )


def raw_duals(witness):
    p.require(
        {(r['x'], r['span'], r['q'], r['c']) for r in witness['raw_dictionary_duals']}
        == {(27, 3, 3, 1), (31, 3, 3, 1), (86, 3, 3, 1), (288, 0, 3, 1)},
        'raw dictionary input domain',
    )
    for row in witness['raw_dictionary_duals']:
        x, span = row['x'], row['span']
        dual = {n: Fraction(v) for n, v in row['repaired_dual']}
        p.require(all(v >= 0 for v in dual.values()), 'negative dual coordinate')
        target = p.push(p.profile(x, 3), 3, 1)
        target.pop(1, None)
        p.require(
            p.masses(p.profile(x, 3))[0] == row['initial_positive_units'],
            'initial raw mass',
        )
        p.require(p.masses(target)[0] == row['image_positive_units'], 'raw image mass')
        for y in range(2, x if span == 0 else span * x + 1):
            vector = p.profile(y, 3)
            vector.pop(1, None)
            for orientation in (1, -1):
                cost = sum(max(orientation * value, 0) for value in vector.values())
                p.require(
                    orientation * dot(vector, dual) <= cost,
                    'raw dual column inequality',
                )
        p.require(
            dot(target, dual) == Fraction(row['repaired_dual_bound']),
            'raw exact lower bound',
        )
    p.require(len(witness['raw_dictionary_duals']) == 4, 'raw certificate coverage')


def reserves(witness):
    tested = 0
    for q, c in ((3, 1), (3, -1), (5, 1)):
        for height in (128, 512, 8192):
            old = p.charge(1, height, q, c)
            for x in range(2, 65):
                result = Counter(old)
                if x % 2 == 0:
                    for n in range((q * (x - 1) + 1) // 2 + 1, q * x // 2 + 1):
                        z = p.exit_label(n, height, q, c)
                        if z is not None:
                            result[z] -= 1
                else:
                    image = (q * x + c) // 2
                    z = p.exit_label(image, height, q, c)
                    if z is not None:
                        result[z] += q
                    labels = [
                        p.exit_label(n, height, q, c)
                        for n in range(q * (x // 2) + 1, (q * x + 1) // 2 + 1)
                    ]
                    for label in labels:
                        if label is not None:
                            result[label] -= 1
                    if all(value <= 0 for value in old.values()):
                        covered = (
                            z is None or -old.get(z, 0) + labels.count(z) - 1 >= q - 1
                        )
                        p.require(
                            covered == all(value <= 0 for value in result.values()),
                            'conditional reserve equivalence',
                        )
                p.require(
                    clean(result) == p.charge(x, height, q, c), 'reserve increment'
                )
                old = clean(result)
                tested += 1
    p.require(tested == 567, 'increment domain')
    p.require(p.charge(27, 81, 3, 1) == {89: -1}, 'negative zero certificate')
    p.require(p.charge(86, 1024, 3, 1) == {1457: -1}, 'second negative certificate')
    p.require(p.charge(30, 81, 3, 1) == {89: -1, 98: -1}, 'old negative reserve')
    for x, expected in ((27, 2), (31, 0)):
        old = p.charge(x - 1, 81, 3, 1)
        z = p.exit_label((3 * x + 1) // 2, 81, 3, 1)
        p.require(
            all(v <= 0 for v in old.values())
            and z == 107
            and -old.get(z, 0) == expected,
            'paid and unpaid insertion witnesses',
        )
    joining = witness['reserve_paths']
    positive = joining['positive_prefix']
    p.require(positive[0] == 107 and positive[-1] == 20, 'positive joining endpoints')
    walk_check(positive)
    p.require(max(positive) == 4616, 'positive peak precedes meeting')
    for start, key in ((89, 'negative_prefix'), (98, 'second_negative_prefix')):
        negative = joining[key]
        walk_check(negative)
        p.require(negative[0] == start and negative[-1] == 20, 'negative endpoints')
        p.require(
            set(positive[:-1]).isdisjoint(negative), 'negative meeting before peak'
        )
        completed = p.seed(start, 3, 1)
        p.require(completed['resolved'], 'uncompleted reserve witness')
        p.require(
            next(n for n in positive if n in completed['path']) == 20,
            'first meeting against complete negative future',
        )


def common_cones(witness):
    paths = witness['small_complete_paths']
    p.require(set(map(int, paths)) == set(range(1, 48)), 'complete source path domain')
    high = set()
    for key, record in paths.items():
        n = int(key)
        values, repeat = record['path'], record['repeat']
        walk_check(values)
        p.require(
            values[0] == n and p.T(values[-1]) == repeat and repeat in values,
            'path has no proved periodic completion',
        )
        p.require(max(values) == record['peak'], 'stored path peak')
        if max(values) > 152:
            high.add(n)
            p.require(max(values) == 4616, 'high component peak')
    p.require(high == {27, 31, 41, 47}, 'four-source component')
    rows, _ = p.vectors(31, 81, 3, 1)
    p.require(
        all(
            rows[31].get(z, 0) <= -rows[21].get(z, 0)
            for z in set(rows[31]) | set(rows[21])
        ),
        'persistent signed comparison base',
    )
    for height in (256, 512, 1024, 2048, 4096, 4616):
        rows, labels = p.vectors(128, height, 3, 1)
        z = labels[27]
        p.require(rows[31] == {z: 2} and rows[21] == {z: -2}, 'opposite singleton rows')
        if height in (512, 1024, 4096):
            for y, vector in rows.items():
                p.require(11 * abs(vector.get(z, 0)) <= y + 1, 'exact core dual')
    for x, y, height, factor, equality in (
        (31, 109, 4096, Fraction(1, 4), True),
        (127, 167, 4064, Fraction(1, 2), True),
        (511, 341, 16352, Fraction(-1, 2), False),
    ):
        rows, _ = p.vectors(max(x, y), height, 3, 1)
        coords = set(rows[x]) | set(rows[y])
        p.require(
            all(rows[x].get(z, 0) <= factor * rows[y].get(z, 0) for z in coords),
            'growing or oriented common-exit comparison',
        )
        if equality:
            p.require(
                all(rows[x].get(z, 0) == factor * rows[y].get(z, 0) for z in coords),
                'common-exit equality',
            )


def affine_word(alpha, beta, word, residue, modulus):
    """Check the literal parity word for every member of its arithmetic class."""
    for odd in word:
        slope, intercept = alpha * modulus, alpha * residue + beta
        p.require(slope.denominator == 1 and slope % 2 == 0, 'parity class slope')
        p.require(
            intercept.denominator == 1 and intercept % 2 == odd, 'parity intercept'
        )
        if odd:
            alpha, beta = 3 * alpha / 2, (3 * beta + 1) / 2
        else:
            alpha, beta = alpha / 2, beta / 2
    return alpha, beta


def lower_templates(witness):
    classes = set()
    p.require(
        len({row['k'] for row in witness['lower_partners']}) == 18,
        'distinct lower-partner exponents',
    )
    for row in witness['lower_partners']:
        n, partner = row['n'], row['partner']
        p.require(
            (row['q'], row['c']) == (3, 1)
            and 2 <= row['k'] <= 80
            and n == 2 ** row['k'] - 1,
            'lower-partner source domain',
        )
        left, right = row['forward'], row['partner_path']
        walk_check(left)
        walk_check(right)
        p.require(
            0 < partner < n
            and left[0] == n
            and right[0] == partner
            and left[-1] == right[-1],
            'lower partner path endpoints',
        )
        p.require(max(left + right) == row['peak'], 'lower partner path peak')
        template = row['template']
        alpha, beta = (
            Fraction(template['A'], template['D']),
            Fraction(template['B'], template['D']),
        )
        residue, modulus = template['residue'], template['modulus']
        p.require(
            alpha * n + beta == partner and 0 < alpha < 1, 'affine smaller partner'
        )
        target = affine_word(
            Fraction(1), Fraction(0), template['forward_word'], residue, modulus
        )
        actual = affine_word(alpha, beta, template['partner_word'], residue, modulus)
        p.require(target == actual, 'affine common endpoint')
        entry = row['exponent_class']
        r, period, minimum = entry['k_residue'], entry['k_period'], entry['k_min']
        odd_modulus = modulus >> p.valuation(modulus)
        p.require(
            pow(2, period, odd_modulus) == 1 % odd_modulus
            and (pow(2, r, odd_modulus) - 1 - residue) % odd_modulus == 0,
            'Mersenne odd-modulus class',
        )
        power_two = modulus // odd_modulus
        p.require(minimum >= p.valuation(power_two), 'Mersenne valuation cutoff')
        p.require((residue + 1) % power_two == 0, 'Mersenne even-modulus class')
        classes.add((r, period))
    p.require(len(witness['lower_partners']) == 18, 'positive lower partner witnesses')
    retained = [(r['k_residue'], r['k_period']) for r in witness['exponent_classes']]
    p.require(
        len(retained) == 5 and all(c in classes for c in retained),
        'retained template coverage',
    )
    for i, (a, m) in enumerate(retained):
        for b, n in retained[:i]:
            p.require((a - b) % gcd(m, n) != 0, 'exponent classes overlap')
    p.require(
        sum(Fraction(1, modulus) for _, modulus in retained)
        == Fraction(witness['exponent_density']),
        'exponent-class density',
    )


def switches():
    counts = []
    for c in (1, -1):
        current = Counter()
        for n in range(3, 10001, 2):
            if p.valuation(n + c) >= 2:
                row = p.switch(n, c)
                current[row['case']] += 1
        counts.append(dict(current))
    p.require(
        counts == [{'joined': 1250, 'pair': 1250}, {'pair': 1249, 'joined': 1250}],
        'complete switch domains',
    )
    for k in range(2, 257, 2):
        p.require(p.switch(2**k - 1, 1)['case'] == 'joined', 'even Mersenne family')
    for n in range(1, 1001):
        p.require((15 * n + 1) % 3 != 0 and 15 * n + 1 > 12 * n, 'quinary candidate')
    p.require(
        p.symbolic_barrier() == {'slope_contracting_words': 18440},
        'symbolic word domain',
    )
    for h in range(5, 192, 6):
        w, v = (2 ** (h - 1) - 1) // 3, 2**h - 1
        down, uphill = p.path(w, h - 1), p.path(v, h)
        p.require(w % 3 == 2 and v == 6 * w + 1, 'pair-family residue')
        p.require(
            max(down) == 2 ** (h - 2) and down[-1] in (1, 2), 'bounded lower family'
        )
        p.require(uphill[-1] == 3**h - 1, 'pair-family uphill prefix')
    p.require(p.path(1, 1, c=-1) == [1, 1], 'minus fixed point')
    p.require(p.path(5, 3, c=-1) == [5, 7, 10, 5], 'separate bounded minus cycle')


def compressed_vectors(witness):
    count, nonzero = 0, 0
    p.require(
        {(row['q'], row['c'], row['expanded']) for row in witness['packet_panels']}
        == {(3, 1, False), (3, 1, True), (3, -1, True), (5, 1, False)}
        and len(witness['packet_panels']) == 4,
        'complete packet control domain',
    )
    for panel in witness['packet_panels']:
        q, c, expanded = panel['q'], panel['c'], panel['expanded']
        computed = p.packet_rows(q, c, expanded)
        # JSON normalizes integer keys but the recomputation retains exact integers.
        computed = json.loads(json.dumps(computed))
        p.require(
            computed['rows'] == panel['rows']
            and computed['first_positive_packet'] == panel['first_positive_packet'],
            'whole compressed packet rows',
        )
        for x in (31, 39, 63, 127, 288, 511, 1023):
            b = (q * x + 1) // 2
            roots, heights, _, _ = p.compress(b, q, c, expanded)
            joining = max(heights.values())
            vector = Counter()
            for n in range(1, b + 1):
                if roots[n]:
                    vector[roots[n]] += q - 1 if x // 2 < n <= x else -1
            for height in (joining + 1, 2 * joining + 1):
                rows, labels = p.vectors(x, height, q, c)
                result = Counter()
                for root, value in vector.items():
                    if labels[root] is not None:
                        result[labels[root]] += value
                p.require(clean(result) == rows[x], 'whole signed common-exit identity')
                nonzero += bool(rows[x])
                count += 1
    p.require(
        (count, nonzero) == (56, 30), 'joint identity domain and nonzero coverage'
    )


def boundary_and_discount(witness):
    p.require(
        {(row['q'], row['c'], row['x']) for row in witness['absorbing_panels']}
        == {(q, c, x) for q, c in ((3, 1), (3, -1), (5, 1)) for x in (27, 31, 86, 288)}
        and len(witness['absorbing_panels']) == 12,
        'absorbing panel domain',
    )
    p.require(
        {(row['q'], row['c'], row['A']) for row in witness['adaptive_discount']}
        == {(q, c, h) for q, c in ((3, 1), (3, -1), (5, 1)) for h in (16, 32, 64, 128)}
        and len(witness['adaptive_discount']) == 12,
        'discount panel domain',
    )
    sinks = {
        (3, 1): {1},
        (3, -1): {1, 5, 7, 17, 25, 37, 55, 41, 61, 91},
        (5, 1): {1, 3, 13, 33, 83, 17, 43, 27},
    }
    # Only absorb closed odd cycles, checked under the literal complete odd step.
    for (q, c), points in sinks.items():
        p.require(
            {p.S(n, q, c) for n in points} == points, 'absorbing set is not closed'
        )
    for row in witness['absorbing_panels']:
        q, c, x = row['q'], row['c'], row['x']
        p.require(
            p.boundary_transport(q, c, x, sinks[q, c]) == row['rows'],
            'conservative and absorbing transports',
        )
    for x in range(3, 256, 4):
        b = (3 * x + 1) // 2
        p.require(p.push(p.profile(x, 3), 3, 1).get(b, 0) == 2, 'top support family')
        p.require((3 * (x - 1) + 1) // 2 < b, 'strictly smaller support')
    for row in witness['adaptive_discount']:
        q, c, height = row['q'], row['c'], row['A']
        original, discounted = Counter(), defaultdict(Fraction)
        u = Fraction(height + 1, height)
        for start in range(1, height):
            n, seen, t = start, set(), 0
            while n < height and n not in seen:
                seen.add(n)
                n = p.T(n, q, c)
                t += 1
            if n >= height:
                p.require(t <= height - 1, 'complete first-exit time')
                original[n] += 1
                discounted[n] += u ** (-t)
        largest = max(original.values(), default=0)
        weighted = max(discounted.values(), default=Fraction(0))
        p.require(
            Fraction(largest, 3) <= weighted <= largest, 'adaptive discount comparison'
        )
        p.require(
            largest == row['Phi'] and weighted == Fraction(row['weighted_Phi']),
            'discount witness',
        )


def check(checker):
    witness = json.loads(
        (Path(__file__).parents[1] / 'assets/packet_witnesses.json').read_text()
    )
    raw_duals(witness)
    checker.check(
        'four recomputed raw dictionaries with exact two-sided dual bounds', True
    )
    reserves(witness)
    checker.check(
        '567 native increments and the paid/unpaid first-meeting witnesses', True
    )
    common_cones(witness)
    checker.check(
        '47 complete paths, three core dual dictionaries and persistent cone comparisons',
        True,
    )
    lower_templates(witness)
    checker.check(
        '18 lower partner paths, affine congruences and five disjoint exponent classes',
        True,
    )
    switches()
    checker.check(
        'variable switches, finite symbolic obstruction and pair-height controls', True
    )
    compressed_vectors(witness)
    checker.check(
        'four whole-packet panels and 56 source-level first-exit identities', True
    )
    boundary_and_discount(witness)
    checker.check(
        'absorption, strict support obstruction and adaptive-discount controls', True
    )
