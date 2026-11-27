"""Guarded center copies and the complete finite bank of terminal exits.

Rational constants select finite native words. They never replace a
positive original or certify its infinite trajectory. No cached inputs.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction as Q

from .common import PBAD, B, V, affine, crt_native, follow, require, step
from .escape import terminal_family


def shadow(coefficient, constant, limit=12000):
    seen, letters, entries = {}, [], []
    for clock in range(limit + 1):
        if constant in seen:
            start = seen[constant]
            return dict(
                entry=start,
                period=clock - start,
                word=''.join(letters[:start]),
                cycle_word=''.join(letters[start:]),
                coefficient=entries[start][0],
                constant=entries[start][1],
            )
        require(constant.denominator & 1, 'odd shadow denominator')
        seen[constant] = clock
        entries.append((coefficient, constant))
        odd = constant.numerator & 1
        letters.append('O' if odd else 'E')
        constant = (3 * constant + 1) / 2 if odd else constant / 2
        coefficient *= Q(3 if odd else 1, 2)
    raise ValueError('shadow did not close inside the declared finite bound')


def closed_orbit(x, a=3, c=1, cap=100000):
    seen, path = {}, []
    while x not in seen and len(path) < cap:
        seen[x] = len(path)
        path.append(x)
        x = step(x, a, c)
    require(x in seen, 'control orbit closes inside declared cap')
    return path, path[seen[x] :]


def copy_checks():
    A, C, D = affine(V)
    require((A, D) == (3**7, 2**11) and C == 17 * (A - D), 'V center identity')
    fixtures = []
    for r in (37, 38, 53, 80):
        W = 'OOE' + V * r + B * 7 + PBAD
        n = crt_native(W + 'OOEO' + 'OEO' * 20)
        x0, xr = follow(n, 'OOE'), follow(n, 'OOE' + V * r)
        require(xr % 2 == 0, 'source guard includes the next even letter')
        require(
            (x0 + 17) % 2 ** (11 * r) == 0 and ((x0 + 17) // 2 ** (11 * r)) & 1,
            'exact center valuation',
        )
        for j in (1, 2, 7, 11, 12, 22, 11 * r):
            ell = (j + 10) // 11
            m = Q(x0 + 17, 2**j) - 17
            require(
                m.denominator == 1 and 0 < m < n, 'positive original-paid fixture head'
            )
            target = Q(2 ** (11 * ell - j) * (xr + 17), 3 ** (7 * ell)) - 17
            require(
                target.denominator == 1
                and follow(m.numerator, V * (r - ell)) == target,
                'literal native guarded copy',
            )
            fixtures.append(dict(r=r, deletion=j))

    x, m = 29360145, 14680081
    require(
        (x, m) == (17 + 7 * 2**22, 17 + 7 * 2**21) and 0 < m < x,
        'paid 3x-1 center control',
    )
    require(follow(x, V * 2, c=-1) == 17 + 7 * 3**14, 'two full native control blocks')
    require(
        2 * (follow(m, V, c=-1) - 17) == follow(x, V, c=-1) - 17,
        'nonempty copied control block',
    )
    source_path, source_cycle = closed_orbit(x, c=-1)
    head_path, head_cycle = closed_orbit(m, c=-1)
    require(
        len(source_cycle) == 11
        and 17 in source_cycle
        and head_cycle == [1]
        and head_path.index(1) == 168,
        'control cycles and finite helper certificate',
    )
    require(set(source_path).isdisjoint(head_path), 'disjoint actual control paths')
    for a, c in ((3, -1), (5, 1)):
        for original, head in ((5, 1), (17, 1)):
            px, _ = closed_orbit(original, a, c)
            ph, _ = closed_orbit(head, a, c)
            require(set(px).isdisjoint(ph), 'true top-bit control remains unresolved')
    return dict(
        fixtures=fixtures,
        control_source=x,
        control_head=m,
        control_head_clock=168,
        control_source_cycle=source_cycle,
    )


EXPECTED_FORMS = {
    (-925, 1): (4, 582),
    (-869, 1): (10, 583),
    (-819, 2): (47, 579),
    (-773, 1): (23, 525),
    (-759, 2): (4, 555),
    (-757, 1): (19, 521),
    (-689, 1): (45, 499),
    (-657, 1): (50, 443),
    (-617, 1): (15, 394),
    (-611, 1): (4, 380),
    (-555, 1): (26, 387),
    (-549, 1): (9, 356),
    (-509, 1): (23, 362),
    (-507, 2): (11, 284),
    (-477, 1): (21, 314),
    (-447, 2): (5, 207),
    (-431, 1): (6, 266),
    (-417, 2): (9, 293),
    (-413, 1): (46, 274),
    (-373, 1): (1, 239),
    (-369, 1): (25, 216),
    (-357, 1): (12, 174),
    (-333, 1): (1, 176),
    (-329, 1): (2, 183),
    (-293, 2): (17, 157),
    (-291, 2): (28, 185),
    (-267, 2): (13, 122),
    (-235, 2): (17, 116),
    (-231, 1): (18, 103),
    (-221, 1): (23, 117),
    (-195, 1): (16, 75),
    (-185, 1): (6, 54),
    (-159, 2): (3, 26),
    (-155, 1): (3, 42),
    (-125, 1): (4, 27),
    (-117, 1): (7, 36),
    (23, 1): (6, 17),
    (33, 1): (2, 10),
}


def bank_checks():
    family = terminal_family(r=53)
    e0 = int(family['e'])
    AN, BN, DN = (int(family[k]) for k in ('n_coeff', 'n_const', 'n_denom'))
    require(
        128 * AN > DN > 64 * AN and e0 > abs(BN).bit_length() + 610,
        'terminal original pays all 583 positive copies',
    )
    AK, BK, DK = 2**64, 2**64 - 5 * 3**43, 3**43
    AT, CT, DT = affine(B * 7 + PBAD)
    Aend, Bend = Q(DT * AK, AT * DK), Q(DT * BK - CT * DK, AT * DK)
    source_shadow = shadow(Aend, Bend)
    require(
        source_shadow['constant'] == -1 and source_shadow['period'] == 1,
        'source constant reaches the negative fixed point',
    )
    negative, forms, maximum_entry = [], defaultdict(list), 0
    for j in range(1, 584):
        ell = (j + 10) // 11
        scale = Q(2 ** (11 * ell - j), 3 ** (7 * ell))
        coefficient, constant = scale * Aend, scale * (Bend + 17) - 17
        row = shadow(coefficient, constant)
        A, C, D = affine(row['word'])
        require(
            Q(A, D) * coefficient == row['coefficient']
            and Q(A, D) * constant + Q(C, D) == row['constant'],
            'independent affine replay of each shadow word',
        )
        require(
            e0 > row['entry'] + coefficient.denominator.bit_length() + 10,
            'every finite word is native for the full exponent class',
        )
        maximum_entry = max(maximum_entry, row['entry'])
        coefficient, constant = row['coefficient'], row['constant']
        if j in (4, 14):
            require(
                coefficient == Q(3, 16)
                and constant == -10
                and row['cycle_word'] == 'EOO'
                and row['entry'] == (490 if j == 4 else 491),
                'two cubic-square entries',
            )
            negative.append(j)
            continue
        require(
            constant in (1, 2) and row['period'] == 2,
            'all remaining shadows enter the positive cycle',
        )
        if constant == 1:
            coefficient *= Q(3, 2)
        numerator, denominator, a, b = (
            coefficient.numerator,
            coefficient.denominator,
            0,
            0,
        )
        while numerator % 3 == 0:
            numerator //= 3
            a += 1
        while denominator % 2 == 0:
            denominator //= 2
            b += 1
        require(
            numerator == denominator == 1, 'pure 2,3 coefficient after normalization'
        )
        shift, add = (2 * a - b - 1, 1) if b % 2 == 0 else (2 * a - b, 2)
        require(e0 > b + 200 and shift % 2 == 1, 'full-family macro parameters')
        ee = 6 * ((max(b, 200) // 6) + 10) + 3
        start = 2 + 3**a * 2 ** (ee - b)
        macro = (
            'EO' * ((ee - b - 1) // 2) + 'E' if b % 2 == 0 else 'EO' * ((ee - b) // 2)
        )
        end = follow(start, macro)
        require(
            end == 3 ** ((ee + shift) // 2) + add, 'literal positive exit calibration'
        )
        require(
            3 ** (ee - 3) - 1 > 3 ** (ee // 3 - 1) * (end + 1),
            'clock bound calibration',
        )
        forms[(shift, add)].append(j)
    require(
        negative == [4, 14] and maximum_entry == 1413, 'complete finite shadow census'
    )
    require(
        {key: (len(js), max(js)) for key, js in forms.items()} == EXPECTED_FORMS,
        'every one of the 38 normal forms and all 581 members',
    )
    for e in (99, 105, 111, 303, 999):
        source = follow(2**e - 6, 'EOEE' + 'O' * (e - 4))
        helper = follow(3 * 2 ** (e - 4) - 10, 'EOO' * ((e - 6) // 3) + 'EO')
        q = e // 3 - 1
        require(
            source == 3 ** (3 * q) - 1 and helper == 3 ** (2 * q) - 7,
            'literal native cubic-square calibration',
        )
        require(source > 3**q * (helper + 1), 'cubic-square local clock lower bound')
        require(
            source > 3 ** ((e - 31) // 2) * (3 ** ((e + 23) // 2) + 2),
            'half-center stronger clock lower bound',
        )
    return dict(
        deletions=583,
        negative_deletions=negative,
        maximum_entry=maximum_entry,
        positive_forms=[
            dict(shift=c, add=d, deletions=js, cheapest_deletion=max(js))
            for (c, d), js in sorted(forms.items())
        ],
        exponent_class=dict(e0=str(e0), period=family['period']),
    )
