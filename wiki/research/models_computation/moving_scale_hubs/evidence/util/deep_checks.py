"""Exact retained certificates and complete first-dip tests; no fitted upper law."""

from __future__ import annotations

import json
from collections import Counter
from fractions import Fraction
from pathlib import Path

from util import deep_return, saturation, single_height, spacing
from util.graph import step
from util.short_floor import floor149

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def certificate_rows(depth):
    modulus = 3**depth
    small = modulus // 3
    result = {}
    for m in range(modulus):
        if not m % 3:
            continue
        e0 = 1 if m % 3 == 2 else 2
        row = []
        for e in range(e0, e0 + 54, 2):
            z = pow(2, e, modulus) * m % modulus
            if z % 3 != 1:
                raise ValueError('nonintegral inverse residue')
            r = (z - 1) // 3
            if r % 3:
                row.append((e, r))
        if len(row) != 18:
            raise ValueError('eighteen fertile children required')
        result[m] = row
    for e in range(1, 55):
        roots = sorted(r for row in result.values() for s, r in row if s == e)
        if roots != [r for r in range(small) if r % 3]:
            raise ValueError('column coverage for the kernel ceiling')
    return result


def certificate(filename):
    data = json.loads((ASSETS / filename).read_text())
    depth = data['depth']
    theta = Fraction(data['theta'])
    lower = data['direction'] == 'lower'
    cv = {int(m): Fraction(c) for m, c in data['vector'].items()}
    rows = certificate_rows(depth)
    if set(cv) != set(rows) or min(cv.values()) <= 0:
        raise ValueError('class vector domain and positivity')
    if data['smax'] != 54 or Fraction(data['delta']) != Fraction(1, 32):
        raise ValueError('certificate kernel changed')
    weights = {}
    for e in range(1, 55):
        w = floor149.derive_weight(e, theta.numerator, theta.denominator)
        if not floor149.weight_sound(e, w, theta.numerator, theta.denominator):
            raise ValueError('unsound lower branch weight')
        if not lower:
            w += Fraction(1, 2**48)
            p, q = theta.numerator, theta.denominator
            sound = (
                w.numerator ** (32 * q) * 2**p >= w.denominator ** (32 * q)
                if e == 1
                else w.numerator**q * 2 ** (p * e) >= 3**p * w.denominator**q
            )
            if not sound:
                raise ValueError('unsound upper branch weight')
        weights[e] = w
    small = 3 ** (depth - 1)
    mins = {r: min(cv[r + j * small] for j in range(3)) for r in range(small) if r % 3}
    margins = [
        sum(weights[e] * mins[r] for e, r in row) - cv[m] for m, row in rows.items()
    ]
    if (lower and min(margins) <= 0) or (not lower and max(margins) >= 0):
        raise ValueError('certificate does not separate every row')
    return min(margins) if lower else max(margins)


def check(checker):
    margin = certificate('boxed_243_21_32.json')
    checker.check(
        '162 exact modulus-243 lower rows at 21/32',
        margin == Fraction(223959629327957747184957, 19342813113834066795298816),
    )
    checker.check(
        'modulus-243 upper supersolution at 43/64',
        certificate('boxed_243_43_64_upper.json') < 0,
    )
    checker.check(
        'modulus-81 upper supersolution at 21/32',
        certificate('boxed_81_21_32_upper.json') < 0,
    )
    for depth in range(2, 7):
        certificate_rows(depth)
    radical_bound = 1 + Fraction(57, 25) / (Fraction(1681, 1000) * Fraction(681, 1000))
    checker.check(
        'exact radical bounds for the all-modulus kernel ceiling',
        Fraction(57, 25) ** 4 > 27
        and Fraction(1681, 1000) ** 4 < 8
        and radical_bound == Fraction(1141587, 381587) < 3,
    )

    inputs = [n for n in range(1, 4001, 2) if n % 3]
    inputs += [
        2**k + d for k in range(16, 257, 16) for d in (-1, 1, 17) if (2**k + d) % 3
    ]
    for w in inputs:
        _, _, peak, _ = single_height.code_pair(w)
        A = 1 << (2 * peak).bit_length()
        for shift in range(4):
            single_height.endpoint(w, A << shift)
    boxes = 0
    for m in single_height.CV:
        root = m + (243 if m % 2 == 0 else 486)
        n, seen = root, set()
        while n != 1:
            if n in seen or len(seen) >= 20000:
                raise ValueError('unresolved nonperiodic test root')
            seen.add(n)
            n = step(n, 3, 1)
        for y in (54, 55, 58):
            single_height.construct(root, y)
            boxes += 1
    populations = []
    for r in (5, 341, 21845):
        leaves, _ = single_height.construct(r, 58)
        coded = [single_height.endpoint(n, 2**128) for n in leaves]
        counts = Counter(v for _, v, _ in coded)
        pop = {b for b, _, _ in coded}
        if max(counts.values()) > 18660 or len(pop) * 18660 < len(leaves):
            raise ValueError('selected integer multiplicity')
        if any(not pop.isdisjoint(other) for other in populations):
            raise ValueError('different incoming cones merged early')
        populations.append(pop)
    killed = single_height.two_cones(1)
    exiting = single_height.two_cones(3 * 2**511 - 1, 512)
    checker.check(
        '5396 height tests, 486 boxes, and two actual cone populations',
        len(inputs) * 4 == 5396
        and boxes == 486
        and killed['counts'] == [188, 307]
        and killed['ordered_pairs'] == 115432
        and exiting['counts'] == [222, 562]
        and exiting['ordered_pairs'] == 249528,
    )

    spacing_rows = {}
    for q, c, selected in ((3, 1, True), (3, -1, True), (5, 1, False)):
        for e in range(12, 17):
            A = 2**e
            extra = [2144] if (q, c, A) == (3, 1, 32768) else None
            spacing_rows[q, c, A] = spacing.run(A, q, c, selected, extra)
    row = next(t for t in spacing_rows[3, 1, 32768]['tests'] if t['R'] == 2144)
    packet = row['packet_moment']
    checker.check(
        'actual aggregate one-packet-factor counterexample',
        packet['unit_fork'] == '1/256'
        and packet['weighted_fork'] == '9/128'
        and packet['maximum_packet'] == 12
        and not packet['linear_bound_holds']
        and packet['local_failure']['meeting'] == 3007
        and packet['local_failure']['exit'] == 74222
        and sorted(packet['local_failure']['low_roots']) == [937, 2111],
    )
    boundary = next(t for t in spacing_rows[3, 1, 16384]['tests'] if t['R'] == 2048)
    checker.check(
        'unit collapse loses a boundary fork',
        boundary['packet_moment']['unit_fork'] == '0'
        and boundary['W_bad'] == '1/16'
        and boundary['boundary_fork']['root'] == 1819
        and boundary['boundary_fork']['children'] == [2425, 9701]
        and boundary['boundary_fork']['sources'] == [(6809, 7), (6467, 2)]
        and boundary['boundary_fork']['exit'] == 34991
        and (8 * 6809 - 1) // 3 == 18157
        and (8 * 6467 - 1) // 3 == 17245,
    )
    sparse = spacing.sparse_tests()
    checker.check('complete thin-band branching components', len(sparse) == 9)

    deep_rows = {}
    expected = {
        (3, 1): [2, 4, 35, 1, 17, 32, 81],
        (3, -1): [0, 0, 0, 23, 32, 13, 0],
        (5, 1): [2, 4, 22, 98, 244, 754, 1552],
    }
    for q, c, selected in ((3, 1, True), (3, -1, True), (5, 1, False)):
        values = []
        for e in (7, 9, 11, 13, 15, 17, 18):
            A = 2**e
            result = deep_return.run(A, q, c, selected)
            R = 2 ** ((5 * e + 7) // 8)
            row = next(t for t in result['tests'] if t['R'] == R)
            deep_rows[q, c, A] = row
            values.append(row['deep_escape_sources'])
            if (q, c, A) in spacing_rows:
                for test in result['tests']:
                    cutoff = test['R']
                    N, K = result['total_escape_sources'], result['K']
                    if cutoff < 4 * K:
                        continue
                    L = test['deep_escape_sources']
                    bound = (
                        Fraction(6 * N, cutoff)
                        * (2 * K + 1)
                        * (1 + Fraction(2 * A * K, cutoff))
                    )
                    bound += L * (L - 1) + Fraction(4 * N * L, cutoff)
                    if Fraction(spacing_rows[q, c, A]['W']) > bound:
                        raise ValueError('ordinary deep-return upper reduction')
        checker.check(
            f'complete deep-return controls for {q}x{c:+}', values == expected[q, c]
        )
    small = deep_rows[3, 1, 128]
    checker.check(
        'constant-one escape and zero-defect proposals fail',
        small['initial_potential'] == 154
        and small['gambler_constant'] == '256/77'
        and small['stopped_balance']['signed_defect'] == 1100,
    )
    medium = deep_rows[3, 1, 2048]
    cancellation = deep_rows[3, 1, 8192]['stopped_balance']
    checker.check(
        'record defect and signed cancellation witnesses',
        medium['gambler_constant'] == '35840/2383'
        and cancellation['net_drift_over_initial'] == '-11239/12912'
        and cancellation['positive_drift_over_initial'] == '2006539/154944',
    )

    for q, c, selected in ((3, 1, True), (3, -1, True), (5, 1, False)):
        previous = Fraction(1)
        for e in range(7, 16):
            row = saturation.run(2**e, q, c, selected)
            mass = Fraction(row['escape'])
            if not (mass <= previous and Fraction(row['capped']) <= 2 * mass):
                raise ValueError('escape monotonicity or capped majorant')
            previous = mass
    checker.check('27 complete saturation and persistence graphs', True)
    checker.check(
        'positive periodic contraction fails on exiting integers',
        step(2591, 3, 1) == 3887
        and step(3887, 3, 1) == 5831
        and 2591 % 81 == 3887 % 81 == 80
        and 2591 < 3887 < 4096 <= 5831,
    )
    n, prefix_peak = 31, 31
    for _ in range(5):
        n = step(n, 3, 1)
        prefix_peak = max(prefix_peak, n)
    checker.check(
        'all-odd prefix peak is not a complete record bound',
        prefix_peak == 242 and saturation.maximum(31, 3, 1) == (4616, 'cycle'),
    )
    print(
        'Deep-return scope: exact class certificates; 15 spacing graphs; '
        '9 sparse components; 21 first-dip graphs; 27 saturation graphs.'
    )
