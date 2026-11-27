"""Exact finite seam evidence; general implications use the written proofs."""

from __future__ import annotations

from fractions import Fraction
from math import gcd

from util.arithmetic import require
from util.pair_graph import step
from util.seam_words import cycles


def prefixes(word, m=3, s=1):
    a, b, q = (1, 0, 1)
    out = [(a, b, q)]
    for e in word:
        if e:
            a, b = (m * a, m * b + s * q)
        q *= 2
        out.append((a, b, q))
    return out


def ceil_div(a, b):
    return -(-a // b)


def region(word, caps, m=3, s=1):
    require(
        len(caps) == len(word) + 1, 'One cap for every phase, including the endpoint'
    )
    pref = prefixes(word, m, s)
    lower = max((ceil_div(q - b, a) for a, b, q in pref))
    upper = min((((cap - 1) * q - b) // a for cap, (a, b, q) in zip(caps, pref)))
    a, b, q = pref[-1]
    residue = -b * pow(a, -1, q) % q
    first = lower + (residue - lower) % q
    count = max(0, (upper - first) // q + 1)
    result = {
        'interval': [lower, upper],
        'residue': residue,
        'index': q,
        'count': count,
        'first': first if count else None,
        'raw_open_interval': [
            str(max((Fraction(-b, a) for a, b, q in pref))),
            str(min((Fraction(cap * q - b, a) for cap, (a, b, q) in zip(caps, pref)))),
        ],
    }
    for x in range(first, upper + 1, q):
        y = x
        require(1 <= y < caps[0], 'Initial height')
        for j, e in enumerate(word):
            require(y % 2 == e, 'Literal parity cylinder')
            y = step(y, s, m)
            require(1 <= y < caps[j + 1], 'Every internal and final height')
    return result


def calibration(name, word, cap, m=3, s=1):
    pref = prefixes(word, m, s)
    a, b, q = pref[-1]
    d = q - a
    b_unit = prefixes(word, m, 1)[-1][1]
    conductor = abs(d) // gcd(abs(d), b_unit)
    fixed = Fraction(b, d)
    rr = region(word, [cap] * (len(word) + 1), m, s)
    integer = fixed.denominator == 1
    require(integer == (s % conductor == 0), 'Primitive offset conductor')
    hit = (
        integer
        and rr['interval'][0] <= fixed <= rr['interval'][1]
        and ((int(fixed) - rr['residue']) % q == 0)
    )
    raw_hit = (
        Fraction(rr['raw_open_interval'][0])
        < fixed
        < Fraction(rr['raw_open_interval'][1])
    )
    if hit:
        x = int(fixed)
        for e in word:
            require(x % 2 == e and 1 <= x < cap, 'Closed full-height integer point')
            x = step(x, s, m)
        require(x == fixed, 'Cyclic endpoint equation')
    result = {
        'name': name,
        'm': m,
        's': s,
        'word': ''.join(map(str, word)),
        'cap': cap,
        'D': d,
        'primitive_offset_index': conductor,
        'cyclic_point': str(fixed),
        'cyclic_integer_hit': hit,
        'cyclic_real_height_hit': raw_hit,
        **rr,
    }
    expected = {
        (3, 1, '10', 3): ([1, 1], 1, 4, 1, '1'),
        (3, 1, '11100', 16): ([1, 3], 23, 32, 5, '19/5'),
        (3, 5, '11100', 77): ([1, 19], 19, 32, 5, '19'),
        (3, 1, '1100', 3): ([2, 0], 3, 16, 7, '5/7'),
        (3, 7, '1100', 21): ([1, 5], 5, 16, 7, '5'),
        (3, -1, '110', 11): ([2, 5], 5, 8, 1, '5'),
        (3, -1, '11110111000', 137): ([3, 17], 17, 2048, 1, '17'),
        (5, 1, '1110000', 209): ([1, 13], 13, 128, 1, '13'),
        (5, 1, '1100100', 109): ([1, 17], 17, 128, 1, '17'),
        (5, 1, '1110000', 108): ([1, 6], 13, 128, 1, '13'),
        (5, 1, '1100100', 208): ([1, 32], 17, 128, 1, '17'),
        (3, 13, '11111000', 2786): ([1, 355], 211, 256, 13, '211'),
    }
    key = m, s, result['word'], cap
    if key in expected:
        actual = (rr['interval'], rr['residue'], rr['index'], conductor, str(fixed))
        require(actual == expected[key], 'Displayed full-word calibration row')
    if name == 'long-block source':
        require(
            d == 2428309 and conductor == 13 and fixed == 131,
            'Source raw denominator and primitive conductor',
        )
    return result


def run_checks():
    terminal = calibration('literal terminal', [1, 0], 3)
    rational19 = calibration('19/5 unit', [1, 1, 1, 0, 0], 16)
    clear19 = calibration('19/5 cleared at offset 5', [1, 1, 1, 0, 0], 77, s=5)
    rational5 = calibration('5/7 unit', [1, 1, 0, 0], 3)
    clear5 = calibration('5/7 cleared at offset 7', [1, 1, 0, 0], 21, s=7)
    require(terminal['cyclic_integer_hit'], 'Literal terminal accepted')
    require(
        not rational19['cyclic_integer_hit'] and (not rational5['cyclic_integer_hit']),
        'Rational controls are not integer points',
    )
    require(
        rational19['cyclic_real_height_hit'] and rational5['cyclic_real_height_hit'],
        'Rational controls pass the real height region',
    )
    require(
        rational19['raw_open_interval'] == ['0', '109/27']
        and rational5['raw_open_interval'] == ['0', '7/9'],
        'Displayed rational real regions',
    )
    require(
        clear19['cyclic_integer_hit'] and clear5['cyclic_integer_hit'],
        'Offset clearings accepted',
    )
    for m, s, starts in ((3, -1, (5, 17)), (5, 1, (13, 17))):
        for source in cycles(1000, m, s):
            if min(source) in starts:
                result = calibration(
                    f'native through {min(source)}',
                    [x % 2 for x in source],
                    max(source) + 1,
                    m,
                    s,
                )
                require(result['cyclic_integer_hit'], 'Native integer control accepted')
    for minimum, cap, expected in ((13, 108, False), (17, 208, True)):
        source = next((c for c in cycles(1000, 5, 1) if min(c) == minimum))
        result = calibration(
            f'native 5x+1 target through {minimum} below {cap}',
            [x % 2 for x in source],
            cap,
            5,
            1,
        )
        require(
            result['cyclic_integer_hit'] == expected,
            'Full height matters independently of integrality',
        )
    source = next((c for c in cycles(2786, 3, 13) if min(c) == 131))
    target = [211, 323, 491, 743, 1121, 1688, 844, 422]
    calibration('long-block source', [x % 2 for x in source], 2787, s=13)
    calibration(
        'long-block target under source maximum', [x % 2 for x in target], 2786, s=13
    )
    for j, length, source_label, expected, expected_count in (
        (2, 6, 716, 491, 11),
        (4, 12, 2174, 1121, 1),
        (4, 12, 1087, None, 0),
    ):
        word = [target[(j + h) % len(target)] % 2 for h in range(length)]
        rr = region(word, [source_label] + [2786] * (length - 1) + [source_label], s=13)
        require(rr['count'] == expected_count, 'Exact seam-region lattice count')
        rows = {
            716: ([1, 715], 43, 64),
            2174: ([1, 1852], 1121, 4096),
            1087: ([1, 1086], 1121, 4096),
        }
        require(
            (rr['interval'], rr['residue'], rr['index']) == rows[source_label],
            'Displayed local region row',
        )
        if expected is not None:
            require(
                rr['interval'][0] <= expected <= rr['interval'][1]
                and (expected - rr['residue']) % rr['index'] == 0,
                'Chosen integer seam lies in region',
            )
