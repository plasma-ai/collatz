"""Check native offset blocks, whole heights, exceptional tests and carry prefixes.

Run from the repository root:
    uv run --no-sync python wiki/research/models_computation/native_offset_descent/evidence/main.py

Uses exact Python integers and Fraction, plus the repository Checker. All inputs
are the explicit words and affine rows below; no workspace data or external
dependencies are read. Full coverage and limitations are in evidence/_index.md.
Expected runtime: a few seconds. Every obligation stays active under python -O.
Finite replays do not certify universal source coverage or infinite returns.
"""

from fractions import Fraction as F
from itertools import product
from math import gcd

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)


def require(condition, label):
    if not CHECK.check(label, bool(condition)):
        raise ValueError(label)


def v2(value):
    value = F(value)
    if value == 0:
        raise ValueError('valuation of zero')
    n, d = abs(value.numerator), value.denominator
    return (n & -n).bit_length() - (d & -d).bit_length()


def numerator(word, coefficient=3):
    total, exponent = 0, 0
    for j, a in enumerate(word):
        total += coefficient ** (len(word) - 1 - j) * 2**exponent
        exponent += a
    return total


def peel_prefix(value, length):
    value = F(value)
    if value.denominator != 1 or value <= 0 or value.numerator % 2 == 0:
        return None
    value = value.numerator
    prefix = []
    for k in range(length - 1, 0, -1):
        if value <= 3**k:
            return None
        a = v2(value - 3**k)
        if a <= 0:
            return None
        prefix.append(a)
        value = (value - 3**k) // 2**a
    return tuple(prefix) if value == 1 else None


def decode(value, length, exponent):
    prefix = peel_prefix(value, length)
    if prefix is None or sum(prefix) >= exponent:
        return None
    return prefix + (exponent - sum(prefix),)


def trace(start, word, coefficient=3, constant=1):
    x = F(start)
    phases = []
    for a in word:
        require(a > 0 and x > 0 and v2(x) == 0, 'positive odd native input')
        raw = coefficient * x + constant
        require(raw > 0 and v2(raw) == a, 'exact native valuation')
        phases.append(x)
        x = raw / 2**a
    height = max(coefficient * q + constant for q in phases)
    require(x <= height, 'endpoint lies below a charged production')
    return phases, x, height


def cycle(word, coefficient=3, constant=1):
    denominator = 2 ** sum(word) - coefficient ** len(word)
    start = F(constant * numerator(word, coefficient), denominator)
    phases, end, height = trace(start, word, coefficient, constant)
    require(end == start, 'exact rational cycle closure')
    return phases, height


def cylinder(word):
    exponent = sum(word)
    modulus = 2 ** (exponent + 1)
    residue = (2**exponent - numerator(word)) * pow(3 ** len(word), -1, modulus)
    return residue % modulus, modulus


def production_lines(word, slope, intercept):
    lines = []
    slope, intercept = F(slope), F(intercept)
    for a in word:
        lines.append((3 * slope, 3 * intercept + 1))
        slope, intercept = 3 * slope / 2**a, (3 * intercept + 1) / 2**a
    return lines


def check_maximum(lines, displayed, lower):
    p, q = map(F, displayed)
    require((p, q) in lines, 'displayed maximum is a production line')
    for s, t in lines:
        require(p >= s and (p - s) * lower + q - t >= 0,
                'affine dominance on the entire real half-line')
    return p, q


# Each row is: source, offset d=e, w, C, prefix, final shift, integer u_min,
# source charge (slope, intercept), target charge, optional wider height domain.
# These are exact inputs transcribed from the displayed mathematical tables.
ROWS = (
    ((2,), 3, 2, 1, (), 0, 3, (12, -8), (3, 1), None),
    ((3, 2), 3, 4, 5, (1,), 0, 3, (48, -8), ('9/2', '5/2'), None),
    ((1, 2, 2), 3, 1, 19, (1, 1), 2, 23, (9, -11), ('27/4', '19/4'), None),
    ((1, 3, 1), 3, 1, 23, (1, 2), 1, 11, (9, -11), ('9/2', '5/2'), None),
    ((1, 1, 1, 4), 3, 1, 103, (2, 1, 1), 2, 73,
     ('81/4', '-89/4'), ('81/16', '103/16'), None),
    ((1, 1, 3, 3, 1), 3, 1, 665, (3, 1, 1, 2), 1, 189,
     ('27/2', '-31/2'), (3, 1), None),
    ((1, 1, 5, 2), 3, 1, 739, (3, 4, 1), 0, 269,
     ('27/2', '-31/2'), (3, 1), None),
    ((3, 1, 3, 3, 1), 3, 5, 227, (1, 1, 1, 2), 1, 47,
     (96, -8), ('81/8', '65/8'), None),
    ((1, 2, 3, 1, 2, 1, 1), 3, 1, 3443, (1, 1, 2, 2, 1, 2), 1, 1095,
     (9, -11), ('27/4', '19/4'), None),
    ((1, 3, 2, 1, 2, 1, 1), 3, 1, 3767, (1, 2, 1, 2, 1, 2), 1, 1019,
     (9, -11), ('729/128', '1085/128'), None),
    ((1,), -1, 1, 1, (), 0, 1, (6, 4), (3, 1), 1),
    ((2, 8, 1, 1), -1, 4, 73, (1, 1, 2), 4, 391,
     (48, 4), ('27/4', '19/4'), 1),
    ((1, 1, 4, 1, 1, 2, 5, 1, 1, 1, 1, 1), -9, 1, 1884553,
     (1, 1, 2, 1, 1, 2, 3, 1, 3, 2, 1), 1, 690407,
     ('27/2', '131/2'), ('729/64', '817/64'), 1),
)


def block_checks():
    for word, delta, w, expected_c, prefix, shift, lower, source_h, target_h, wider in ROWS:
        exponent = sum(word)
        residue, modulus = cylinder(word)
        minimum = residue if residue > 1 else residue + modulus
        require(residue > 0 and residue % 2 == 1, 'source cylinder odd residue')
        require(minimum + delta > 0, 'positive normalized cylinder')
        require(w == v2(residue + delta) < exponent + 1, 'fixed cut valuation')
        require(F(minimum + delta, 2**w) == lower, 'exact integer cut lower bound')
        c = F(numerator(word) + (2**exponent - 3 ** len(word)) * delta, 2**w)
        require(c == expected_c and peel_prefix(c, len(word)) == prefix,
                f'exact offset numerator and unique positive prefix: {word}')
        require(shift == exponent - w - sum(prefix) and shift >= 0,
                'nonnegative final-exponent shift')
        require(numerator(prefix + (shift + 1,)) == c, 'reconstructed numerator')
        height_lower = F(lower if wider is None else wider)
        sh = check_maximum(production_lines(word, 2**w, -delta), source_h, height_lower)
        th = check_maximum(production_lines(prefix + (shift + 1,), 1, 0),
                           target_h, height_lower)
        require(sh[0] >= th[0] and (sh[0] - th[0]) * height_lower + sh[1] - th[1] > 0,
                'strict complete-height descent on entire stated half-line')
        for j in range(64):
            x = minimum + modulus * j
            u = F(x + delta, 2**w)
            _, end, old_height = trace(x, word)
            require(end + delta > 0, 'positive endpoint normalization')
            z = v2(end + delta)
            target = prefix + (shift + z,)
            phases, tail, new_height = trace(u, target)
            require(all(q.denominator == 1 for q in phases + [tail]),
                    'ordinary integer target phases')
            require(tail == (end + delta) / 2**z, 'normalized target endpoint')
            require(sum(target) == exponent + z - w, 'exponent potential balance')
            require(old_height == sh[0] * u + sh[1], 'exact source maximum')
            require(new_height == th[0] * u + th[1] < old_height,
                    'exact target maximum and strict decrease')
    require(all(3 * sum(row[0]) >= 5 * len(row[0]) for row in ROWS[:8]),
            'first eight rows are in the easy exponent range')
    require(F(22, 7) ** 3 < 32 and F(11, 7) < F(5, 3), 'range comparisons')
    print('block certificates: 13 rows, full affine half-lines and 832 integer branches')


def assemble(parts, delta):
    word = sum(parts, ())
    xs, height = cycle(word)
    rows = {(row[0], row[1]): row for row in ROWS}
    target, index = (), 0
    for part in parts:
        row = rows[(part, delta)]
        w, prefix, shift = row[2], row[4], row[5]
        end_index = (index + len(part)) % len(word)
        require(xs[index] + delta > 0 and xs[end_index] + delta > 0,
                'positive rational cut coordinates')
        require(v2(xs[index] + delta) == w, 'rational cut valuation')
        z = v2(xs[end_index] + delta)
        replacement = prefix + (shift + z,)
        _, tail, _ = trace((xs[index] + delta) / 2**w, replacement)
        require(tail == (xs[end_index] + delta) / 2**z, 'block joins next cut')
        target += replacement
        index += len(part)
    ys, new_height = cycle(target)
    require(len(target) == len(word) and sum(target) == sum(word),
            'cyclic count and exponent totals preserved')
    require(ys[0] == (xs[0] + delta) / 2**v2(xs[0] + delta),
            'assembled cycle has normalized anchor')
    return word, target, xs, ys, height, new_height


def rational_checks():
    b, g = ROWS[3][0], ROWS[8][0]
    data = assemble((b, (2,)), 3)
    require(data[1] == (1, 2, 3, 1), 'rational height counterexample word')
    require((min(data[2]), min(data[3]), data[4], data[5]) ==
            (F(85, 47), F(73, 47), F(680, 47), F(716, 47)),
            'all-above-one rational height increase')
    parts = tuple(b if 12 * (j + 1) // 43 > 12 * j // 43 else g for j in range(43))
    word, target, xs, ys, height, new_height = assemble(parts, 3)
    n, exponent = len(word), sum(word)
    denominator = 2**exponent - 3**n
    require((n, exponent) == (253, 401) and set(target) == {1, 2},
            'critical-range balanced fixture and binary target')
    require(exponent == (3**n).bit_length() and (n + exponent) % 2 == 0,
            'least positive exponent and equal parity')
    require((3**n - 1) % denominator != 0, 'fixture avoids first exception')
    require(min(xs) > 14000 and min(ys) > 17000 and min(ys) > min(xs),
            'large minima and increase of minimum')
    require(194397 < height < 194398 and 136533 < new_height < 136534,
            'exact whole-height enclosures')
    require(any(x.denominator != 1 for x in xs) and any(y.denominator != 1 for y in ys),
            'balanced calibration is rational, not ordinary')
    bridge = ROWS[11][0]
    data = assemble((bridge,) + ((1,),) * 8, -1)
    require((min(data[2]), min(data[3]), data[4], data[5]) ==
            (F(529393, 517135), F(660209, 517135),
             F(180009964, 517135), F(59313808, 517135)),
            'minus-one cyclic calibration, including raised minimum')
    w = ROWS[12][0]
    require(any(data[1][j:] + data[1][:j] == w for j in range(len(w))),
            'first target is a rotation of the minus-nine source')
    second = assemble((w,), -9)
    require((second[4], second[5]) == (F(59313808, 517135), F(28067788, 517135)),
            'second finite descent calibration')
    print('rational calibrations: height counterexample, balanced recipe, two-stage repair')


def order_checks():
    types = pairs = 0
    for n in range(2, 33):
        p = 3**n
        for exponent in range(n, 2 * n + 1):
            denominator = 2**exponent - p
            if denominator <= 0:
                continue
            types += 1
            direct = pow(2, exponent, denominator) == 1
            reduced = (p - 1) % denominator == 0
            require(direct == reduced == (gcd(2**exponent - 1, p - 1) == denominator),
                    'first divisor equivalences')
            require(not direct, 'retained finite first-exception absence')
            for lower in range(n, exponent):
                if 2**lower <= p:
                    continue
                pairs += 1
                r = exponent - lower
                direct = pow(2, exponent + lower, denominator) == 1
                reduced = p * p % denominator == 2**r
                require(direct == reduced, 'second divisor and residue equivalence')
                require(not direct, 'retained finite second-exception absence')
    require((types, pairs) == (234, 983), 'retained finite domain coverage')
    # Compute the actual order only in a small domain; no factoring premise.
    for n in range(3, 9):
        p = 3**n
        for exponent in range(p.bit_length(), 2 * n):
            denominator = 2**exponent - p
            value, order = 2 % denominator, 1
            while value != 1:
                value = 2 * value % denominator
                order += 1
                require(order < denominator, 'multiplicative order terminates')
            require((exponent % order == 0) == ((p - 1) % denominator == 0),
                    'first criterion against actual order')
            for lower in range(p.bit_length(), exponent):
                r = exponent - lower
                require(order > exponent, 'order bound in lower-conductor domain')
                require((order == exponent + lower) == ((p * p - 2**r) % denominator == 0),
                        'second criterion against actual order')
    print('exception criteria: 234 types and 983 lower pairs; small exact-order cross-check')


def control_checks():
    fixtures = (
        ((1, 2, 1, 4), (1, 1, 1, 5), '17/35', '13/35', '272/35', '416/35', False),
        ((1, 2, 1, 2, 3, 2), (1, 1, 1, 1, 2, 5),
         '1469/1319', '697/1319', '14444/1319', '27980/1319', True),
        ((1, 2, 1, 1, 1, 5, 2), (1, 1, 2, 1, 1, 2, 5),
         '4823/6005', '2707/6005', '141728/6005', '107492/6005', True),
    )
    for source, target, old, new, height, new_height, matched in fixtures:
        xs, hs = cycle(source)
        ys, ht = cycle(target)
        require((xs[0], ys[0], hs, ht) == tuple(map(F, (old, new, height, new_height))),
                'native seam anchor and full-height fixture')
        w = v2(xs[0] + 1)
        denominator = 2 ** sum(source) - 3 ** len(source)
        require(ys[0] == (xs[0] + 1) / 2**w, 'native plus-neighbor anchor')
        require(decode(denominator * ys[0], len(source), sum(source)) == target,
                'unique whole-word decoder')
        require((target[-1] >= source[-1] + w) == matched, 'family width inclusion')
    controls = (
        (5, 1, (1, 1, 5), (13, 33, 83), 416),
        (5, 1, (1, 3, 3), (17, 43, 27), 216),
        (3, -1, (1, 2), (5, 7), 20),
        (3, -1, (1, 1, 1, 2, 1, 1, 4), (17, 25, 37, 55, 41, 61, 91), 272),
    )
    for coefficient, constant, word, phases, height in controls:
        xs, hs = cycle(word, coefficient, constant)
        require(tuple(xs) == phases and hs == height, 'specified control cycle and height')
    require((33 + 1) // 2 == 17 and (27 - 1) // 2 == 13,
            'production-five neighbor transfers in both height directions')
    for n in range(1, 8):
        xs, height = cycle((2,) * n)
        require(xs == [F(1)] * n and height == 4, 'terminal repetitions keep whole height')
    xs, _ = cycle((1, 1, 3))
    _, tail, _ = trace(F(7, 5), (1, 2, 1))
    require(xs == [F(19, 5), F(31, 5), F(49, 5)] and tail == xs[0],
            'all-odd minus neighbor merges into the source')
    require((v2(3 * 19 + 1), v2(5 * 19 + 1), v2(3 * 19 - 1)) == (1, 5, 3),
            'offset-three source certificate fails on both controls')
    print('controls: matched and unmatched heights, four control cycles, terminal repetitions')


def renewal_checks():
    for source, sequence in (
        ((1, 3, 1), (23, 19, 17)),
        ((1, 2, 3, 1, 2, 1, 1), (3443, 1513)),
        ((1, 3, 2, 1, 2, 1, 1), (3767, 1675)),
    ):
        n, exponent = len(source), sum(source)
        denominator = 2**exponent - 3**n
        value = F(numerator(source))
        for i, expected in enumerate(sequence):
            value = (value + 3 * denominator) / 2
            require(value == expected, 'fixed-cut numerator update')
            require((decode(value, n, exponent) is None) == (i == len(sequence) - 1),
                    'exact positive-word peel failure')
    b, g = (1, 2, 2), (1, 1, 2, 2, 1, 2, 2)
    checked = 0
    for count in range(6):
        for suffix in product((b, g), repeat=count):
            word = g + sum(suffix, ())
            residue, _ = cylinder(word)
            w = v2(residue + 3)
            c = F(numerator(word) + 3 * (2 ** sum(word) - 3 ** len(word)), 2**w)
            prefix = peel_prefix(c, len(word))
            require(prefix is None or sum(word) - w - sum(prefix) < 0,
                    'bounded target coupling has no unconditional prefix certificate')
            checked += 1
    require(checked == 63, 'complete target-coupling test through five following blocks')
    print('failed renewal repair: exact numerator failures and 63 bounded target couplings')


def carry_checks():
    count = 0
    for length in range(3, 41):
        for t in range(1, 32, 2):
            x = 2 ** (length + 1) * t - 1
            y = 2**length * t + 1
            first_source = 3 * x + 1
            target_maximum = 0
            steps = (length - 1) // 2
            for j in range(steps):
                require(v2(3 * x + 1) == 1 and v2(3 * y + 1) == 2,
                        'synchronized long-ascent native valuations')
                target_maximum = max(target_maximum, 3 * y + 1)
                x, y = (3 * x + 1) // 2, (3 * y + 1) // 4
                k = j + 1
                require(x == 3**k * 2 ** (length + 1 - k) * t - 1,
                        'closed source prefix formula')
                require(y == 3**k * 2 ** (length - 2 * k) * t + 1,
                        'closed target prefix formula')
                require(y == F(x + 2 ** (k + 1) + 1, 2 ** (k + 1)) and y > 1,
                        'compressed carry and positive target')
            require(target_maximum == 3 * 2**length * t + 4 < first_source,
                    'strict whole-prefix charge bound')
            expected = 1 if length % 2 else 2 + v2(3 ** (length // 2) * t + 1)
            require(v2(3 * y + 1) == expected, 'exact next target exponent')
            count += 1
    require(count == 608, 'complete declared carry-prefix domain')
    print('carry prefixes: 608 exact integer pairs and next-transition valuations')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    block_checks()
    rational_checks()
    order_checks()
    control_checks()
    renewal_checks()
    carry_checks()
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
