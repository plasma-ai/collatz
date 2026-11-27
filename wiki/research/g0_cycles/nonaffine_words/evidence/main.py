"""Exact evidence for L2780-L2786 and the non-affine word descent controls.

Run from the repository root with uv run --no-sync python -O <this path>.
All arithmetic is integer or rational, except that SymPy is used for exact
integer polynomial resultants. The full run includes both complete cells,
finite dictionaries, rational trajectories, finite translation intervals,
and source-only adaptive constructions. It does not prove ordinary coverage.
"""

from fractions import Fraction as Q
from math import comb, gcd

from tools import Checker, evidence_parser
from util.suppliers import adaptive, translation_path
from util.words import (
    all_phase_maximum_guard,
    canonical,
    carry,
    compositions,
    conductor,
    cycle,
    decode,
    primitive,
    rational_trajectory,
    step,
    uword,
    vfour,
    vthree,
)

W347 = (1, 1, 1, 1, 2, 2, 4, 1, 2, 1, 2, 2, 1, 1, 1, 1, 3)
W187 = (1, 1, 1, 1, 1, 2, 1, 1, 2, 1, 2, 3, 2, 1, 1, 1, 5)
W131 = (1, 1, 1, 3, 1, 1, 1, 1, 1, 2, 1, 2, 1, 2, 5)
WRATIONAL = (1,) * 12 + (2, 3, 7)
Q0 = 2428309


def integer_cycle(check, word, multiplier=3, forcing=1):
    values = cycle(word, multiplier, forcing)
    check.check('all phases integer', all(x.denominator == 1 for x in values))
    return values


def height_witnesses(check):
    cases = (
        (W347, 5, (1, 1, 1, 2, 2, 2, 3, 1, 1, 0, 0, 3, 2, 2, 2, 2, 2), 2773, 17),
        (W131, 13, (0, 0, 1, 1, 0, 1, 1, 2, 2, 3, 3, 3, 3, 3, 3), 557, 5),
    )
    for word, forcing, heights, maximum, period in cases:
        target = tuple(
            e + heights[(i + 1) % len(word)] - heights[i] for i, e in enumerate(word)
        )
        check.check('positive target exponents', min(target) >= 1)
        prefix, weighted = 0, 0
        for i, e in enumerate(word):
            weighted += 3 ** (len(word) - 1 - i) * 2 ** (prefix + heights[i])
            prefix += e
        check.check(
            'height numerator identity', 2 ** heights[0] * carry(target) == weighted
        )
        ell = abs(conductor(word)) // gcd(abs(conductor(word)), forcing)
        check.check('full conductor cancellation', weighted % ell == 0)
        inverse = tuple(
            e - heights[(i + 1) % len(word)] + heights[i] for i, e in enumerate(target)
        )
        check.check('decorated inverse word', inverse == word)
        xs = integer_cycle(check, word, forcing=forcing)
        ys = integer_cycle(check, target, forcing=forcing)
        check.check(
            'original primitive rank decreases',
            (len(primitive(target)), max(ys)) < (len(primitive(word)), max(xs)),
        )
        check.check(
            'height witness pin',
            max(ys) == maximum and len(primitive(target)) == period,
        )
        carries = [2**h * y - x for h, x, y in zip(heights, xs, ys)]
        for i, e in enumerate(word):
            check.check(
                'literal height carry row',
                2**e * carries[(i + 1) % len(word)]
                == 3 * carries[i] + forcing * (2 ** heights[i] - 1),
            )
    word = WRATIONAL
    maxima = (
        2188171493,
        326597093,
        225737189,
        153933605,
        138746753,
        124033205,
        111121589,
        104043701,
    )
    moves = (
        (5, 9, 4),
        (2, 12, 2),
        (2, 12, 2),
        (1, 13, 1),
        (1, 13, 1),
        (1, 13, 1),
        (0, 14, 1),
    )
    check.check('rational source conductor', conductor(word) == Q0)
    for index, (rotation, donor, transfer) in enumerate(moves):
        xs = integer_cycle(check, word, forcing=Q0)
        check.check('chain source maximum', max(xs) == maxima[index])
        rotated = word[rotation:] + word[:rotation]
        target = list(rotated)
        target[0] += transfer
        target[donor] -= transfer
        target = tuple(target)
        prefix, mass = 0, 0
        for j, e in enumerate(rotated):
            if 1 <= j <= donor:
                mass += 3 ** (len(word) - 1 - j) * 2**prefix
            prefix += e
        check.check(
            'transfer numerator change',
            carry(target) - carry(rotated) == (2**transfer - 1) * mass,
        )
        ell = abs(conductor(word)) // gcd(abs(conductor(word)), Q0)
        check.check(
            'transfer full criterion', (2**transfer - 1) % (ell // gcd(ell, mass)) == 0
        )
        check.check(
            'one-arc bound',
            ell**2 < 2 ** (sum(word) - len(word) + transfer) * 3 ** len(word),
        )
        back = list(target)
        back[0] -= transfer
        back[donor] += transfer
        check.check('transfer decorated inverse', tuple(back) == rotated)
        word = canonical(target)
        ys = integer_cycle(check, word, forcing=Q0)
        check.check('chain target maximum', max(ys) == maxima[index + 1])
    check.check(
        'actual primitive reduction and p cancellation',
        primitive(word) == (1, 2, 1, 2, 2) and cycle(word)[0].denominator == 13,
    )


def complete_cells(check):
    for forcing, length, total, count in ((13, 15, 24, 8), (5, 17, 27, 2)):
        D = 2**total - 3**length
        ell = D // gcd(D, forcing)
        powers3 = [3 ** (length - 1 - j) for j in range(length)]
        powers2 = [2**j for j in range(total + 1)]
        word, hits, tested = [1] * length, set(), 0

        def visit(j, prefix, c):
            nonlocal tested
            c += powers3[j] * powers2[prefix]
            if j == length - 1:
                tested += 1
                if c % ell == 0:
                    word[j] = total - prefix
                    hits.add(canonical(tuple(word)))
                return
            for e in range(1, total - prefix - (length - j - 1) + 1):
                word[j] = e
                visit(j + 1, prefix + e, c)

        visit(0, 0, 0)
        check.check(
            'complete positive-composition coverage',
            tested == comb(total - 1, length - 1),
        )
        check.check('cell necklace count', len(hits) == count)
        ranks = sorted(
            (len(primitive(w)), max(integer_cycle(check, w, forcing=forcing)))
            for w in hits
        )
        if forcing == 5:
            check.check(
                'least same-count cell', ranks == [(17, Q(2773)), (17, Q(3397))]
            )
        else:
            check.check(
                'period-five folds are actual roots',
                [r for r, _ in ranks] == [5] * 7 + [15],
            )
        print(
            'complete cell',
            (forcing, length, total),
            tested,
            'compositions;',
            len(hits),
            'necklaces',
        )


def nontrivial_transfer(check):
    source = (1, 1, 1, 1, 1, 4, 1, 1, 1, 1, 4, 4)
    forcing, rotation, donor, transfer = 4759, 4, 6, 1
    rotated = source[rotation:] + source[:rotation]
    target = list(rotated)
    target[0] += transfer
    target[donor] -= transfer
    target = tuple(target)
    prefix, mass = 0, 0
    for j, e in enumerate(rotated):
        if 1 <= j <= donor:
            mass += 3 ** (len(source) - 1 - j) * 2**prefix
        prefix += e
    ell = abs(conductor(source)) // gcd(abs(conductor(source)), forcing)
    check.check(
        'nontrivial transfer modulus and arc cancellation',
        ell == 329 and gcd(ell, mass) == 329,
    )
    check.check(
        'whole-modulus order criterion misses this move', (2**transfer - 1) % ell != 0
    )
    check.check(
        'exact numerator change beyond the coincidence locus',
        carry(target) - carry(rotated) == (2**transfer - 1) * mass,
    )
    xs = integer_cycle(check, source, forcing=forcing)
    ys = integer_cycle(check, target, forcing=forcing)
    check.check(
        'nontrivial-modulus transfer rank pins',
        (len(primitive(source)), max(xs), len(primitive(target)), max(ys))
        == (12, 71219, 12, 49835),
    )
    check.check(
        'nontrivial-modulus target word',
        canonical(target) == (1, 1, 1, 1, 2, 4, 1, 1, 1, 1, 3, 4),
    )
    back = list(target)
    back[0] -= transfer
    back[donor] += transfer
    check.check('nontrivial-modulus decorated inverse', tuple(back) == rotated)
    check.check(
        'nontrivial-modulus transfer bound',
        ell**2 < 2 ** (sum(source) - len(source) + transfer) * 3 ** len(source),
    )


def dictionaries(check):
    for r in range(101):
        source, target = uword(r, 4), vfour(r)
        check.check('R4 carry source formula', carry(source) == 135 * 9**r - 116 * 8**r)
        check.check('R4 carry target formula', carry(target) == 99 * 9**r - 76 * 8**r)
        check.check(
            'R4 return identity',
            9 * carry(target) == 7 * carry(source) + 2 * conductor(source),
        )
        check.check(
            'R4 same counts', (len(source), sum(source)) == (len(target), sum(target))
        )
        check.check(
            'R4 literal carry decoder',
            decode(carry(target), len(target), sum(target)) == target,
        )
        check.check(
            'R4 all-phase maximum guard',
            all_phase_maximum_guard(source, target, (Q(7, 9), Q(2, 9))),
        )
        if r == 0:
            continue
        source = uword(r)
        for version, p, b, q in ((1, 5, -13, 6), (2, 170, 191, 243)):
            target = vthree(r, version)
            expected = (
                171 * 9**r - 166 * 8**r
                if version == 1
                else 659 * 9 ** (r - 1) - 56 * 8**r
            )
            check.check('R3 target carry formula', carry(target) == expected)
            check.check(
                'R3 exact return identity',
                q * carry(target) == p * carry(source) + b * conductor(source),
            )
            check.check(
                'R3 same counts and exact decoder',
                (len(target), sum(target)) == (len(source), sum(source))
                and decode(expected, len(source), sum(source)) == target,
            )
            loss = sum(e > 1 for e in source) - sum(e > 1 for e in target)
            check.check('R3 block loss', loss == (1 if r == 1 else 0))
    for r in range(1, 12):
        for s in range(12):
            source = (1, 2) * r + (2,) + uword(s, 4)
            target = (1, 1) + (2, 1) * (r - 1) + (3,) + vfour(s)
            check.check(
                'contextual R4 identity',
                9 * carry(target) == 7 * carry(source) + 2 * conductor(source),
            )
            check.check(
                'contextual all-phase maximum guard',
                all_phase_maximum_guard(source, target, (Q(7, 9), Q(2, 9))),
            )
    for labels in ((7,), (8, -1), (0, 7), (2, 7, 1)):
        source = sum(((2,) if r == -1 else uword(r, 4) for r in labels), ())
        target = sum(((2,) if r == -1 else vfour(r) for r in labels), ())
        forcing = cycle(source)[0].denominator
        xs = integer_cycle(check, source, forcing=forcing)
        ys = integer_cycle(check, target, forcing=forcing)
        check.check(
            'literal mixed-return maximum descent', 0 < min(ys) and max(ys) < max(xs)
        )
        check.check(
            'original primitive periods',
            len(primitive(target)) <= len(primitive(source)),
        )
        cut = 0
        for r in labels:
            check.check(
                'dictionary forward boundary',
                ys[cut] == (7 * xs[cut] + 2 * forcing) / 9,
            )
            check.check(
                'dictionary decorated inverse',
                xs[cut] == (9 * ys[cut] - 2 * forcing) / 7,
            )
            cut += 1 if r == -1 else 2 * r + 3
        if labels == (7,):
            check.check(
                'R4 scaled witness pins',
                (forcing, max(xs), max(ys)) == (5077565, 2144607121, 1482252541),
            )
    source = uword(1) * 55 + uword(2) * 24
    xs = cycle(source)
    check.check(
        'prime-11 source counts and primitive rank',
        (len(source), sum(source), len(primitive(source))) == (443, 704, 443),
    )
    check.check(
        'prime-11 conductor gcd', gcd(carry(source), conductor(source)) == 11**3
    )
    denominator = xs[0].denominator
    check.check(
        'prime-11 integral-at-prime residue',
        denominator % 11 == 10
        and denominator % 11 != 0
        and (xs[0].numerator * pow(denominator, -1, 11)) % 11 == 10,
    )
    check.check(
        'prime-11 target denominator grows',
        ((31 * xs[0] + 34) / 33).denominator == 11 * denominator,
    )
    target = vthree(1) * 55 + vthree(2) * 24
    ys = cycle(target)
    check.check(
        'denominator-six repairs same source',
        ys[0] == (5 * xs[0] - 13) / 6 and ys[0].denominator == denominator,
    )
    check.check('large-minimum repair pins', int(min(xs)) == 36 and int(min(ys)) == 28)
    xs = integer_cycle(check, uword(1), forcing=13)
    ys = integer_cycle(check, vthree(1), forcing=13)
    check.check(
        'minimum does not imply maximum descent',
        xs == (287, 437, 331, 503, 761) and ys == (211, 323, 491, 743, 1121),
    )
    check.check(
        'R3 multiplier-five control rejects identity',
        6 * carry(vthree(1), 5) - 5 * carry(uword(1), 5) + 13 * conductor(uword(1), 5)
        == -37046,
    )


def closure_controls(check):
    source = (1, 1, 1, 5) + (1, 1, 3, 1, 3, 1)
    xs = integer_cycle(check, source, forcing=284333)
    check.check(
        'saturation source pins',
        (conductor(source), carry(source), xs[0]) == (203095, 432665, 605731),
    )
    check.check(
        'saturation target fails a prime power',
        cycle((1, 1, 1, 5), forcing=284333)[0] == Q(528047, 5),
    )
    required = 175 // gcd(175, 284333)
    check.check('full required divisor', 65 % required != 0 and 65 % 5 == 0)
    xs = integer_cycle(check, (1, 1, 3, 1, 3, 1), forcing=59)
    check.check('equal-count source witness', xs == (301, 481, 751, 289, 463, 181))
    candidates = tuple(compositions(5, 3))
    check.check(
        'equal-count block selection fails exhaustively',
        len(candidates) == 6 and all(carry(word) % 5 for word in candidates),
    )
    check.check(
        'proportional divisibility is not automatic',
        gcd(2**24 - 3**15, 2**16 - 3**10) == 13
        and (2**24 - 3**15) % (2**16 - 3**10) != 0,
    )
    for word, multiplier, forcing, denominator in (
        ((2, 3), 5, 1, 7),
        ((2, 2, 3), 5, 1, 3),
        ((1, 2, 1, 2, 1, 2, 2), 3, -1, 139),
    ):
        check.check(
            'failed mechanical projection',
            all(x.denominator == denominator for x in cycle(word, multiplier, forcing)),
        )
    check.check(
        'failed inverse loses positivity on minus control',
        cycle((2,), forcing=-1) == (Q(-1),),
    )
    controls = (
        ((1, 2), 3, -1, (5, 7)),
        ((1, 1, 1, 2, 1, 1, 4), 3, -1, (17, 25, 37, 55, 41, 61, 91)),
        ((1, 1, 5), 5, 1, (13, 33, 83)),
        ((1, 3, 3), 5, 1, (17, 43, 27)),
        ((1, 4), 5, 1, (1, 3)),
        ((1,), 3, 1, (-1,)),
        ((1, 2), 3, 1, (-5, -7)),
        ((1, 1, 1, 2, 1, 1, 4), 3, 1, (-17, -25, -37, -55, -41, -61, -91)),
        ((2,), 3, 1, (1,)),
    )
    for word, multiplier, forcing, expected in controls:
        check.check(
            'literal named control',
            integer_cycle(check, word, multiplier, forcing) == expected,
        )
    for word, multiplier, forcing, expected_count, denominator in (
        ((1, 1, 1, 2, 1, 1, 4), 3, -1, 4, 139),
        ((1, 1, 5), 5, 1, 2, 3),
        ((1, 3, 3), 5, 1, 1, 3),
        (W347, 3, 5, 12, 1015513),
        (W131, 3, 13, 8, 186793),
    ):
        xs = cycle(word, multiplier, forcing)
        maximum = max(xs)
        profiles = {
            tuple(int(x >= threshold) for x in xs)
            for threshold in xs
            if min(xs) < threshold <= maximum / 2
        }
        profiles.add(tuple(int(x >= maximum / 2) for x in xs))
        profiles = {h for h in profiles if min(h) != max(h)}
        check.check('all prescribed clipping profiles', len(profiles) == expected_count)
        for h in profiles:
            target = tuple(e + h[(i + 1) % len(h)] - h[i] for i, e in enumerate(word))
            ys = cycle(target, multiplier, forcing)
            check.check(
                'real clipping lowers maximum but not denominator',
                max(ys) < maximum and ys[0].denominator == denominator,
            )
    # Exact norm witnesses, with the selected carry checked separately.
    import sympy as sp

    symbol = sp.Symbol('T')
    cases = (
        ((1, 1, 1, 3, 5), 192861, 1, 18),
        ((1, 1, 1, 4, 4), 136857, 19, 18),
        ((1, 1, 1, 1, 2, 2, 1, 4), 380023, 7, None),
    )
    for word, norm, expected_gcd, height_range in cases:
        length, total, prefix, heights = len(word), sum(word), 0, []
        for j, e in enumerate(word):
            heights.append(length * prefix - j * total)
            prefix += e
        low = min(heights)
        coefficients = [0] * length
        for height in heights:
            quotient, remainder = divmod(height - low, length)
            coefficients[remainder] += 2**quotient
        polynomial = sum(c * symbol**j for j, c in enumerate(coefficients))
        observed = abs(int(sp.resultant(polynomial, symbol**length - 2, symbol)))
        check.check(
            'exact height norm and carry gcd',
            observed == norm and gcd(carry(word), conductor(word)) == expected_gcd,
        )
        if height_range is not None:
            check.check('equal height range', max(heights) - low == height_range)
        else:
            check.check(
                'full norm gives false closure certificate',
                observed % conductor(word) == 0 and cycle(word)[0] == Q(1079, 233),
            )
            check.check('norm polynomial pin', coefficients == [1, 1, 2, 1, 4, 1, 1, 2])
    x = sp.Symbol('x')
    f = (3 * x + 1) / 4
    polynomial = (x - 1) ** 2 + 1
    check.check(
        'nonlinear formal-return example',
        sp.expand((f - 1) ** 2 + 1 - (9 * polynomial + 7) / 16) == 0,
    )
    check.check(
        'elementary growth comparison used by conditional bound', 50**5 < 8 * 33**5
    )


def mixed_returns(check):
    for r, expected_hit, expected_defect in (
        (3, (21, 34), 0),
        (7, None, None),
        (9, (78, 123), -12),
    ):
        seed = Q(1012, 135) * Q(8, 9) ** r - Q(35, 27)
        values, word, entry = rational_trajectory(seed)
        hit = None
        if Q(31, 5) in values:
            index = values.index(Q(31, 5))
            hit = (index, sum(word[:index]))
        check.check('tail first-hit certificate', hit == expected_hit)
        if r == 7:
            check.check(
                'wrong-cycle all-depth witness',
                seed == Q(1285298249, 645700815)
                and entry == 43
                and set(values[entry:]) == {Q(37, 5), Q(29, 5), Q(23, 5)},
            )
        else:
            check.check(
                'tail clock defect',
                3 * (hit[1] - (3 * r + 5)) - 5 * (hit[0] - (2 * r + 3))
                == expected_defect,
            )
            check.check(
                'all later hits add exactly (3,5)',
                len(values) - entry == 3
                and sum(word[entry:]) == 5
                and set(values[entry:]) == {Q(31, 5), Q(49, 5), Q(19, 5)},
            )
        print(
            'tail',
            r,
            'entry',
            entry,
            'first hit',
            hit,
            'cycle',
            tuple(str(x) for x in values[entry:]),
        )
    for r in range(7):
        source = uword(r) + uword(0) * (4 if r >= 3 else 0)
        target = decode(
            Q(23 * carry(source) + 80 * conductor(source), 27), len(source), sum(source)
        )
        check.check('contextual positive controls', target is not None)
    check.check(
        'R3a zero-return failure',
        decode(Q(5 * carry(uword(0)) - 13 * conductor(uword(0)), 6), 3, 5) is None,
    )
    source = uword(1) + uword(0)
    for p, b, q in ((5, -13, 6), (170, 191, 243)):
        check.check(
            'first regrouping still fails',
            decode(
                Q(p * carry(source) + b * conductor(source), q),
                len(source),
                sum(source),
            )
            is None,
        )
    states = tuple(range(-181, 38, 2))
    for r, expected in ((0, 20), (1, 17), (2, 12), (3, 4), (7, 4), (9, 4)):
        source = uword(r)
        edges = 0
        for b in states:
            for next_b in states:
                cv = Q(
                    2 ** sum(source) * next_b
                    - 3 ** len(source) * b
                    + 5 * carry(source),
                    6,
                )
                edges += decode(cv, len(source), sum(source)) is not None
        check.check('complete bounded translation graph', edges == expected)
    labels_list = ((0, 1, 2), (3, 0, 0), (7, 0, 0, 0, 0), (9, 0, 0, 0, 0, 0, 0))
    for labels in labels_list:
        check.check(
            'bounded state cycle fails', translation_path(labels, states) is None
        )
        check.check(
            'complete source-dependent intervals fail', translation_path(labels) is None
        )
        source = sum((uword(r) for r in labels), ())
        xs = cycle(source)
        cut = xs.index(min(xs))
        source = source[cut:] + source[:cut]
        minimum = min(xs)
        if labels[0] == 7:
            check.check(
                'large-minimum mixed control one',
                minimum == Q(345744931386335, 1738366812781) and minimum > 198,
            )
        if labels[0] == 9:
            check.check(
                'large-minimum mixed control two',
                minimum == Q(2312026548587104261, 50830078673491967) and minimum > 45,
            )
        for slope in (
            Q(1, 2),
            Q(2, 3),
            Q(3, 4),
            Q(5, 6),
            Q(5, 9),
            Q(7, 9),
            Q(8, 9),
            Q(23, 27),
            Q(170, 243),
        ):
            p, q = slope.numerator, slope.denominator
            low = int((-p * minimum) // 1 + 1)
            upper = (q - p) * minimum
            high = (upper.numerator - 1) // upper.denominator
            found = []
            for b in range(low, high + 1):
                target = decode(
                    Q(p * carry(source) + b * conductor(source), q),
                    len(source),
                    sum(source),
                )
                if target is not None:
                    ys = cycle(target)
                    check.check(
                        'whole-word relaxation exact forward row',
                        ys[0] == (p * minimum + b) / q and 0 < ys[0] < minimum,
                    )
                    found.append(b)
            expected = [80] if labels == (0, 1, 2) and slope == Q(23, 27) else []
            check.check('whole-word interval exhausted', found == expected)


def adaptive_and_rigidity(check):
    cases = (
        ((1, 1, 1, 2, 1, 1, 4), 3, -1, 8, 2, 7, 9, (1, 2)),
        ((1, 1, 5), 5, 1, 8, 2, 7, 9, (1, 4)),
        ((1, 3, 3), 5, 1, 8, 2, 7, 9, (1, 4)),
        (W347, 3, 5, 8, 2, 7, 9, (1, 2, 2)),
        (W187, 3, 5, 8, 2, 7, 9, (1, 2, 2)),
        (WRATIONAL, 3, Q0, 10, 16, 186793, 3**12, (1, 2, 1, 2, 2)),
    )
    for source, multiplier, forcing, height, shifts, p, q, expected in cases:
        result, _ = adaptive(source, multiplier, forcing, height, shifts, p, q)
        check.check('source-only adaptive search succeeds', result is not None)
        if result is None:
            continue
        target, orbit, states = result
        xs = integer_cycle(check, source, multiplier, forcing)
        ys = integer_cycle(check, target, multiplier, forcing)
        check.check(
            'adaptive literal target pin', target == expected and tuple(orbit) == ys
        )
        check.check(
            'actual original primitive rank decreases',
            (len(primitive(target)), max(ys)) < (len(primitive(source)), max(xs)),
        )
        check.check(
            'one primitive target lap',
            sum(row[3] for row in states) == len(primitive(target))
            and len(states) == len(source),
        )
        for i, (h, c, y, clock) in enumerate(states):
            next_y = states[(i + 1) % len(states)][2]
            check.check(
                'integer forward and inverse rows',
                q * 2**h * y == p * xs[i] + forcing * c
                and Q(q * 2**h * y - forcing * c, p) == xs[i],
            )
            check.check(
                'source edge retained literally',
                2 ** source[i] * xs[(i + 1) % len(xs)] == multiplier * xs[i] + forcing,
            )
            check.check(
                'candidate window bound',
                0 <= h <= height
                and abs(Q(y) - Q(p * xs[i], q * 2**h))
                <= abs(forcing) * (1 + 2 * shifts),
            )
            check.check(
                'emitted literal target edge',
                (y if clock == 0 else step(y, multiplier, forcing)[0]) == next_y,
            )
        if p == 186793:
            check.check(
                'full p cancellation and exact target values',
                orbit == (59586967, 90594605, 68553031, 104043701, 78639853)
                and gcd(forcing, orbit[0]) == p
                and cycle(target)[0].denominator == 13,
            )
    for source, multiplier, forcing in (
        ((1, 2), 3, -1),
        ((1, 4), 5, 1),
        ((1, 2), 3, 1),
        ((2,), 3, 1),
    ):
        check.check(
            'least and negative adaptive controls',
            adaptive(source, multiplier, forcing)[0] is None,
        )
    result, common = adaptive(W131, 3, 13, 8, 16)
    check.check(
        'common target is insufficient for one lap', result is None and common == 7
    )
    p, order = 186793, 46698
    check.check('retained prime', all(p % divisor for divisor in range(2, 433)))
    check.check('exact order upper bound', pow(2, order, p) == 1)
    check.check(
        'exact order lower factors',
        all(pow(2, order // divisor, p) != 1 for divisor in (2, 3, 43, 181)),
    )
    maximum = max(cycle(WRATIONAL, forcing=Q0))
    check.check(
        'bounded target exponent ceiling',
        3 * maximum + Q0 == 6566942788 and 3 * maximum + Q0 < 2**33,
    )
    check.check(
        'no smaller p-retaining target counts',
        all(
            (pow(2, total, p) - pow(3, length, p)) % p
            for length in range(1, 15)
            for total in range(length, 32 * length + 1)
        ),
    )
    maximum_steps = 0
    for start in range(1, 38, 2):
        value, steps, seen = Q(start), 0, set()
        while value != 1:
            if value in seen or steps >= 1000:
                raise RuntimeError('ordinary floor not established')
            seen.add(value)
            value, _ = step(value)
            steps += 1
        maximum_steps = max(maximum_steps, steps)
    check.check('ordinary floor finite certificate', maximum_steps == 41)
    for B in range(1, 21):
        L = 3 * B + 1
        check.check(
            'clock inequality identity',
            2 * L * (L - B) - (L + Q(1, 3)) * (L + B) == Q(5 * B + 2, 3),
        )
        for t in range(-30, 31):
            z = Q(2) ** t
            check.check(
                'dyadic ratio sample', abs(z - 3) >= 1 and (z + 3) / abs(z - 3) <= 7
            )


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker(quiet=True)
    for test in (
        height_witnesses,
        nontrivial_transfer,
        complete_cells,
        dictionaries,
        closure_controls,
        mixed_returns,
        adaptive_and_rigidity,
    ):
        test(check)
        print('completed', test.__name__)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
