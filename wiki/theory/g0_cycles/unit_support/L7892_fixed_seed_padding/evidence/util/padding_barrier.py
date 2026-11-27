"""Exact first tests for unchanged arcs, primitive offsets, and row shuffles.

The source is never asserted to be a nontrivial positive unit-3 cycle.
Control cycles and rational words are labelled separately.
All checks use exact arithmetic; discovery outputs are never read.
"""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from math import comb, gcd, lcm


def check(condition, subject):
    if not condition:
        raise AssertionError(subject)


def polynomial(m, word):
    total = value = 0
    for exponent in word:
        value = m * value + 2**total
        total += exponent
    return value, 2**total - m ** len(word)


def normalize(m, offset, word):
    value, conductor = polynomial(m, word)
    check(conductor != 0, (m, word))
    start = Q(offset * value, conductor)
    states = []
    for exponent in word:
        states.append(start)
        start = (m * start + offset) / 2**exponent
    check(start == states[0], (m, offset, word))
    integral = all(x > 0 and x.denominator == 1 and x.numerator % 2 for x in states)
    return dict(C=value, D=conductor, states=states, integral=integral)


def words(counts):
    counts = dict(counts)
    keys = sorted(counts)
    length = sum(counts.values())
    prefix = []

    def visit():
        if len(prefix) == length:
            yield tuple(prefix)
            return
        for key in keys:
            if counts[key]:
                counts[key] -= 1
                prefix.append(key)
                yield from visit()
                prefix.pop()
                counts[key] += 1

    yield from visit()


def log_interval(value, terms=100):
    """Positive rational enclosure from 2 sum z^(2h+1)/(2h+1)."""
    check(value > 1, value)
    z = (value - 1) / (value + 1)
    power = z
    lower = Q(0)
    for index in range(terms):
        lower += 2 * power / (2 * index + 1)
        power *= z * z
    tail = 2 * power / ((2 * terms + 1) * (1 - z * z))
    return lower, lower + tail


def threshold(minimum):
    p0, p1 = log_interval(Q(3))
    q0, q1 = log_interval(Q(2))
    d0, d1 = log_interval(Q(3 * minimum + 1, 3 * minimum), 8)
    check(2 * q0 - p1 - d1 > 0, minimum)
    low = p0 * (2 * q0 - p1 - d1) / (q1 * d1)
    high = p1 * (2 * q1 - p0 - d0) / (q0 * d0)
    floor = low.numerator // low.denominator
    check(floor < low < high < floor + 1, (minimum, low, high))
    return dict(
        minimum=minimum,
        floor_threshold=floor,
        required_unchanged_arc_exponent=floor + 1,
        required_source_height_power_of_two=floor + 2,
        exact_lower=low,
        exact_upper=high,
    )


def first_descent(limit):
    count = 0
    largest = 0
    most_steps = 0
    for start in range(3, limit + 1, 2):
        value = start
        for steps in range(1, 10001):
            value = 3 * value + 1
            largest = max(largest, value)
            value >>= (value & -value).bit_length() - 1
            if value < start:
                break
        else:
            raise AssertionError(('first descent not certified', start, value))
        most_steps = max(most_steps, steps)
        count += 1
    return dict(
        limit=limit,
        checked_odd_starts=count,
        max_steps_to_first_descent=most_steps,
        largest_intermediate=largest,
    )


def source_arc_checks():
    tests = []
    for word in ((1, 1, 1, 4), (1, 1, 3, 1, 3), (1, 2), (1, 3, 3)):
        C, _ = polynomial(3, word)
        A = sum(word)
        modulus = 2 ** (A + 1)
        small = ((2**A - C) * pow(3 ** len(word), -1, modulus)) % modulus
        large = small + modulus
        x, n = small, large
        check(small > 0 and small % 2, word)
        for a in word:
            check((3 * x + 1) % (2 ** (a + 1)) == 2**a, (word, x, a))
            check((3 * n + 1) % (2 ** (a + 1)) == 2**a, (word, n, a))
            x = (3 * x + 1) // 2**a
            n = (3 * n + 1) // 2**a
        check(n - x == 2 * 3 ** len(word), word)
        tests.append(
            dict(
                word=word,
                smaller_start=small,
                larger_start=large,
                initial_gap=modulus,
                terminal_gap=n - x,
            )
        )
    # This is an actual offset cycle and its integral padded descendant.
    source = normalize(3, 47 * 269, (1, 1, 1, 4))
    output = normalize(3, 47 * 269, (1, 1, 1, 4, 2))
    delta = source['states'][0] - output['states'][0]
    check(source['integral'] and output['integral'], 'planted integral offset')
    check(delta == 2304 and delta % 256 == 0, 'full unchanged-arc modulus')
    return dict(
        sharp_prefix_tests=tests, planted_offset_gap=delta, planted_arc_modulus=256
    )


def primitive_offset_checks():
    result = []
    for word in (
        (1, 1, 1, 4),
        (1, 1, 3, 1, 3),
        (1, 1, 1, 2, 3),
        (1, 2, 2),
        (1, 1, 1, 1, 4),
    ):
        rational = normalize(3, 1, word)
        denominators = {x.denominator for x in rational['states']}
        check(len(denominators) == 1, (word, denominators))
        offset = denominators.pop()
        ordinary = normalize(3, offset, word)
        check(ordinary['integral'], word)
        check(all(gcd(offset, x.numerator) == 1 for x in ordinary['states']), word)
        D = rational['D']
        shared = []
        for B in range(1, 33):
            DB = 4**B * 2 ** sum(word) - 3 ** (len(word) + B)
            common = gcd(D, DB)
            check(common == gcd(D, 4**B - 3**B), (word, B))
            if common > 1:
                shared.append((B, common))
        result.append(
            dict(
                word=word,
                primitive_offset=offset,
                states=ordinary['states'],
                shared_conductors=shared,
            )
        )
    return result


def candidate_count_checks():
    # For L >= 176, the exposed binomial generating-function proof applies.
    check(3 * 243**22 < 256**22, 'uniform tail at L=176')
    check(52**8 < 2**13 * 17**8, 'mean bound < 13/8')
    tested = 0
    worst = (Q(0), None)
    first = None
    for L in range(2, 176):
        for A in range(L + 1, (13 * L) // 8 + 1):
            if 17**L * 2**A > 52**L:
                continue
            # A positive source plus one seed exists at the parameter level
            # iff 3*2^A > 4*3^L. This is the weakest B>=1 condition.
            if 3 * 2**A <= 4 * 3**L:
                continue
            D = 2**A - 3**L
            candidates = comb(A - 1, L - 1)
            check(candidates < D, ('candidate count', L, A, candidates, D))
            tested += 1
            ratio = Q(candidates, D)
            if first is None:
                first = dict(L=L, A=A, candidates=candidates, conductor=D)
            if ratio > worst[0]:
                worst = (ratio, dict(L=L, A=A, candidates=candidates, conductor=D))
    return dict(
        finite_parameter_pairs=tested,
        first_parameters=first,
        largest_finite_ratio=worst,
        tail_from_length=176,
    )


def shuffle_checks():
    cases = [
        ('T1', 3, 1, (2,), (2,), 8),
        ('R47', 3, 1, (1, 1, 1, 4), (2,), 8),
        ('offset47', 3, 47, (1, 1, 1, 4), (2,), 8),
        ('Rcomplex', 3, 1, (1, 1, 3, 1, 3), (2,), 6),
        ('offset_complex', 3, 269, (1, 1, 3, 1, 3), (2,), 6),
        ('M5', 3, -1, (1, 2), (1,), 8),
        ('M17', 3, -1, (1, 1, 1, 2, 1, 1, 4), (1,), 8),
        ('F13', 5, 1, (1, 1, 5), (1, 4), 4),
        ('F17', 5, 1, (1, 3, 3), (1, 4), 4),
    ]
    result = {}
    for label, multiplier, offset, source, seed, bound in cases:
        tested = 0
        hits = []
        per_B = []
        for B in range(1, bound + 1):
            counts = Counter(source) + Counter(seed * B)
            count = hit_count = 0
            for word in words(counts):
                candidate = normalize(multiplier, offset, word)
                count += 1
                if candidate['integral']:
                    hit_count += 1
                    if len(hits) < 12:
                        hits.append(dict(B=B, word=word, states=candidate['states']))
            tested += count
            per_B.append((B, count, hit_count))
        result[label] = dict(
            source=source,
            seed=seed,
            offset=offset,
            permutations=tested,
            per_B=per_B,
            hits=hits,
        )
    # An exact collision witness: 20 words, only 13 residues, but no zero.
    residues = defaultdict(list)
    for word in words(Counter((1, 1, 1, 2, 3))):
        C, D = polynomial(3, word)
        check(D == 13 and C % D != 0, (word, C, D))
        residues[C % D].append(dict(word=word, C=C))
    check(sum(map(len, residues.values())) == 20 and 0 not in residues, residues)
    result['collision_without_zero'] = dict(conductor=13, residues=dict(residues))
    # Calibration of a genuine shuffle beyond cyclic padding, with the exact
    # necessary nonunit multiplier displayed instead of suppressed.
    source_word = (1, 1, 3, 1, 3)
    target_word = (1, 1, 1, 2, 3, 3)
    source_q = normalize(3, 1, source_word)
    target_q = normalize(3, 1, target_word)
    offset = lcm(source_q['states'][0].denominator, target_q['states'][0].denominator)
    source = normalize(3, offset, source_word)
    target = normalize(3, offset, target_word)
    check(source['integral'] and target['integral'], 'calibrated shuffle')
    check(
        sum(target_word) * len(source_word) > sum(source_word) * len(target_word),
        'calibrated changed mean',
    )
    stripped = tuple(a for a in target_word if a != 2)
    rotations = {source_word[i:] + source_word[:i] for i in range(len(source_word))}
    check(stripped not in rotations, 'shuffle genuinely changes cyclic nonseed order')
    result['planted_shuffle'] = dict(
        offset=offset,
        source_word=source_word,
        target_word=target_word,
        source=source,
        target=target,
    )
    return result


def coupled_checks():
    result = {}
    cases = [
        ('R47', 3, 1, (1, 1, 1, 4), (2,)),
        ('offset47', 3, 47, (1, 1, 1, 4), (2,)),
        ('Rcomplex', 3, 1, (1, 1, 3, 1, 3), (2,)),
        ('M5', 3, -1, (1, 2), (1,)),
        ('M17', 3, -1, (1, 1, 1, 2, 1, 1, 4), (1,)),
        ('F13', 5, 1, (1, 1, 5), (1, 4)),
        ('F17', 5, 1, (1, 3, 3), (1, 4)),
    ]
    for name, m, c, source, seed in cases:
        candidates = list(words(Counter(source) + Counter(seed)))
        X, Y = 2 ** (sum(source) + sum(seed)), m ** (len(source) + len(seed))
        dminus, dplus = X - Y, X + Y
        check(gcd(dminus, dplus) == 1, (name, dminus, dplus))
        qminus = abs(dminus) // gcd(dminus, c)
        qplus = dplus // gcd(dplus, c)
        records = [(word, polynomial(m, word)[0]) for word in candidates]
        # Grouping avoids a quadratic search. The CRT conditions are exact.
        occupied = defaultdict(list)
        hits = []
        for word, C in records:
            occupied[(C % qplus, C % qminus)].append((word, C))
        for word, C in records:
            for other, D in occupied[(C % qplus, -C % qminus)]:
                whole = normalize(m, c, word + other)
                check(whole['integral'], ('coupled CRT false hit', name, word, other))
                hits.append(dict(first=word, second=other, states=whole['states']))
        result[name] = dict(
            blocks=len(candidates),
            ordered_pairs=len(candidates) ** 2,
            effective_difference=qminus,
            effective_sum=qplus,
            hits=hits,
        )
    # Two positive nonintegral blocks can genuinely cancel in an ordinary
    # positive offset cycle. All its primes and literal equations are small.
    u, v, c = (1, 2, 2), (2, 2, 1), 59
    U, V = normalize(3, c, u), normalize(3, c, v)
    whole = normalize(3, c, u + v)
    check(
        not U['integral'] and not V['integral'] and whole['integral'],
        'nonintegral blocks cancel',
    )
    check(U['C'] == 23 and V['C'] == 37 and U['D'] == 5, 'small CRT data')
    from sympy import factorint

    state_support = sorted(
        set().union(*(set(factorint(x.numerator)) for x in whole['states']))
    )
    check(59 not in state_support, 'seed requires a new prime')
    result['offset59_cancellation'] = dict(
        first=U, second=V, whole=whole, state_support=state_support, seed_prime=59
    )
    return result


def mod_seven_checks():
    # A compatible mean range: k=45, A=72, a_i == 1 (mod 3).
    # After one inserted 2, D_1 is divisible by 7; no permutation is integral.
    k, A = 45, 72
    source = (1,) * 36 + (4,) * 9
    check(len(source) == k and sum(source) == A, 'source word')
    C, D = polynomial(3, source)
    primitive = Q(C, D).denominator
    check(primitive % 7 != 0 and D % 7 == 2, 'source has no offset factor 7')
    check(2**A > 3**k, 'positive source slope')
    check(17**46 * 2**74 <= 52**46, 'one seed passes minimum-17 mean test')
    check(17**47 * 2**76 > 52**47, 'two seeds fail minimum-17 mean test')
    residues = []
    for position in range(k + 1):
        word = source[:position] + (2,) + source[position:]
        numerator, denominator = polynomial(3, word)
        check(denominator % 7 == 0 and numerator % 7 != 0, ('one seed mod 7', position))
        # Replacing every source exponent by 1 leaves its affine map over F_7
        # unchanged. This represents every permutation, not a sample of them.
        representative = (1,) * position + (2,) + (1,) * (k - position)
        reduced_C, _ = polynomial(3, representative)
        check(numerator % 7 == reduced_C % 7, ('complete residue reduction', position))
        residues.append(numerator % 7)
    first = source + (2,)
    second = first[3:] + first[:3]
    CU, minus = polynomial(3, first)
    CV, other_minus = polynomial(3, second)
    X, Y = 2 ** sum(first), 3 ** len(first)
    check(minus == other_minus == X - Y and minus % 7 == 0, 'equal block budget')
    check(CU % 7 and CV % 7 and (CU + CV) % 7 == 0, 'paired repair cancels 7')
    whole = normalize(3, 1, first + second)
    check(whole['C'] == Y * CU + X * CV, 'composition polynomial')
    check(not whole['integral'], 'coupled repair not a target proof')
    exponent_minus = exponent_whole = 0
    remaining = abs(minus)
    while remaining % 7 == 0:
        exponent_minus += 1
        remaining //= 7
    remaining = whole['states'][0].denominator
    while remaining % 7 == 0:
        exponent_whole += 1
        remaining //= 7
    check(exponent_minus == 1 and exponent_whole == 0, 'entire 7-factor cancels')
    block_denominator = Q(CU, minus).denominator
    # For a rotated second block, the first CRT condition clears the complete
    # block denominator only if d | 2^E+3^ell. Here E=ell=3.
    check(35 % block_denominator != 0, 'short rotation cannot clear whole denominator')
    return dict(
        k=k,
        A=A,
        source_word=source,
        primitive_source_offset=primitive,
        all_one_seed_residues=residues,
        first_word=first,
        second_word=second,
        C_first=CU,
        C_second=CV,
        D_minus=minus,
        D_plus=X + Y,
        numerator_sum_mod_minus=(CU + CV) % minus,
        numerator_difference_mod_plus=(CU - CV) % (X + Y),
        first_block_reduced_denominator=block_denominator,
        short_rotation_denominator_bound=35,
        paired_reduced_denominator=whole['states'][0].denominator,
        paired_integral=whole['integral'],
    )


def scaling_checks():
    from sympy import factorint

    def support(values):
        return sorted(set().union(*(set(factorint(int(value))) for value in values)))

    c0, scale = 47 * 269, 47
    c = c0 * scale
    source = normalize(3, c, (1, 1, 1, 4))
    target = normalize(3, c, (1, 1, 1, 4, 2))
    check(source['integral'] and target['integral'], 'scaled source and target')
    source_support = support([x.numerator for x in source['states']])
    target_support = support([x.numerator for x in target['states']])
    seed_support = support([c])
    check(set(seed_support) <= set(source_support), 'no new prime in scaled seed')
    check(max(target['states']) < max(source['states']), 'scaled strict descent')
    unit_ratios = [x / c for x in source['states']]
    check({x.denominator for x in unit_ratios} == {47}, 'unit integrality still fails')

    def valuation(n, p):
        result = 0
        while n % p == 0:
            n //= p
            result += 1
        return result

    check(
        all(
            valuation(x.numerator, 47) - valuation(c, 47) == -1
            for x in source['states']
        ),
        'scale-invariant valuation deficit',
    )
    return dict(
        offset=c,
        scale=scale,
        source=source,
        target=target,
        source_state_support=source_support,
        target_state_support=target_support,
        seed_support=seed_support,
        normalized_unit_states=unit_ratios,
        normalized_47_valuation=-1,
    )


def run():
    out = dict(
        first_descent=first_descent(2083333),
        arc_thresholds=[threshold(17), threshold(2083335)],
        arc_checks=source_arc_checks(),
        primitive_offsets=primitive_offset_checks(),
        candidate_counts=candidate_count_checks(),
        shuffles=shuffle_checks(),
        coupled=coupled_checks(),
        mod_seven=mod_seven_checks(),
        scaling=scaling_checks(),
    )
    return out
