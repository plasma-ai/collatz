"""Exact distributed-placement, exchange, and obstruction witnesses.

All fixtures are embedded here. Finite negative tests enumerate the entire
stated placement or edit class; no search cache or private file is read.
"""

from __future__ import annotations

from collections.abc import Iterator
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import gcd, prod

from util.arithmetic import branch_data, require, residue, tile_data, word_trace

from tools import Checker


def affine(word: str, m: int = 3, s: int = 1) -> tuple[int, int, int]:
    """Use the maintained integer-letter affine encoder."""
    return branch_data(tuple(map(int, word)), m, s)


def trace(word: str, m: int = 3, s: int = 1) -> tuple[F, ...]:
    """Reconstruct every phase and check its literal parity and closure."""
    return word_trace(tuple(map(int, word)), m, s)


def placements(length: int, total: int) -> Iterator[tuple[int, ...]]:
    """All nonnegative placement vectors of the given sum, exactly once."""
    for positions in combinations_with_replacement(range(length), total):
        values = [0] * length
        for position in positions:
            values[position] += 1
        yield tuple(values)


def insert(word: str, block: str, amounts: tuple[int, ...]) -> str:
    """Insert whole blocks immediately before each original letter."""
    require(len(word) == len(amounts), 'placement length mismatch')
    return ''.join(block * r + e for e, r in zip(word, amounts))


def centered(word: str, amounts: tuple[int, ...], center: int) -> int:
    """The independent centered composition formula for pure H or J."""
    total, rho, numerator = sum(amounts), 0, 0
    for i, letter in enumerate(word):
        e = int(letter)
        rho += amounts[i]
        coefficient = e + (2 * e - 1) * center
        numerator += (
            coefficient
            * 2**i
            * 3 ** word[i + 1 :].count('1')
            * 3 ** (total - rho)
            * 4**rho
        )
    return numerator


def integral(phases: tuple[F, ...]) -> bool:
    """Require positive integers at every displayed phase."""
    return all(x > 0 and x.denominator == 1 for x in phases)


def rotate_min(word: str) -> str:
    """Choose a canonical necklace without excluding repeated words."""
    return min(word[i:] + word[:i] for i in range(len(word)))


def matchings(word: str) -> Iterator[tuple[int, ...]]:
    """All nonempty disjoint unequal adjacent pairs on a linear cut."""
    positions = tuple(i for i in range(len(word) - 1) if word[i] != word[i + 1])

    def visit(start: int, chosen: tuple[int, ...]) -> Iterator[tuple[int, ...]]:
        for j in range(start, len(positions)):
            i = positions[j]
            if not chosen or i > chosen[-1] + 1:
                extended = (*chosen, i)
                yield extended
                yield from visit(j + 1, extended)

    yield from visit(0, ())


def exchange(word: str, positions: tuple[int, ...]) -> str:
    """Apply a validated disjoint adjacent exchange layer."""
    letters = list(word)
    used: set[int] = set()
    for i in positions:
        require(0 <= i < len(word) - 1, 'exchange outside word')
        require(not used.intersection((i, i + 1)), 'overlapping exchanges')
        require(word[i] != word[i + 1], 'equal letters exchanged')
        letters[i], letters[i + 1] = letters[i + 1], letters[i]
        used.update((i, i + 1))
    return ''.join(letters)


def neighbors(word: str, size: int | None = None) -> set[str]:
    """Complete cyclic one-layer outputs, with repeated words retained."""
    outputs = set()
    for cut in range(len(word)):
        rotated = word[cut:] + word[:cut]
        for positions in matchings(rotated):
            if size is None or len(positions) == size:
                outputs.add(rotate_min(exchange(rotated, positions)))
    return outputs


def distributed_checks(checker: Checker) -> None:
    """Check centered and two-seam formulas against complete word composition."""
    words = (
        '11100',
        '11010',
        '1000111',
        '0011001111',
        '0011011011',
        '101011100',
        '00001101101111',
        '00010111011101',
    )
    for word in words:
        a, b, q = affine(word)
        old = trace(word)
        for total in range(1, 4):
            dr = 4**total * q - 3**total * a
            require(gcd(q - a, dr) == gcd(q - a, 4**total - 3**total), 'gcd')
            for amounts in placements(len(word), total):
                for block, center in (('10', 1), ('01', 2)):
                    edited = insert(word, block, amounts)
                    new = trace(edited)
                    require(
                        new[0] - center == F(centered(word, amounts, center), dr),
                        'centered placement formula',
                    )
                    require(all(x > 0 for x in new), 'positive placement')
                    if block == '01' and min(old) > 2:
                        require(max(new) < max(old), 'complete J height')
                    if block == '10' and min(old) > 1 and min(new) > 1:
                        cursor = 0
                        for i, amount in enumerate(amounts):
                            bound = 1 + F(4 * (q - a), 4 * q - 3 * a) * (old[i] - 1)
                            for _ in range(amount):
                                require(
                                    new[cursor] <= bound, 'single-H height envelope'
                                )
                                cursor += 2
                            cursor += 1
        for center in (1, 2):
            require(
                centered(word, (0,) * len(word), center) == b - center * (q - a),
                'source closure correlation',
            )
        for cut in range(1, len(word)):
            ua, ub, uq = affine(word[:cut])
            va, vb, vq = affine(word[cut:])
            for r, ell in product((1, 2, 3), repeat=2):
                target = word[:cut] + '10' * r + word[cut:] + '10' * ell
                aa, bb, qq = affine(target)
                expected_b = 3**ell * (
                    va * 3**r * ub + va * uq * (4**r - 3**r) + uq * 4**r * vb
                ) + uq * vq * 4**r * (4**ell - 3**ell)
                require(
                    (aa, bb, qq)
                    == (3 ** (r + ell) * va * ua, expected_b, 4 ** (r + ell) * uq * vq),
                    'two-seam affine composition',
                )
                centered_b = 3**ell * (
                    3**r * va * (ua + ub - uq) + 4**r * uq * (va + vb - vq)
                )
                require(bb - (qq - aa) == centered_b, 'two-seam centered numerator')
        for cut, x in enumerate(old):
            rotated = word[cut:] + word[:cut]
            for total in range(1, 5):
                dr = 4**total * q - 3**total * a
                new = trace('01' * total + rotated)
                require(
                    new[0] == 2 + F(4**total * (q - a), dr) * (x - 2), 'single J entry'
                )
                require(
                    new[2 * total] == 2 + F(3**total * (q - a), dr) * (x - 2),
                    'single J exit',
                )
        if min(old) > 2:
            for i in range(len(word)):
                if word[i - 1] == '0' or word[i] == '1':
                    for cluster in ('1001', '0110', '101001', '01100110'):
                        new = trace(word[:i] + cluster + word[i:])
                        require(max(new) < max(old), 'safe mixed cluster height')
    checker.check('distributed centered identities and complete safe heights', True)


def placement_witnesses(checker: Checker) -> None:
    """Reconstruct two integer replacements and exclude their pure competitors."""
    cases = (
        (
            '0011101101011011',
            '00110110110011011011',
            29441,
            459524,
            7608020,
            2095090,
            433132,
            (0, 0, 0, 1),
        ),
        (
            '0011100111001111',
            '00111001110011100111',
            32435,
            629444,
            7860452,
            3147220,
            493012,
            (0, 0, 0, 0),
        ),
    )
    for word, target, offset, b, bp, maximum, new_maximum, expected in cases:
        a, actual_b, q = affine(word)
        ap, actual_bp, qp = affine(target)
        require(
            (actual_b, actual_bp, q - a, qp - ap) == (b, bp, 6487, 517135),
            'cluster affine fixture',
        )
        old, new = trace(word, 3, offset), trace(target, 3, offset)
        require(integral(old) and integral(new), 'cluster integer transfer')
        require((max(old), max(new)) == (maximum, new_maximum), 'cluster maxima')
        require(min(old) > 3 * offset and min(new) > 3 * offset, 'normalized minima')
        require(set(old).isdisjoint(new), 'cluster retained a source label')
        tile_data(old, 3, offset)
        tile_data(new, 3, offset)
        counts = []
        for total in (1, 2):
            vectors = tuple(placements(len(word), total))
            require(len(vectors) == (16 if total == 1 else 136), 'placement coverage')
            for block in ('10', '01'):
                count = 0
                for amounts in vectors:
                    aa, bb, qq = affine(insert(word, block, amounts))
                    count += int(offset * bb % (qq - aa) == 0)
                counts.append(count)
        require(tuple(counts) == expected, 'complete pure-placement comparison')
    w, v = cases[0][:2]
    amounts = tuple(int(i in (4, 9)) for i in range(len(w)))
    require(insert(w, '01', amounts) == v == '0011011011' * 2, 'pure J witness')
    require(517135 == 295 * 1753 and 7608020 == 4340 * 1753, 'square factor')
    require(gcd(7608020, 517135) == 8765, 'reduced square denominator')
    require(
        trace(v, 3, 29441)[:10]
        == (
            433132,
            216566,
            108283,
            177145,
            280438,
            140219,
            225049,
            352294,
            176147,
            278941,
        ),
        'square labels',
    )
    w, v = cases[1][:2]
    require(w[:14] + '1001' + w[14:] == v == '00111' * 4, 'genuine mixed cluster')
    factor = 32**3 + 32**2 * 27 + 32 * 27**2 + 27**3
    require(
        factor == 103427 and 5 * factor == 517135 and 76 * factor == 7860452,
        'fourth-power factor',
    )
    require(
        trace(v, 3, 32435)[:5] == (493012, 246506, 123253, 201097, 317863),
        'fourth-power labels',
    )
    require(trace(v)[0] == F(76, 5), 'primitive denominator was silently paid')
    for primitive, repeats in (('0011011011', 2), ('00111', 4), ('1100', 3)):
        a, b, q = affine(primitive)
        aa, bb, qq = affine(primitive * repeats)
        factor = sum(q ** (repeats - 1 - h) * a**h for h in range(repeats))
        require(qq - aa == (q - a) * factor and bb == b * factor, 'power identity')
    checker.check(
        'exact J and mixed-cluster witnesses with pure-placement exclusions', True
    )


def control_checks(checker: Checker) -> None:
    """Enumerate terminal placements on the native and rational controls."""
    cases = (
        (3, -1, '110', '01', (19, 0, 0, 0)),
        (3, -1, '11110111000', '01', (363, 0, 0, 0)),
        (5, 1, '1110000', '00011', (119, 119, 119, 0)),
        (5, 1, '1100100', '00011', (119, 119, 119, 0)),
        (3, 1, '11100', '01', (55, 55, 55, 0)),
        (3, 1, '1100', '01', (34, 34, 3, 0)),
    )
    for m, s, word, block, expected in cases:
        old = trace(word, m, s)
        counts = [0, 0, 0, 0]
        for total in range(1, 4):
            for amounts in placements(len(word), total):
                new = trace(insert(word, block, amounts), m, s)
                counts[0] += 1
                if all(x > 0 for x in new):
                    counts[1] += 1
                    if max(new) < max(old):
                        counts[2] += 1
                        counts[3] += int(integral(new))
        require(tuple(counts) == expected, 'native terminal placement control')
    require(affine('00011', 5) == (25, 56, 32), '5x+1 rotated terminal word')
    checker.check('four native integer and two unit rational placement controls', True)


def exchange_checks(checker: Checker) -> None:
    """Check additive exchange defects and strict coupled-replacement witnesses."""
    cases = (
        (3, 59, '0011001111'),
        (3, 233, '0011100111011'),
        (3, 1, '01101110'),
        (3, -1, '11110111000'),
        (5, 1, '1110000'),
    )
    for m, s, word in cases:
        a, b, q = affine(word, m, s)
        for positions in matchings(word):
            target = exchange(word, positions)
            aa, bb, qq = affine(target, m, s)
            delta = sum(
                (1 if word[i] == '1' else -1) * s * 2**i * m ** word[i + 2 :].count('1')
                for i in positions
            )
            require((aa, qq, bb - b) == (a, q, delta), 'additive exchange numerator')
    word, target = '0011001111', '0101010111'
    require(exchange(word, (1, 5)) == target, 'coupled pair word')
    require(affine(exchange(word, (1,)))[1] == 5294, 'first unpaid edit')
    require(affine(exchange(word, (5,)))[1] == 4916, 'second unpaid edit')
    require(not integral(trace(exchange(word, (1,)), 3, 59)), 'single edit integral')
    require(not integral(trace(exchange(word, (5,)), 3, 59)), 'single edit integral')
    old, new = trace(word, 3, 59), trace(target, 3, 59)
    require(
        integral(old) and integral(new) and (max(old), max(new)) == (1156, 886),
        'coupled pair integer maximum',
    )
    require(set(old).isdisjoint(new), 'coupled pair retained labels')
    tile_data(old, 3, 59)
    tile_data(new, 3, 59)
    word, target = '0011100111011', '0101011011011'
    require(exchange(word, (1, 4, 6)) == target, 'larger matching word')
    old, new = trace(word, 3, 233), trace(target, 3, 233)
    require(integral(new) and (max(old), max(new)) == (7228, 6418), 'larger matching')
    require(
        not any(
            integral(trace(v, 3, 233)) and max(trace(v, 3, 233)) < max(old)
            for v in neighbors(word, 2)
        ),
        'pair unexpectedly suffices',
    )
    word, target = '01101110', '10011101'
    require(exchange(word, (0, 2, 6)) == target, 'full-modulus rational word')
    require(affine(target)[1] - affine(word)[1] == 91, 'full-modulus difference')
    require(max(trace(target)) < max(trace(word)), 'rational exchange height')
    require(
        all(x.denominator == 13 for x in trace(word) + trace(target)),
        'rational exchange became integer',
    )
    checker.check('coupled edits and a larger matching repair with exact modulus', True)


def difference_checks(checker: Checker) -> None:
    """Replay the forced small differences and bounded pair-exponent exclusion."""
    old, new = trace('11011001'), trace('11100110')
    boundaries = (0, 1, 2, 4, 6)
    require(
        tuple(old[i] - new[i] for i in boundaries) == (4, 6, 9, 7, 5),
        'small boundary difference',
    )
    require(all(x.denominator == 13 for x in old + new), 'boundary integer lift')
    for n, expected in (
        (1, (1,)),
        (2, (1, 3)),
        (3, (2,)),
        (4, (2, 6)),
        (6, (3, 9)),
        (9, (7,)),
        (7, (5,)),
        (5, (4,)),
    ):
        result = (n // 2, 3 * n // 2) if n % 2 == 0 else ((3 * n + 1) // 4,)
        require(result == expected, 'forced small difference update')
    old, new = trace('110', 3, -1), trace('101', 3, -1)
    require(
        tuple(abs(old[i] - new[i]) for i in (0, 1)) == (2, 3),
        'negative-injection difference control',
    )
    powers2, powers3 = [2**i for i in range(101)], [3**i for i in range(101)]
    for p in range(3, 101):
        for k in range(p // 2 + 1, p):
            dmod = powers2[p] - powers3[k]
            if dmod <= 1:
                continue
            for distance in range(2, p - 1):
                for odd in range(1, min(k, distance)):
                    if not 1 <= k - odd <= p - distance - 1:
                        continue
                    require(
                        (powers3[odd] + powers2[distance]) % dmod != 0,
                        'two-exchange same-sign type survivor',
                    )
                    require(
                        (powers3[odd] - powers2[distance]) % dmod != 0,
                        'two-exchange opposite-sign type survivor',
                    )
    checker.check(
        'forced small differences and complete two-exchange types through 100', True
    )


def layers_and_products(checker: Checker) -> None:
    """Check the rational-intermediate repair, controls and symmetric identity."""
    word, middle, target = '00001101101111', '00010110101111', '00100111010111'
    require(
        exchange(word, (3, 6)) == middle and exchange(middle, (2, 7, 9)) == target,
        'two-layer word transfer',
    )
    old, mid, new = trace(word, 3, 209), trace(middle, 3, 209), trace(target, 3, 209)
    require(
        integral(old) and integral(new) and (max(old), max(new)) == (3760, 2356),
        'two-layer maxima',
    )
    require(all(x.denominator == 47 for x in mid), 'rational intermediate denominator')
    require(
        not any(
            integral(trace(v, 3, 209)) and max(trace(v, 3, 209)) < max(old)
            for v in neighbors(word)
        ),
        'one layer unexpectedly suffices',
    )
    tile_data(old, 3, 209)
    tile_data(new, 3, 209)
    controls = (
        (3, -1, '110', None),
        (3, -1, '11110111000', None),
        (5, 1, '1110000', 108),
        (5, 1, '1100100', None),
    )
    for m, s, w, lower_max in controls:
        old = trace(w, m, s)
        first = neighbors(w)
        require(
            not any(
                integral(trace(v, m, s)) and max(trace(v, m, s)) < max(old)
                for v in first
            ),
            'one-layer native descent',
        )
        second = {v for u in first for v in neighbors(u)}
        maxima = {
            max(trace(v, m, s))
            for v in second
            if integral(trace(v, m, s)) and max(trace(v, m, s)) < max(old)
        }
        require(
            maxima == (set() if lower_max is None else {F(lower_max)}),
            'two-layer native controls',
        )
    for m, s, w in (
        (3, 1, '10'),
        (3, 1, '11100'),
        (3, 1, '1100'),
        (3, 5, '11100'),
        (3, 5, '11010'),
        (3, 59, '0011001111'),
        *((m, s, w) for m, s, w, _ in controls),
    ):
        ns = trace(w, m, s)
        factors = ((2 * (m - 1) * n + s) / ((m - 1) * n + s) for n in ns)
        require(prod(factors) == m ** w.count('1'), 'symmetric cycle product')
    old, new = trace('11100', 3, 5), trace('11010', 3, 5)
    require(
        tuple(x - y for x, y in zip(old, new)) == (-4, -6, -9, 47, -8),
        'crossing label example',
    )
    checker.check('two-layer repair, native controls, and symmetric products', True)


def selection_failures(checker: Checker) -> None:
    """Rebuild exact counterexamples to the specified selector implications."""
    old = trace('101011100')
    new = trace('10101111000')
    require(max(new) > max(old), 'unsafe H height counterexample')
    require(
        (max(trace('101011100', 3, 354811)), max(trace('10101111000', 3, 354811)))
        == (2601068, 3458264),
        'unsafe H integer offset maxima',
    )
    word = '0011011011'
    amounts = (3, 0, 0, 0, 0, 0, 1, 0, 0, 0)
    require(
        centered(word, amounts, 1) == 940480 and 940480 % 5 == 0,
        'nontermwise transport',
    )
    require(pow(4 * pow(3, -1, 5), 3, 5) != 1, 'termwise counterexample vanished')
    word = '101011100'
    counts, together, total = [0, 0, 0], 0, 0
    for amounts in placements(len(word), 4):
        if sum(r > 0 for r in amounts) != 2:
            continue
        value = centered(word, amounts, 1)
        total += 1
        for i, prime in enumerate((23, 29, 167)):
            counts[i] += int(value % prime == 0)
        together += int(value % 111389 == 0)
    require(
        (total, counts, together) == (108, [4, 3, 2], 0), 'disjoint prime zero sets'
    )
    require(
        max(trace('0101011011', 3, 59)) < max(trace('0011011011', 3, 59))
        and all(x.denominator == 5 for x in trace('0101011011', 3, 59)),
        'balancing destroys closure',
    )
    require(
        '0101101011' == '01011' * 2
        and max(trace('0101101011', 3, 295)) == 3422
        and max(trace('0101011011', 3, 295)) == 3854,
        'repeated target exclusion',
    )
    for depth, offset in ((2, 5), (4, 65), (8, 1025), (16, 262145), (32, 17179869185)):
        old, scaled = trace('11100'), trace('11100', 3, offset)
        require(
            offset % (1 << depth) == 1 and integral(scaled), 'low-bit scaled source'
        )
        require(
            all(residue(x, depth) == residue(y, depth) for x, y in zip(old, scaled)),
            'low-bit cycle agreement',
        )
        require(
            all(
                not integral(trace(insert('11100', '10', amounts), 3, offset))
                for amounts in placements(5, 1)
            ),
            'low bits paid exact closure',
        )
    copies = 0
    for word in ('11100', '11010', '1000111', '101011100'):
        rotations = tuple(word[i:] + word[:i] for i in range(len(word)))
        maximum = max(trace(word))
        for number in (2, 3):
            for blocks in product(rotations, repeat=number):
                require(max(trace(''.join(blocks))) >= maximum, 'full-copy descent')
                copies += 1
    require(copies == 1502, 'full-copy finite coverage')
    checker.check(
        'height, residue, primitive-filter, low-bit and full-copy failures', True
    )


def surgery_checks(checker: Checker) -> None:
    """Run each declared finite check; universal statements have written proofs."""
    distributed_checks(checker)
    placement_witnesses(checker)
    control_checks(checker)
    exchange_checks(checker)
    difference_checks(checker)
    layers_and_products(checker)
    selection_failures(checker)
