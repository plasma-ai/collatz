"""Exact finite checks of bounded digit selectors and matched collision carries.

The owning main.py is the entry point. All arithmetic is integral or Fraction.
Full binary boxes are used only at K<=18; the 75-letter control uses two
positions. A complete 348-word domain checks both binary and ternary fibers.
The tests corroborate the displayed proofs and retain counterexamples; they
do not classify collisions on unrestricted words or verify any source proof.
"""

from __future__ import annotations

from collections.abc import Sequence
from fractions import Fraction
from itertools import combinations, pairwise
from math import gcd, lcm
from typing import Any

from util.carry_combinations import smooth_part
from util.repeated_factors import original_data
from util.structural_selectors import factors, need, orders, rho, valuation

from tools import Checker


def quotient_units(data: dict[str, Any]) -> list[int]:
    """The actual rotation multipliers, including every original component."""
    prefix = 0
    result = []
    for i, exponent in enumerate(data['word']):
        result.append(pow(3, i, data['D']) * pow(2, -prefix, data['D']) % data['D'])
        prefix += exponent
    return result


def digits(code: int, base: int, length: int) -> list[int]:
    """Decode a complete, nonnegative bounded coefficient vector."""
    need(0 <= code < base**length, 'digit code lies in its stated box')
    result = []
    for _ in range(length):
        code, digit = divmod(code, base)
        result.append(digit)
    return result


def dual_carry(data: dict[str, Any], c: Sequence[int]) -> dict[str, Any]:
    """Solve L^T lambda=c by one affine recurrence, then check every row."""
    k, word = data['K'], data['word']
    need(len(c) == k, 'one coefficient per actual branch')
    slope, offset = Fraction(1), Fraction(0)
    for i, exponent in enumerate(word):
        slope = 2**exponent * slope / 3
        offset = (2**exponent * offset - c[(i + 1) % k]) / 3
    first = offset / (1 - slope)
    values = [first]
    for i in range(k - 1):
        values.append((2 ** word[i] * values[-1] - c[i + 1]) / 3)
    need(
        all(
            2 ** word[(i - 1) % k] * values[(i - 1) % k] - 3 * values[i] == c[i]
            for i in range(k)
        ),
        'all unequal branch equations of the dual carry',
    )
    dot = sum(a * r for a, r in zip(c, data['rotated'], strict=True))
    need(sum(values) == Fraction(dot, data['delta']), 'exact carry sum')
    psi = sum(a * u for a, u in zip(c, quotient_units(data), strict=True)) % data['D']
    denominator = lcm(*(value.denominator for value in values))
    need(
        denominator == data['D'] // gcd(data['D'], psi),
        'the full quotient gives the exact least common denominator',
    )
    if dot == 0:
        need(data['g'] % denominator == 0, 'collision denominator divides original g')
        if any(c) and max(map(abs, c)) <= 2:
            need(denominator > 1, 'nonzero bounded collision is not an integer carry')
    return {'lambda': values, 'denominator': denominator, 'psi': psi}


def digit_box(
    data: dict[str, Any], base: int, positions: Sequence[int] | None = None
) -> dict[str, int]:
    """Check every fiber; compare its members with one representative."""
    need(base in (2, 3), 'the collision bound uses binary or ternary digits')
    if positions is None:
        positions = list(range(data['K']))
    need(
        len(set(positions)) == len(positions)
        and all(0 <= i < data['K'] for i in positions),
        'distinct actual positions',
    )
    units = quotient_units(data)
    entries = [(0, 0, 0)]
    for i in positions:
        entries = [
            (
                value + a * data['rotated'][i],
                (psi + a * units[i]) % data['D'],
                code + a * base**i,
            )
            for value, psi, code in entries
            for a in range(base)
        ]
    need(len(entries) == base ** len(positions), 'complete finite digit box')
    fibers: dict[int, list[tuple[int, int]]] = {}
    for value, psi, code in entries:
        need(value % data['g'] == 0, 'each sum retains the original whole gcd')
        fibers.setdefault(value, []).append((psi, code))
    span = (base - 1) * sum(data['rotated'][i] for i in positions)
    need(min(fibers) == 0 and max(fibers) == span, 'exact box span')
    need((len(fibers) - 1) * data['g'] <= span, 'whole-gcd counting bound')
    collision_lcm = 1
    collision_checks = 0
    for fiber in fibers.values():
        need(len(fiber) <= data['g'], 'fiber bound in its actual direction')
        need(
            len({psi for psi, _ in fiber}) == len(fiber),
            'quotient injection on a fiber',
        )
        _, first_code = fiber[0]
        first = digits(first_code, base, data['K'])
        for _, code in fiber[1:]:
            second = digits(code, base, data['K'])
            c = [a - b for a, b in zip(first, second, strict=True)]
            result = dual_carry(data, c)
            collision_lcm = lcm(collision_lcm, result['denominator'])
            collision_checks += 1
    need(
        collision_checks == len(entries) - len(fibers),
        'every fiber member compared with its representative',
    )
    need(data['g'] % collision_lcm == 0, 'unrepresented gcd cofactor is retained')
    if data['g'] == 1:
        need(len(fibers) == len(entries), 'g=1 implies bounded dissociation')
    if len(fibers) > 1 and (len(fibers) - 1) * data['D'] > span:
        ordered = sorted(fibers)
        need(
            any(0 < t - s < data['D'] for s, t in pairwise(ordered)),
            'the strict counting premise actually produces a nonzero small gap',
        )
    return {
        'M': len(fibers),
        'span': span,
        'max_fiber': max(map(len, fibers.values())),
        'collision_lcm': collision_lcm,
        'vectors': len(entries),
    }


def certificate(
    data: dict[str, Any], base: int, lower: int, upper: int
) -> dict[str, int]:
    """Check two retained vectors without searching the digit box."""
    low, high = digits(lower, base, data['K']), digits(upper, base, data['K'])
    c = [b - a for a, b in zip(low, high, strict=True)]
    raw = sum(a * r for a, r in zip(c, data['rotated'], strict=True))
    n, a, b = smooth_part(raw)
    mu = (
        (1 if raw > 0 else -1)
        * sum(v * u for v, u in zip(c, quotient_units(data), strict=True))
        * pow(2, -a, data['D'])
        * pow(3, -b, data['D'])
    ) % data['D']
    upper_gcd = gcd(data['D'], n)
    need((n - mu * data['rho']) % data['D'] == 0, 'bounded original-quotient relation')
    need(
        upper_gcd == data['g'] * gcd(data['q'], mu),
        'exact whole-gcd identity with the nonunit loss retained',
    )
    return {'raw': raw, 'N': n, 'v2': a, 'v3': b, 'mu': mu, 'upper_gcd': upper_gcd}


def run(checker: Checker, controls: dict[str, Any], prior: dict[str, Any]) -> None:
    """Replay retained witnesses and the explicitly bounded complete domains."""
    prior_cases = {case['name']: case for case in prior['cases']}
    for case in controls['cases']:
        source = prior_cases[case['source_case']] if 'source_case' in case else case
        data = original_data(source['word'])
        for key in ('K', 'A', 'delta', 'rho', 'g'):
            need(data[key] == source[key], f'original bounded-digit control {key}')
        need(data['period'] == data['K'], 'primitive retained word')
        word = data['word']
        need(
            data['rotated'] == [rho(word[i:] + word[:i]) for i in range(data['K'])],
            'direct evaluation of every actual rotation',
        )
        box = digit_box(data, case['base'], case.get('positions'))
        for key in ('M', 'span', 'max_fiber', 'collision_lcm'):
            if key in case:
                need(box[key] == case[key], f'exact finite box {key}')
        need(
            ((box['M'] - 1) * data['D'] > box['span']) == case['count_strict'],
            'the exact strict counting test',
        )
        result = certificate(data, case['base'], case['lower'], case['upper'])
        need(result == case['certificate'], 'retained bounded digit certificate')
        p = case['p']
        need(factors(p) == {p: 1}, 'selected valuation base is prime')
        vals = [
            valuation(data['D'], p),
            valuation(data['rho'], p),
            valuation(result['N'], p),
            valuation(result['mu'], p),
        ]
        need(
            vals == case['valuations'],
            'exact conductor, numerator and multiplier valuations',
        )
        e, actual, t, f = vals
        if t < e:
            need(0 <= f <= t and actual == t - f, 'nonunit valuation subtraction')
            selected = p ** (int(actual) + 1)
            need(
                data['D'] % selected == 0 and data['rho'] % selected != 0,
                'omitted original prime power',
            )
        for exponent, expected in case['orders']:
            modulus = p**exponent
            need(data['D'] % modulus == 0, 'original selected or full conductor power')
            need(
                pow(2, data['A'], modulus) == pow(3, data['K'], modulus),
                'the completed relation in the tested quotient',
            )
            multiplier = (
                result['mu']
                if case['order_multiplier'] == 'mu'
                else quotient_units(data)[3]
            )
            need(
                orders(p, exponent, [2, 3, multiplier]) == expected,
                'minimal local orders',
            )
        if source['name'] == 'attained_twin':
            need(result['N'] == data['g'] == data['D'], 'the sign boundary is attained')
        else:
            need(0 < result['N'] < data['D'], 'the retained bounded selector is strict')
        anchored = [smooth_part(r - data['delta'])[0] for r in data['rotated']]
        need(min(anchored) == case['anchor_min'], 'all fixed-point anchor candidates')
        need(
            all(gcd(data['D'], n) == data['g'] for n in anchored),
            'anchor preserves the full original gcd exactly',
        )
        need(
            all(
                2 ** word[i] * (data['rotated'][(i + 1) % data['K']] - data['delta'])
                == 3 * (data['rotated'][i] - data['delta'])
                + (4 - 2 ** word[i]) * data['delta']
                for i in range(data['K'])
            ),
            'the anchor keeps every matched signed branch',
        )
        if 'collision' in case:
            witness = case['collision']
            first = digits(witness['first'], case['base'], data['K'])
            second = digits(witness['second'], case['base'], data['K'])
            c = [a - b for a, b in zip(first, second, strict=True)]
            need(c == witness['c'], 'retained collision vectors')
            need(
                sum(v * r for v, r in zip(c, data['rotated'], strict=True)) == 0,
                'collision',
            )
            carry = dual_carry(data, c)
            need(
                carry['lambda']
                == [
                    Fraction(v, witness['denominator'])
                    for v in witness['lambda_numerators']
                ]
                and carry['denominator'] == witness['denominator']
                and carry['psi'] == witness['psi'],
                'retained exact fractional collision carry',
            )
            try:
                certificate(data, case['base'], witness['first'], witness['second'])
            except ValueError as error:
                need(
                    str(error) == 'a zero difference is not a size certificate',
                    'zero rejection',
                )
            else:
                raise ValueError('a collision was treated as a nonzero certificate')
        if 'ternary' in case:
            ternary = digit_box(data, 3)
            need(
                all(ternary[key] == value for key, value in case['ternary'].items()),
                'complete ternary collision control',
            )
    checker.check(
        'bounded digits: exact same-cell powers, nonunit lift, torsion and twin', True
    )
    checker.check(
        'bounded digits: complete retained boxes and fractional collision carries', True
    )
    checker.check(
        'fixed-point anchor: exact gcd transfer and positive size failures', True
    )

    boundary = controls['base_four_boundary']
    data = original_data(boundary['word'])
    need(
        data['rotated'] == boundary['rotated']
        and data['D'] == boundary['D']
        and data['g'] == boundary['g'],
        'base-four boundary uses the original word',
    )
    c = [
        a - b
        for a, b in zip(
            boundary['first_digits'], boundary['second_digits'], strict=True
        )
    ]
    need(
        c == boundary['c'] and max(map(abs, c)) == 3,
        'the excluded coefficient threshold',
    )
    carry = dual_carry(data, c)
    need(
        carry['lambda'] == boundary['lambda']
        and carry['denominator'] == 1
        and carry['psi'] == 0
        and sum(v * r for v, r in zip(c, data['rotated'], strict=True)) == 0,
        'a real integral carry collision at base four with g=1',
    )
    checker.check(
        'bounded digits: base-four integer collision is outside the theorem', True
    )

    word_count = vector_count = 0
    for k in range(2, 6):
        for a in range(k, 2 * k + 1):
            for cuts in combinations(range(1, a), k - 1):
                endpoints = (0, *cuts, a)
                word = tuple(endpoints[i + 1] - endpoints[i] for i in range(k))
                data = original_data(word)
                word_count += 1
                need(
                    all(r <= 2 ** (a - k) * (3**k - 2**k) for r in data['rotated']),
                    'uniform positive-word numerator envelope',
                )
                for base in (2, 3):
                    box = digit_box(data, base)
                    vector_count += box['vectors']
    need(
        word_count == 348 and vector_count == 76868,
        'complete finite word and digit domains',
    )
    checker.check(
        'bounded digits: all 348 small words and all 76868 binary/ternary vectors', True
    )

    blocks = {
        (0, 0): (1, 2, 2),
        (1, 0): (2, 1, 2),
        (0, 1): (1, 3, 1),
        (1, 1): (2, 2, 1),
    }
    need(
        all(rho(word) == 23 + 6 * x + 8 * y for (x, y), word in blocks.items()),
        'the held saturation family keeps its actual block numerators',
    )
    for case in controls['saturation_family']:
        u, v = case['u'], case['v']
        need(u >= 2 and v >= 2 and gcd(u, v) == 1, 'coprime channel periods')
        word = tuple(
            e for j in range(u * v) for e in blocks[int(j % u == 0), int(j % v == 0)]
        )
        data = original_data(word)
        need(
            (data['K'], data['A'], data['period']) == (3 * u * v, 5 * u * v, 3 * u * v),
            'primitive family in the strict positive corridor',
        )
        cofactor_numerator = (32**u - 27**u) * (32**v - 27**v)
        need(cofactor_numerator % 5 == 0, 'integral complementary conductor')
        q_upper = cofactor_numerator // 5
        need(data['D'] % q_upper == 0, 'exact original conductor split')
        h = data['D'] // q_upper
        need(
            data['g'] == case['g_over_H'] * h,
            'the retained family gcd, without factoring the conductor',
        )
        need(
            all(
                23 * data['D'] <= 5 * data['rotated'][i] <= 37 * data['D']
                for i in range(0, data['K'], 3)
            )
            and all(10 * r <= 179 * data['D'] for r in data['rotated']),
            'exact contracting boundary and intermediate positive-state envelope',
        )
        for base in (2, 3):
            upper = 18 * (base - 1) * data['K'] * q_upper + 1
            need(
                (base - 1) * sum(data['rotated']) // data['g'] + 1 <= upper,
                'whole-gcd span proves the family distinct-value upper bound',
            )
        if 'binary_fiber_power' in case:
            need(
                2 ** data['K']
                > 2 ** case['binary_fiber_power'] * (18 * data['K'] * q_upper + 1),
                'certified large binary fiber, without enumerating its box',
            )
        if 'M_binary' in case:
            need(data['K'] == 18, 'only the stated 18-letter family box is enumerated')
            counts = {0: 1}
            for r in data['rotated']:
                extra = {value + r: count for value, count in counts.items()}
                for value, count in extra.items():
                    counts[value] = counts.get(value, 0) + count
            need(
                sum(counts.values()) == 2**18
                and len(counts) == case['M_binary']
                and max(counts.values()) == case['max_binary_fiber'],
                'complete small family binary census',
            )
    checker.check(
        'bounded digits: exact primitive positive family and large fiber bounds',
        True,
    )
    k = 512
    need(2048 * k**15 * 3**k < 4**k, 'binary eventual comparison endpoint')
    need(4096 * k**15 < 2**k, 'ternary eventual comparison endpoint')
    need(
        3**3 < 4**3 // 2
        and 497 * 513**15 < 512**16
        and 3 * 512 < 4 * 497
        and 512 < 2 * 497,
        'elementary endpoint and monotonicity bounds',
    )
    checker.check(
        'bounded digits: exact eventual endpoints, without source-proof verification',
        True,
    )
