"""Check actual relative-carry transitions and the retained finite controls.

The owning main.py supplies the finite grids in assets/relative_carry.json.
All arithmetic is integral or Fraction arithmetic. The universal local
counting lemma, full-H1 transfer, conditional terminal theorem, and infinite
symbolic H1 assertion are prose proofs, not extrapolations from these checks.
"""

from __future__ import annotations

from collections.abc import Callable
from fractions import Fraction
from itertools import pairwise

from tools import Checker


def step(value: int) -> int:
    """Apply the actual integer shortcut map."""
    return (3 * value + 1) // 2 if value % 2 else value // 2


def order(value: int) -> int:
    """Return the binary valuation of a nonzero signed integer."""
    if not value:
        raise ValueError('zero has no finite binary valuation')
    value = abs(value)
    return (value & -value).bit_length() - 1


def coefficients(count: int) -> tuple[int, int]:
    """Return coprime odd coefficients, retaining both signs of the count."""
    return 3 ** max(count, 0), 3 ** max(-count, 0)


def transition(count: int, carry: int, source_bit: int) -> tuple[int, int, int]:
    """Return candidate bit and exact new primitive state."""
    if source_bit not in (0, 1):
        raise ValueError('binary source bit required')
    candidate_bit = source_bit ^ (carry & 1)
    new_count = count + source_bit - candidate_bit
    _, denominator = coefficients(count)
    new_numerator, new_denominator = coefficients(new_count)
    factor_num = 3**source_bit * new_denominator
    if factor_num % denominator:
        raise RuntimeError('nonintegral transition factor')
    factor = factor_num // denominator
    numerator = (
        factor * carry
        + new_numerator * (1 - candidate_bit)
        - new_denominator * (1 - source_bit)
    )
    if factor not in (1, 3) or numerator % 2:
        raise RuntimeError('illegal primitive transition')
    return candidate_bit, new_count, numerator // 2


def actual_pair(
    source: int, candidate: int, length: int, initial_count: int = 0
) -> tuple[str, str, list[tuple[int, int]], list[tuple[int, int]]]:
    """Replay two actual paths and check every primitive quotient transition."""
    if min(source, candidate) <= 0:
        raise ValueError('positive natural pair required')
    count = initial_count
    numerator, denominator = coefficients(count)
    carry = numerator * (candidate + 1) - denominator * (source + 1)
    states, values = [(count, carry)], [(source, candidate)]
    source_word, candidate_word = [], []
    for _ in range(length):
        source_bit, candidate_bit = source % 2, candidate % 2
        bit, count, carry = transition(count, carry, source_bit)
        if bit != candidate_bit:
            raise RuntimeError('predicted candidate parity is not actual')
        source_word.append(str(source_bit))
        candidate_word.append(str(candidate_bit))
        source, candidate = step(source), step(candidate)
        numerator, denominator = coefficients(count)
        if carry != numerator * (candidate + 1) - denominator * (source + 1):
            raise RuntimeError('primitive carry lost the actual integer quotient')
        if (source == candidate) != (
            carry == (numerator - denominator) * (candidate + 1)
        ):
            raise RuntimeError('terminal equality mismatch')
        states.append((count, carry))
        values.append((source, candidate))
    return ''.join(source_word), ''.join(candidate_word), states, values


def word_data(word: str) -> tuple[int, int, int]:
    """Return one-count, ordinary carry and plus-one carry independently."""
    count, ordinary, plus = 0, 0, 0
    for time, letter in enumerate(word):
        if letter not in '01':
            raise ValueError('binary word required')
        bit = int(letter)
        count += bit
        ordinary = 3**bit * ordinary + bit * 2**time
        plus = 3**bit * plus + (1 - bit) * 2**time
    if plus != ordinary + 2 ** len(word) - 3**count:
        raise RuntimeError('the two affine coordinate formulas disagree')
    return count, ordinary, plus


def parity_residue(word: str) -> int:
    """Derive the unique seed cylinder from its integral endpoint equation."""
    count, carry, _ = word_data(word)
    modulus = 2 ** len(word)
    return (-carry * pow(3**count, -1, modulus)) % modulus


def loop_errors(loop: dict) -> list[str]:
    """Check the supplied loop certificate, including all its integer guards."""
    source_word, candidate_word = loop['source_word'], loop['candidate_word']
    trace = [tuple(item) for item in loop['states']]
    errors = []
    if len(source_word) != len(candidate_word) or len(trace) != len(source_word) + 1:
        return ['inconsistent loop lengths']
    if trace[0] != (1, 0) or trace[-1] != trace[0]:
        errors.append('not the stated return')
    for time, source_letter in enumerate(source_word):
        bit, count, carry = transition(*trace[time], int(source_letter))
        if bit != int(candidate_word[time]) or (count, carry) != trace[time + 1]:
            errors.append(f'wrong edge at {time}')
    for count, carry in trace:
        numerator, denominator = coefficients(count)
        if numerator == denominator:
            if carry == 0:
                errors.append('unconditional terminal in loop')
        elif Fraction(carry, numerator - denominator) >= 2:
            errors.append('positive meeting is not excluded')
        if abs(count) > 2 or abs(carry) > 7 or (carry and order(carry) > 1):
            errors.append('state exceeds stated bounds')
    for name, word in [('source', source_word), ('candidate', candidate_word)]:
        count, carry, plus = word_data(word)
        if count != 4 or len(word) != 12:
            errors.append('wrong count or time')
        if carry != loop[f'{name}_carry'] or plus != loop[f'{name}_plus_carry']:
            errors.append('wrong affine formula')
    if loop['source_plus_carry'] != 3 * loop['candidate_plus_carry']:
        errors.append('lost ternary ratio')
    if (parity_residue(candidate_word) + 1) % 4096 != loop['candidate_plus_residue']:
        errors.append('wrong quotient residue')
    return errors


def source_score(seed: int) -> tuple[int, int]:
    """Compute the whole maximum and an attaining time by the proved cutoff."""
    upper_num, upper_den = (seed + 1) ** 3, 1
    maximum, attaining, time, value = 0, 0, 0, seed
    while upper_num >= upper_den:
        score = 3 * order(value + 1) - 2 * time
        if score > maximum:
            maximum, attaining = score, time
        value, time = step(value), time + 1
        upper_num *= 27
        upper_den *= 32
    return maximum, attaining


def check_local_bounds(checker: Checker, data: dict) -> None:
    """Test the local counting bound and exact failure cost on actual pairs."""
    maximum = data['maximum_seed']
    count_bound = data['absolute_count_difference']
    good, tested, forced, cost_cases = True, 0, 0, 0
    for source in range(1, maximum + 1, 2):
        depth = order(source + 1)
        for candidate in range(1, maximum + 1):
            for count in range(-count_bound, count_bound + 1):
                _, candidate_word, trace, values = actual_pair(
                    source, candidate, depth, count
                )
                omissions = candidate_word.count('0')
                valuations = [order(k) for _, k in trace[:-1] if k]
                bound = max(valuations, default=0)
                horizon = (omissions + 1) * (bound + 1)
                zeros = [j for j, (_, k) in enumerate(trace[:-1]) if k == 0]
                if depth >= horizon:
                    forced += 1
                    good &= bool(zeros) and zeros[0] < horizon
                local_score = max(
                    3 * order(y + 1) - 2 * j for j, (_, y) in enumerate(values)
                )
                good &= local_score >= 3 * depth - 5 * horizon
                for lag in zeros:
                    good &= order(values[lag][1] + 1) == depth - lag
                tested += 1
    checker.check(
        'relative carry: local cancellation bound on every declared actual pair',
        good
        and tested == maximum // 2 * maximum * (2 * count_bound + 1)
        and forced == 110,
    )
    cost_ok = True
    scores = {seed: source_score(seed) for seed in range(1, maximum + 1)}
    for source in range(1, maximum + 1):
        source_max, lag = scores[source]
        for candidate in range(1, maximum + 1):
            candidate_max = scores[candidate][0]
            if source_max <= candidate_max:
                continue
            radius = (source_max - candidate_max + 4) // 5
            _, candidate_word, trace, values = actual_pair(
                source, candidate, lag + radius
            )
            window = trace[lag : lag + radius]
            cost_ok &= all(k != 0 for _, k in window)
            if any(k == 0 for _, k in window):
                continue
            depth = order(values[lag][0] + 1)
            bound = max(order(k) for _, k in window)
            omissions = candidate_word[lag : lag + radius].count('0')
            cost_ok &= (
                1 <= radius <= depth and (omissions + 1) * (bound + 1) >= radius + 1
            )
            cost_cases += 1
    checker.check(
        'relative carry: score-deficit product cost on complete declared seed grid',
        cost_ok and cost_cases == 1783,
    )
    print(
        f'  relative carry: {tested} local inputs, {forced} forcing cases, {cost_cases} deficit windows'
    )


def check_natural_families(
    checker: Checker, data: dict, bounded_score: Callable[[int], int]
) -> None:
    """Check the natural loop, omission and valuation controls exactly."""
    loop = data['loop']
    source_word, candidate_word = loop['source_word'], loop['candidate_word']
    good = True
    for depth in data['deep_loop_depths']:
        base = (3129 * pow(3 ** (depth - 1), -1, 4096)) % 4096
        choices = [
            base + 4096 * k for k in range(3) if (2**depth * (base + 4096 * k)) % 3 == 1
        ]
        if len(choices) != 1:
            raise RuntimeError('nonunique natural loop lift')
        odd_part = choices[0]
        source = 2**depth * odd_part - 1
        expected_source = '1' * depth + source_word
        expected_candidate = '0' + '1' * (depth - 1) + candidate_word
        actual_source, actual_candidate, trace, values = actual_pair(
            source, source - 1, depth + 12
        )
        good &= (
            actual_source == expected_source and actual_candidate == expected_candidate
        )
        good &= trace[depth:] == [tuple(item) for item in loop['states']]
        good &= source % 3 == 0 and 0 < source - 1 < source
        good &= all(x >= source and x != y for x, y in values)
        good &= {x for x, _ in values}.isdisjoint(y for _, y in values)
        good &= values[-1][0] == 3 * values[-1][1] + 2
        good &= 1 <= odd_part <= 12287 and odd_part % 2 == 1
        good &= bounded_score(source) == 3 * depth
        good &= bounded_score(source - 1) == 3 * depth - 5
        if depth == data['deep_loop_control']['depth']:
            good &= odd_part == data['deep_loop_control']['odd_part']
            good &= source == int(data['deep_loop_control']['source'])
    checker.check(
        'relative carry: natural deep-pd loop family and original-seed height', good
    )
    checker.check(
        'relative carry: exact whole-future bounds for all deep loop parameters',
        12287**3 * 27**209 < 32**209
        and 3**210 > 2 ** (210 + 12)
        and 3 ** (210 - 13) > 2 ** (210 + 12)
        and 3**209 > 2**25 * 3**4
        and 3**4 * 2**12 < 3**12,
    )
    omission_ok = True
    for second_depth in data['omission_second_depths']:
        depth = 20 * (second_depth + 4)
        modulus = 2 ** (second_depth + 2)
        base = ((2 ** (second_depth + 1) - 1) * pow(3**depth, -1, modulus)) % modulus
        choices = [
            base + k * modulus
            for k in range(3)
            if (2**depth * (base + k * modulus)) % 3 == 1
        ]
        if len(choices) != 1:
            raise RuntimeError('nonunique omission-family lift')
        odd_part = choices[0]
        source = 2**depth * odd_part - 1
        core = (3**depth * odd_part + 1) // 2 ** (second_depth + 1)
        source_bits, candidate_bits, trace, values = actual_pair(
            source, source - 1, depth + second_depth + 1
        )
        omission_ok &= source_bits == '1' * depth + '0' + '1' * second_depth
        omission_ok &= candidate_bits == '0' + '1' * (depth - 1) + '001' + '0' * (
            second_depth - 2
        )
        omission_ok &= core % 2 == 1 and values[-1] == (
            3**second_depth * core - 1,
            core,
        )
        omission_ok &= trace[-1] == (second_depth, 3**second_depth)
        omission_ok &= all(x >= source and x != y for x, y in values)
        omission_ok &= source % 3 == 0 and bounded_score(source) == 3 * depth
        omission_ok &= max(order(k) for _, k in trace if k) <= 1
    checker.check(
        'relative carry: omission family from an initial whole-future pd root',
        omission_ok and 2 * 27**5 < 32**5,
    )
    pd_omission_ok = True
    for parameter in data['pd_omission_parameters']:
        depth = 18 * parameter + 5
        source = (2 ** (depth + 3) - 13) // 9
        source_bits, candidate_bits, trace, values = actual_pair(
            source, source - 1, depth + 3
        )
        pd_omission_ok &= source_bits == '110' + '1' * depth
        pd_omission_ok &= candidate_bits == '01001' + '0' * (depth - 2)
        pd_omission_ok &= values[3][0] == 2**depth - 1
        pd_omission_ok &= bounded_score(values[3][0]) == 3 * depth
        pd_omission_ok &= candidate_bits[3:].count('0') == depth - 1
        pd_omission_ok &= trace[-1] == (depth, 3**depth)
        pd_omission_ok &= values[-1] == (3**depth - 1, 1)
        pd_omission_ok &= source % 3 == 0 and all(
            x >= source and x != y for x, y in values
        )
        pd_omission_ok &= max(order(k) for _, k in trace if k) <= 1
        pd_omission_ok &= all(y <= source - 1 for _, y in values)
        pd_omission_ok &= {x for x, _ in values}.isdisjoint(y for _, y in values)
    checker.check(
        'relative carry: unbounded-omission family on an actual whole-future pd run',
        pd_omission_ok,
    )
    valuation_ok = True
    for depth in data['valuation_depths']:
        source, candidate = 2**depth - 1, 2 ** (depth - 1) - 1
        source_bits, candidate_bits, trace, values = actual_pair(
            source, candidate, depth - 1
        )
        valuation_ok &= source_bits == candidate_bits == '1' * (depth - 1)
        valuation_ok &= trace == [
            (0, -(3**t) * 2 ** (depth - 1 - t)) for t in range(depth)
        ]
        valuation_ok &= source % 3 == 0 and bounded_score(source) == 3 * depth
        valuation_ok &= all(x != y for x, y in values)
    checker.check(
        'relative carry: omission-free nonzero valuation blocks at actual pd roots',
        valuation_ok,
    )


def check_symbolic_prefix(checker: Checker, data: dict) -> None:
    """Check actual finite lifts and the explicit long-run score formulas."""
    symbolic, loop = data['symbolic'], data['loop']
    depths = range(
        symbolic['first_depth'], symbolic['first_depth'] + symbolic['prefix_periods']
    )
    source_word = '1' + ''.join('1' * d + loop['source_word'] for d in depths)
    candidate_word = '0' + ''.join('1' * d + loop['candidate_word'] for d in depths)
    modulus = 2 ** len(source_word)
    source = parity_residue(source_word) + modulus
    actual_source, actual_candidate, trace, values = actual_pair(
        source, source - 1, len(source_word)
    )
    checker.check(
        'relative carry: actual natural lift of the declared paired symbolic prefix',
        actual_source == source_word
        and actual_candidate == candidate_word
        and all(
            state in [tuple(item) for item in loop['states']] for state in trace[1:]
        )
        and all(x != y for x, y in values),
    )
    good = True
    for bridge, constant in [(9, 15), (12, 21)]:
        for depth in symbolic['tested_long_depths']:
            time = 0
            for later in range(1, 9):
                time += depth + later - 1 + bridge
                score = 3 * (depth + later) - 2 * time
                formula = 3 * depth - later**2 - (2 * depth + 2 * bridge - 4) * later
                good &= score == formula
                good &= (
                    (score == depth - constant)
                    if later == 1
                    else (score < depth - constant)
                )
            for offset in range(depth):
                local = 3 * (depth - offset)
                following = depth - constant + 2 * offset
                good &= (local >= following) == (5 * offset <= 2 * depth + constant)
    checker.check(
        'relative carry: exact finite long-run score identities for both bridges', good
    )
    checker.check(
        'relative carry: distinct recurrent zero gaps in the symbolic control',
        '0000000' in source_word and '00000' not in candidate_word,
    )


def check_source_clock(checker: Checker, bounded_score: Callable[[int], int]) -> None:
    """Check exact pd interval charges and local cost transport to every time."""
    cache: dict[int, int] = {}

    def score(value: int) -> int:
        if value not in cache:
            cache[value] = bounded_score(value)
        return cache[value]

    good, intervals, positions, positive = True, 0, 0, 0
    for source in [*range(3, 32, 2), 2**210 * 1363 - 1]:
        span = 64 if source < 32 else 8
        for candidate in {1, source - 1}:
            _, _, _, initial_values = actual_pair(source, candidate, span)
            pd_times = [
                t
                for t, (x, _) in enumerate(initial_values)
                if score(x) == 3 * order(x + 1)
            ]
            extra = max(order(x + 1) for x, _ in initial_values)
            _, candidate_word, trace, values = actual_pair(
                source, candidate, span + extra
            )
            for left, right in pairwise(pd_times):
                left_depth, right_depth = (
                    order(values[left][0] + 1),
                    order(values[right][0] + 1),
                )
                charge = 3 * left_depth + 2 * (right - left) - 3 * right_depth
                good &= 0 <= charge <= 5
                omissions = candidate_word[right : right + right_depth].count('0')
                valuation = max(
                    (order(k) for _, k in trace[right : right + right_depth] if k),
                    default=0,
                )
                cost = (omissions + 1) * (valuation + 1)
                lower = 3 * left_depth - 5 - 5 * cost
                positive += int(lower > 0)
                for time in range(left, right):
                    exact_lower = 3 * right_depth - 5 * cost - 2 * (right - time)
                    good &= (
                        exact_lower
                        == 3 * left_depth - charge + 2 * (time - left) - 5 * cost
                    )
                    good &= score(values[time][1]) >= exact_lower >= lower
                    positions += 1
                intervals += 1
    checker.check(
        'relative carry: preceding-pd-depth budget transports across every declared interval',
        good and (intervals, positions, positive) == (1050, 1912, 11),
    )
    print(
        f'  relative carry source clock: {intervals} intervals, {positions} positions, {positive} positive lower bounds'
    )


def check_relative_carry(
    checker: Checker, data: dict, bounded_score: Callable[[int], int]
) -> None:
    """Run all declared relative-carry controls; every failure survives -O."""
    checker.check(
        'relative carry: declared grid and parameter coverage',
        data['pair_grid'] == {'maximum_seed': 32, 'steps': 24}
        and data['local_grid'] == {'maximum_seed': 64, 'absolute_count_difference': 2}
        and data['deep_loop_depths'] == [210, 211, 212, 226]
        and data['omission_second_depths'] == [2, 3, 5, 8, 13]
        and data['pd_omission_parameters'] == [0, 1, 2, 4]
        and data['valuation_depths'] == [2, 8, 16, 32]
        and data['symbolic']
        == {
            'first_depth': 30,
            'prefix_periods': 4,
            'tested_long_depths': [30, 31, 64, 101],
        },
    )
    grid = data['pair_grid']
    pairs = 0
    for source in range(1, grid['maximum_seed'] + 1):
        for candidate in range(1, grid['maximum_seed'] + 1):
            actual_pair(source, candidate, grid['steps'])
            pairs += 1
    checker.check(
        'relative carry: exact transition, quotient and terminal on the complete pair grid',
        pairs == grid['maximum_seed'] ** 2,
    )
    errors = loop_errors(data['loop'])
    checker.check(
        'relative carry: complete nonterminal loop certificate',
        not errors,
        '; '.join(errors),
    )
    broken = dict(data['loop'])
    broken['states'] = [list(state) for state in data['loop']['states']]
    broken['states'][4][1] += 2
    checker.check(
        'relative carry: altered loop state is rejected', bool(loop_errors(broken))
    )
    terminal = data['nonzero_terminal']
    _, _, trace, values = actual_pair(terminal['source'], terminal['candidate'], 1)
    checker.check(
        'relative carry: actual meeting with nonzero primitive carry',
        trace[-1] == tuple(terminal['state'])
        and values[-1] == (terminal['endpoint'], terminal['endpoint'])
        and trace[-1][1] != 0,
    )
    check_local_bounds(checker, data['local_grid'])
    check_natural_families(checker, data, bounded_score)
    check_symbolic_prefix(checker, data)
    check_source_clock(checker, bounded_score)
    reference = data['reference_shift']
    source, candidate = reference['source'], reference['candidate']
    source_bits, candidate_bits, _, values = actual_pair(source, candidate, 5)
    future = reference['source_future_to_one']
    checker.check(
        'relative carry: artificial binary normalization loses the actual source endpoint',
        values[1] == (35, 11)
        and step(11) == reference['false_endpoint']
        and reference['false_endpoint'] == (35 + 1) // 2 - 1
        and step(35) == 53
        and reference['false_endpoint'] not in future
        and future[0] == source
        and future[-1] == 1
        and all(step(x) == y for x, y in pairwise(future))
        and step(1) == 2
        and step(2) == 1,
    )
    checker.check(
        'relative carry: the same natural pair has a later actual join',
        source_bits == reference['source_join_word']
        and candidate_bits == reference['candidate_join_word']
        and values[-1] == (reference['join_endpoint'], reference['join_endpoint']),
    )
