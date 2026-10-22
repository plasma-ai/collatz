"""Exact evidence for cyclic-factor cancellation and mixed expansion bounds.

The owning main.py calls this module. It uses integer and rational arithmetic,
the original conductor, and retained words or explicit word constructions.
The complete small composition domain corroborates the elementary identities;
it does not prove uniform extraction. Source-dependent comparisons test only
their elementary endpoint arithmetic, never the external source theorems.
"""

from __future__ import annotations

from collections.abc import Sequence
from fractions import Fraction
from itertools import combinations, pairwise
from math import comb, gcd
from typing import Any

from util.structural_selectors import (
    block_capacity,
    certify_factors,
    compositions,
    factors,
    least_period,
    need,
    orders,
    rho,
    valuation,
)

from tools import Checker


def original_data(word: Sequence[int]) -> dict[str, Any]:
    """Compute the original data and every rotated numerator in linear time."""
    w = tuple(word)
    need(len(w) >= 2 and all(e >= 1 for e in w), 'positive word domain')
    k, a = len(w), sum(w)
    delta = 2**a - 3**k
    rotated = [rho(w)]
    for e in w:
        next_numerator, remainder = divmod(3 * rotated[-1] + delta, 2**e)
        need(remainder == 0, 'exact rotated numerator')
        rotated.append(next_numerator)
    need(rotated.pop() == rotated[0], 'cyclic numerator closure')
    original = gcd(delta, rotated[0])
    need(all(x % 2 == 1 for x in rotated), 'all rotated numerators odd')
    need(
        all(gcd(delta, x) == original for x in rotated),
        'every rotation has the same original whole gcd',
    )
    period = least_period(w)
    need(len(set(rotated)) == period, 'exact deterministic state period')
    return {
        'word': w,
        'K': k,
        'A': a,
        'delta': delta,
        'D': abs(delta),
        'rho': rotated[0],
        'rotated': rotated,
        'g': original,
        'q': abs(delta) // original,
        'period': period,
    }


def cyclic_factor(word: Sequence[int], start: int, length: int) -> tuple[int, ...]:
    """Read a literal cyclic factor, keeping every exponent."""
    return tuple(word[(start + j) % len(word)] for j in range(length))


def cancellation(data: dict[str, Any], i: int, j: int, length: int) -> dict[str, Any]:
    """Check smooth cancellation, its nonzero domain, and the full-gcd divisor."""
    w, k, a = data['word'], data['K'], data['A']
    need(0 <= i < k and 0 <= j < k and i != j, 'distinct cyclic positions')
    need(1 <= length < k, 'proper nonempty factor')
    block = cyclic_factor(w, i, length)
    need(block == cyclic_factor(w, j, length), 'the actual factors agree')
    b = sum(block)
    rotated, delta = data['rotated'], data['delta']
    first, last = (
        rotated[i] - rotated[j],
        rotated[(i + length) % k] - rotated[(j + length) % k],
    )
    t, remainder = divmod(first, 2 ** (b + 1))
    need(remainder == 0, 'full forward smooth division')
    need(last == 2 * 3**length * t, 'full backward smooth division')
    need(t % data['g'] == 0, 'the original whole gcd divides T')
    if data['period'] == k:
        need(t != 0, 'primitive itinerary forbids equal distinct states')
    if t:
        need(data['g'] <= gcd(data['D'], t) <= abs(t), 'all components retained')

    gap = cyclic_factor(w, i, (j - i) % k)
    c, s = sum(gap), len(gap)
    multiplier = 2**c - 3**s
    need(
        multiplier * rotated[i] == 2 ** (c + b + 1) * t + delta * rho(gap),
        'exact gap identity with nonunit multiplier retained',
    )
    envelope = (2 ** (a - k) - 1) * (3 ** (k - 1) - 2 ** (k - 1))
    need(
        abs(t) * max(2**b, 3**length) <= envelope,
        'both original numerator range bounds',
    )
    if t and 5 * length >= 2 * k:
        need(data['g'] ** 25 < 2 ** (25 * a - k), 'two-fifths whole-gcd saving')
    return {
        **data,
        'i': i,
        'j': j,
        'n': length,
        'b': b,
        'c': c,
        's': s,
        'F': multiplier,
        'T': t,
        'envelope': envelope,
    }


def local_rule(data: dict[str, Any], prime: int) -> list[int | float]:
    """Test exact valuations whenever the strict local hypothesis is met."""
    e, t, f, actual = (valuation(data[key], prime) for key in ('D', 'T', 'F', 'rho'))
    need(e >= 1, 'prime divides the original conductor')
    if t < e:
        need(t >= f and actual == t - f, 'exact nonunit valuation subtraction')
        selected = prime ** (int(actual) + 1)
        need(
            data['D'] % selected == 0 and data['rho'] % selected != 0,
            'selected divisor is omitted in the original numerator',
        )
    return [e, actual, t, f]


def local_orders(data: dict[str, Any], prime: int, exponent: int) -> list[int]:
    """Certify minimal orders in the actual selected or full prime-power ring."""
    need(factors(prime) == {prime: 1}, 'order modulus has a prime base')
    modulus = prime**exponent
    need(data['D'] % modulus == 0, 'prime power lies in the original conductor')
    need(
        pow(2, data['A'], modulus) == pow(3, data['K'], modulus),
        'completed quotient relation',
    )
    gap_ratio = pow(2, data['c'], modulus) * pow(3, -data['s'], modulus) % modulus
    factor_ratio = pow(2, data['b'], modulus) * pow(3, -data['n'], modulus) % modulus
    return orders(prime, exponent, [2, 3, gap_ratio, factor_ratio])


def expansion_envelope(data: dict[str, Any]) -> Fraction:
    """Certify a cyclic expansion envelope using the full prefix-height range."""
    need(data['delta'] > 0, 'positive conductor for the expansion envelope')
    heights, height = [Fraction(1)], Fraction(1)
    for e in data['word']:
        height *= Fraction(3, 2**e)
        heights.append(height)
    need(height < 1, 'completed linear contraction')
    envelope = max(heights) / min(heights)
    bound = Fraction(data['K'] * 2 ** data['A'], 3 * data['delta']) * envelope
    need(
        all(0 < Fraction(x, data['delta']) <= bound for x in data['rotated']),
        'all original states lie in the proved expansion envelope',
    )
    return envelope


def factor_count(word: Sequence[int], length: int) -> int:
    """Count distinct actual cyclic factors, without quotienting rotations."""
    return len({cyclic_factor(word, i, length) for i in range(len(word))})


def longest_repeat(word: Sequence[int]) -> int:
    """Find the longest cyclic repeat via adjacent lexicographic rotations."""
    w, k = tuple(word), len(word)
    order = sorted(range(k), key=lambda i: w[i:] + w[:i])
    answer = 0
    for i, j in pairwise(order):
        length = 0
        while length < k and w[(i + length) % k] == w[(j + length) % k]:
            length += 1
        answer = max(answer, length)
    return answer


def first_return(data: dict[str, Any]) -> list[dict[str, Any]]:
    """Inspect literal first contracting returns, keeping the original q."""
    w, k = data['word'], data['K']
    need(data['delta'] > 0, 'positive completed conductor')
    lengths = []
    for i in range(k):
        length = next(
            n for n in range(1, k + 1) if 2 ** sum(cyclic_factor(w, i, n)) > 3**n
        )
        lengths.append(length)
    seen: set[int] = set()
    records = []
    for start in range(k):
        path: list[int] = []
        current = start
        while current not in path and current not in seen:
            path.append(current)
            current = (current + lengths[current]) % k
        if current in path:
            cycle = path[path.index(current) :]
            blocks = [cyclic_factor(w, i, lengths[i]) for i in cycle]
            fixed = [Fraction(rho(b), 2 ** sum(b) - 3 ** len(b)) for b in blocks]
            states = [Fraction(data['rotated'][i], data['delta']) for i in cycle]
            need(len(set(states)) == len(cycle), 'distinct original return states')
            need(
                all(x.denominator == data['q'] for x in states),
                'return retains the original reduced denominator',
            )
            need(all(min(fixed) <= x <= max(fixed) for x in states), 'return interval')
            for place, block in enumerate(blocks):
                need(
                    2 ** sum(block) * states[(place + 1) % len(cycle)]
                    == 3 ** len(block) * states[place] + rho(block),
                    'literal return endpoint equation',
                )
            width = max(fixed) - min(fixed)
            capacity = min(
                width // 2 + 1,
                sum(width // (2 * 2 ** sum(b)) + 1 for b in set(blocks)),
            )
            need(
                data['g'] * len(cycle) <= data['D'] * capacity,
                'return capacity bounds the original whole gcd',
            )
            records.append(
                {'cycle': cycle, 'M': capacity, 'W': width, 'states': states}
            )
        seen.update(path)
    return records


def fixture_word(case: dict[str, Any]) -> tuple[int, ...]:
    """Rebuild a retained literal word or its fully specified construction."""
    if 'word' in case:
        return tuple(case['word'])
    if 'runs' in case:
        return sum((tuple(block) * count for block, count in case['runs']), ())
    if 'labels' in case:
        return sum((tuple(case['blocks'][i]) for i in case['labels']), ())
    k, multiplier = case['K'], case['multiplier']
    need(gcd(k, multiplier) == 1, 'residue coding visits every residue once')
    intervals = case['intervals']
    need(
        all(0 <= lo < hi <= k for lo, hi in intervals)
        and all(left[1] <= right[0] for left, right in pairwise(intervals)),
        'disjoint ordered residue intervals',
    )
    return tuple(
        1 + any(lo <= i * multiplier % k < hi for lo, hi in intervals) for i in range(k)
    )


def retained_case(case: dict[str, Any]) -> dict[str, Any]:
    """Check independent fixture values, local hypotheses, and named orders."""
    word = fixture_word(case)
    data = cancellation(original_data(word), *case['repeat'])
    need(data['period'] == len(word), 'retained positive or twin word primitive')
    for key in ('K', 'A', 'delta', 'rho', 'T', 'F', 'g'):
        if key in case:
            need(data[key] == case[key], f'retained {key}')
    for i in (data['i'], data['j'], (data['i'] + data['n']) % len(word)):
        need(
            data['rotated'][i] == rho(word[i:] + word[:i]), 'direct rotated evaluation'
        )
    if 'factors' in case:
        certify_factors(data['D'], case['factors'])
        for p, _ in case['factors']:
            local_rule(data, p)
    if 'p' in case:
        p = case['p']
        need(local_rule(data, p) == case['valuations'], 'retained local valuations')
        for precision, expected in case['orders']:
            need(
                local_orders(data, p, precision) == expected, 'retained minimal orders'
            )
    return data


def run(checker: Checker, controls: dict[str, Any]) -> None:
    """Run all retained cases and the exact declared finite domain."""
    same = [retained_case(case) for case in controls['same_cell']]
    need(same[0]['D'] == same[1]['D'], 'same original conductor')
    need(same[0]['g'] == 1 and same[1]['g'] == 5, 'word-sensitive gcds')
    need(valuation(same[1]['rho'], 5) == 1, 'second word saturates the original 5')
    checker.check(
        'repeated factors: distinct selections at the same (17,27) cell', True
    )

    for data, expected in zip(same, controls['singleton_returns'], strict=True):
        returned = first_return(data)
        need(len(returned) == 1, 'one first-return cycle')
        record = returned[0]
        need(
            record['cycle'] == [10] and record['M'] == 1 and record['W'] == 0, 'no gain'
        )
        need(record['states'] == [Fraction(*expected)], 'retained singleton state')
    switch = retained_case(controls['switching'])
    returned = first_return(switch)
    need(len(returned) == 1, 'one switching return cycle')
    need(
        returned[0]['cycle'] == [0, 41, 46, 51, 56, 61]
        and returned[0]['M'] == 3
        and returned[0]['W'] == Fraction(*controls['switching']['return_width']),
        'exact six-state mixed return with capacity three',
    )
    checker.check(
        'first contracting returns: singleton failure and six-state success', True
    )

    retained_case(controls['nonunit_lift'])
    separated = retained_case(controls['separated_copies'])
    need(5 * separated['n'] >= 2 * separated['K'], 'two-fifths repeated factor')
    retained_case(controls['torsion'])
    twin = retained_case(controls['twin'])
    need(
        twin['g'] == twin['D'] and abs(twin['T']) >= twin['D'], 'attained twin retained'
    )
    zero_case = controls['zero']
    zero = cancellation(original_data(zero_case['word']), *zero_case['repeat'])
    need(
        zero['period'] < zero['K'] and zero['T'] == 0 and zero['g'] == zero['D'],
        'primitivity is necessary for a nonzero mismatch',
    )
    checker.check(
        'repeated factors: nonunit lift, separated copies, torsion, twin, and zero',
        True,
    )

    words_checked = pairs_checked = local_checked = long_checked = 0
    for k in range(2, 8):
        for a in range(k, 2 * k + 1):
            primes = factors(abs(2**a - 3**k))
            for word in compositions(k, a):
                original = original_data(word)
                need(
                    original['rotated'] == [rho(word[i:] + word[:i]) for i in range(k)],
                    'all small rotations independently evaluated',
                )
                words_checked += 1
                for i, j in combinations(range(k), 2):
                    length = 0
                    while (
                        length < k - 1
                        and word[(i + length) % k] == word[(j + length) % k]
                    ):
                        length += 1
                        data = cancellation(original, i, j, length)
                        pairs_checked += 1
                        for p in primes:
                            values = local_rule(data, p)
                            local_checked += values[2] < values[0]
                        long_checked += bool(data['T']) and 5 * length >= 2 * k
    need(
        words_checked == sum(comb(2 * k, k) for k in range(2, 8)),
        'full composition coverage',
    )
    checker.check(
        'repeated-factor identities on every declared small word and matching pair',
        True,
        f'{words_checked} words, {pairs_checked} factors, {local_checked} local deficits, '
        f'{long_checked} two-fifths comparisons',
    )

    # Exact rational endpoint and derivative estimates, separate from source validity.
    need(
        Fraction(8192, 25) - 10 - 14 * 13 == Fraction(3392, 25), 'large-range endpoint'
    )
    need(Fraction(1, 25) > Fraction(28, 8192), 'large-range derivative lower bound')
    need(3**5 < 2**8 and 3**11 > 2**17 and 3**7 > 512, 'power comparisons')
    need(4 * (11 * 9 + 6) < 512 and 2**9 > 44 * 10 + 24, 'logarithmic endpoints')
    need(44 * 10 + 24 > 44, 'doubling preserves the linear comparison')
    checker.check(
        'qualified comparisons: exact endpoints and induction constants only', True
    )

    for case in controls['rotation_codes']:
        data = retained_case(case)
        k, n = data['K'], data['n']
        envelope = expansion_envelope(data)
        need(
            envelope < case['envelope_ceiling'] <= k, 'certified small cyclic expansion'
        )
        need(n == 11 * (k - 1).bit_length() + 6, 'exact logarithmic length')
        complexity = factor_count(data['word'], n)
        need(
            complexity == case['complexity'] <= 4 * n < k,
            'actual short-factor complexity',
        )
        longest = longest_repeat(data['word'])
        need(
            longest == case['longest_repeat'] and 5 * longest < 2 * k,
            'no two-fifths repeat',
        )
        need(
            data['envelope'] >= data['D'] * max(2 ** data['b'], 3**n),
            'cell-only envelope does not establish this comparison',
        )
        need(0 < abs(data['T']) < data['D'], 'strict original-gcd mismatch')
        need(3 ** (n + 1) > 512 * k**16, 'source-based sufficient inequality')
        need(
            abs(data['T']) * 2 * 3 ** (n + 1) < k * 2 ** data['A'] * envelope,
            'elementary expansion bound before the source specialization',
        )
        need(
            valuation(data['rho'], 5) == case['v5'],
            'word change retains or removes the original 5 component',
        )
    checker.check('mixed expansion: distinct 5 and 13 selections at (1004,1592)', True)

    case = controls['debruijn']
    bits, m = tuple(int(b) for b in case['bits']), case['order']
    need(len(bits) == 2**m and set(bits) == {0, 1}, 'retained binary domain')
    need(factor_count(bits, m) == 2**m, 'every length-m binary factor occurs once')
    blocks = [tuple(case['blocks'][b]) for b in bits]
    need(all(len(b) == 5 and sum(b) == 8 for b in blocks), 'fixed legal cells')
    word = sum(blocks, ())
    original = original_data(word)
    k, n = original['K'], 11 * (original['K'] - 1).bit_length() + 6
    need(original['period'] == k and original['delta'] > 0, 'primitive positive word')
    need(
        all((e > 2) == (i % 5 == 4) for i, e in enumerate(word)),
        'block-end markers recover the exact phase',
    )
    need(3**5 < 2**8 and Fraction(3, 2) ** 8 < 26 < k, 'uniform expansion envelope')
    need(5 * (m + 1) <= n < k and factor_count(word, n) == k, 'no logarithmic repeat')
    need(longest_repeat(word) < 5 * (m + 1), 'full short-repeat boundary')
    capacity = block_capacity(blocks)
    need(
        capacity['M'] == 1 and capacity['r'] == 2**m, 'alternative legal-state capacity'
    )
    need(original['g'] * 2**m <= original['D'], 'alternative whole-gcd bound retained')
    checker.check('growth-only extraction fails on a retained de Bruijn word', True)
