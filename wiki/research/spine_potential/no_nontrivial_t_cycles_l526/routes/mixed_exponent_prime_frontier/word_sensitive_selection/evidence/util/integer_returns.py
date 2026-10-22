"""Exact finite checks of integer return defects and modular lifting.

The owning main.py is the entry point. This helper uses integer and Fraction
arithmetic only. It replays actual odd integer branches, checks the original
whole gcd and selected prime powers, and verifies complete finite congruence
classes. The 54038-cell envelope is the load-bearing finite remainder of the
qualified size bound. Other finite checks corroborate the displayed identities
and counterexamples; none establishes nonvanishing on unrestricted words.
"""

from __future__ import annotations

from collections.abc import Sequence
from fractions import Fraction
from itertools import combinations
from math import gcd
from typing import Any

from util.structural_selectors import (
    factors,
    least_period,
    need,
    orders,
    rho,
    valuation,
)

from tools import Checker


def replay(word: Sequence[int], start: int, sign: int) -> list[int]:
    """Replay literal integer steps, checking the full specified valuation."""
    need(sign in (-1, 1), 'unit forcing sign')
    need(start > 0 and start % 2 == 1, 'positive odd initial integer')
    path = [start]
    for exponent in word:
        value = 3 * path[-1] + sign
        need(exponent >= 1, 'positive branch exponent')
        need(valuation(value, 2) == exponent, 'exact integer branch valuation')
        path.append(value // 2**exponent)
        need(path[-1] > 0 and path[-1] % 2 == 1, 'positive odd endpoint')
    return path


def return_data(word: Sequence[int], sign: int = 1) -> dict[str, Any]:
    """Compute the least itinerary lift, independently replay it, and compare gcds."""
    k, a = len(word), sum(word)
    need(k > 0, 'nonempty word')
    x, y = 2**a, 3**k
    delta, numerator, modulus = x - y, rho(word), 2 * x
    need(delta != 0, 'nonzero conductor')
    d = abs(delta)
    r = (x - sign * numerator) * pow(y, -1, modulus) % modulus
    path = replay(word, r, sign)
    difference, remainder = divmod(r - path[-1], 2)
    need(remainder == 0, 'half-return is an integer')
    need(modulus * difference == delta * r - sign * numerator, 'return identity')
    original_gcd = gcd(d, numerator)
    need(gcd(d, difference) == original_gcd, 'every original gcd component retained')
    multiplier = -sign * pow(modulus, -1, d) % d if d > 1 else 0
    need((difference - multiplier * numerator) % d == 0, 'original quotient transfer')
    need(gcd(multiplier, d) == 1, 'unit multiplier, including the trivial quotient')
    return {
        'word': tuple(word),
        'sign': sign,
        'K': k,
        'A': a,
        'M': modulus,
        'delta': delta,
        'D': d,
        'rho': numerator,
        'g': original_gcd,
        'r': r,
        'end': path[-1],
        'path': path,
        'B': difference,
        'mu': multiplier,
    }


def lift(data: dict[str, Any], parameter: int) -> list[int]:
    """Replay a positive integer lift and compare every predicted state."""
    need(parameter >= 0, 'nonnegative lift parameter')
    path = replay(data['word'], data['r'] + data['M'] * parameter, data['sign'])
    prefix = 0
    for j, value in enumerate(path):
        expected = data['path'][j] + 3**j * 2 ** (data['A'] + 1 - prefix) * parameter
        need(value == expected, 'exact prefix lift, including the last endpoint')
        if j < data['K']:
            prefix += data['word'][j]
    need(
        path[0] - path[-1] == 2 * (data['B'] + data['delta'] * parameter),
        'integer endpoint defect of the lift',
    )
    return path


def closing_class(data: dict[str, Any], modulus: int) -> tuple[int, int] | None:
    """Return the full parameter class for a half-return divisible by modulus."""
    need(modulus >= 1, 'positive closure modulus')
    divisor = gcd(modulus, data['D'])
    feasible = data['B'] % divisor == 0
    need(feasible == (data['g'] % divisor == 0), 'original-gcd feasibility criterion')
    if not feasible:
        return None
    period = modulus // divisor
    residue = (
        -(data['B'] // divisor) * pow(data['delta'] // divisor, -1, period) % period
        if period > 1
        else 0
    )
    return residue, period


def size_remainder(expected: dict[str, Any]) -> None:
    """Exhaust the reduced cell domain, never individual words at large K."""
    threshold = expected['threshold']
    need(threshold == 512, 'stated analytic threshold')
    count, maximum, maximizing_cell = 0, Fraction(0), None
    for k in range(2, threshold):
        y = 3**k
        for a in range(k + 1, 2 * k):
            x = 2**a
            delta = x - y
            if delta <= 0:
                continue
            envelope = 3 ** (k - 1) + 2 ** (a - k + 1) * (3 ** (k - 1) - 2 ** (k - 1))
            need(envelope < 2 * x * delta, 'complete finite size remainder')
            ratio = Fraction(envelope, 2 * x * delta)
            if ratio > maximum:
                maximum, maximizing_cell = ratio, [k, a]
            count += 1
    need(count == expected['positive_cells'] == 54038, 'complete positive cell count')
    need(maximizing_cell == expected['max_cell'], 'exact maximal envelope cell')
    need(maximum == Fraction(*expected['max_ratio']), 'exact maximal envelope value')
    need(Fraction(512 * 512**14, 2**512) == Fraction(1, 2**377), 'tail endpoint')
    need(Fraction(512, 2 * (512 - 14)) == Fraction(128, 249) < 1, 'tail ratio')


def run(
    checker: Checker, controls: dict[str, Any], carry_controls: dict[str, Any]
) -> None:
    """Run every declared return, valuation, finite-remainder and lift check."""
    originals = {case['name']: case for case in carry_controls['cases']}
    positive_sign_data: dict[str, dict[str, Any]] = {}
    all_data = []
    rotations = 0
    for case in controls['cases']:
        original = originals[case['source_case']]
        word = tuple(original['word'])
        data = return_data(word, case['sign'])
        all_data.append(data)
        if case['sign'] == 1:
            positive_sign_data[case['source_case']] = data
        need(data['g'] == original['g'], 'original gcd witness')
        for key in ('r', 'end', 'B', 'mu'):
            need(data[key] == case[key], f'exact return witness {key}')
        if 'path' in case:
            need(data['path'] == case['path'], 'entire attained-twin path')
        p = case['p']
        actual_values = [valuation(data[key], p) for key in ('D', 'rho', 'B', 'mu')]
        expected_values = [
            float('inf') if value is None else value for value in case['valuations']
        ]
        need(
            actual_values == expected_values, 'exact conductor and numerator valuations'
        )
        e, s = actual_values[0], actual_values[2]
        if s < e:
            selected = p ** (int(s) + 1)
            need(selected == case['selected'], 'selected original prime power')
            need(
                data['D'] % selected == 0 and data['rho'] % selected != 0,
                'actual omission',
            )
            need(
                data['B'] != 0 and data['g'] <= abs(data['B']),
                'nonzero whole-gcd bound',
            )
        else:
            need(case['selected'] is None, 'no selection from saturation or zero')
        for power, expected_orders in case['orders']:
            need(
                orders(p, power, [2, 3, data['mu']]) == expected_orders,
                'minimal unit orders',
            )
        truncated = min(actual_values[1], e)
        attained = []
        for t in range(p):
            value = valuation(data['B'] + data['delta'] * t, p)
            need(min(value, e) == truncated, 'lift cannot change deficient valuation')
            attained.append(value)
        need(
            min(attained) == truncated,
            'saturated lifts can attain the conductor valuation',
        )
        for shift in range(len(word)):
            rotated = return_data(word[shift:] + word[:shift], case['sign'])
            need(rotated['g'] == data['g'], 'rotation keeps every original component')
            if case['sign'] == 1 and data['delta'] > 0:
                need(
                    0 < rotated['rho'] < rotated['M'] * rotated['delta'],
                    'size at every rotation',
                )
                need(abs(rotated['B']) < rotated['D'], 'return size at every rotation')
            rotations += 1
    checker.check(
        'integer return: exact same-cell, original-component and sign controls',
        len(all_data) == 6,
    )
    checker.check(
        'integer return: selected and full-power orders, invariant lift valuations',
        rotations == 129,
    )

    for name in ('negative_defect', 'coprime_negative_defect'):
        case = controls[name]
        negative = return_data(case['word'])
        need(
            least_period(case['word']) == len(case['word']),
            'primitive negative-defect word',
        )
        need(
            negative['path'] == case['path'],
            'every branch of the negative-defect control',
        )
        need(
            all(negative[key] == case[key] for key in ('rho', 'delta', 'B')),
            'negative-defect arithmetic',
        )
        need(
            negative['end'] > negative['r'] and negative['g'] == 1,
            'actual positive growth',
        )
        need(
            len(set(negative['path'])) == len(negative['path']),
            'distinct states in the negative control',
        )
        if name == 'coprime_negative_defect':
            need(all(value % 3 for value in negative['path']), 'every state prime to 3')
        shortcut, coefficient, count = negative['r'], Fraction(1), 0
        while coefficient >= 1:
            odd = shortcut % 2
            coefficient *= Fraction(3 if odd else 1, 2)
            shortcut = (3 * shortcut + 1) // 2 if odd else shortcut // 2
            count += 1
            need(count <= negative['A'], 'first dip occurs in the stated prefix')
        need(
            count == case['first_shortcut_dip'] == 2 and shortcut < negative['r'],
            'not a first-dip counterexample',
        )
    checker.check(
        'integer return: positive conductor does not force a positive defect', True
    )

    size_remainder(controls['envelope'])
    checker.check(
        'integer return: complete 54038-cell envelope and analytic tail arithmetic',
        True,
    )

    words_checked = 0
    for k in range(2, 6):
        for a in range(k, 2 * k + 1):
            for cuts in combinations(range(1, a), k - 1):
                ends = (0, *cuts, a)
                word = tuple(ends[i + 1] - ends[i] for i in range(k))
                for sign in (-1, 1):
                    data = return_data(word, sign)
                    lift(data, 1)
                    if sign == 1 and data['delta'] > 0 and a < 2 * k:
                        need(
                            abs(data['B']) < data['D'], 'positive-corridor finite size'
                        )
                    words_checked += 1
    trivial = return_data((2,))
    need(
        trivial['r'] == trivial['end'] == 1 and trivial['B'] == 0,
        'trivial positive zero retained',
    )
    checker.check(
        'integer return: both signs on all 348 small compositions and the trivial zero',
        words_checked == 696,
    )

    for case in controls['crt_cases']:
        data = positive_sign_data[case['source_case']]
        need(
            (closing_class(data, case['m']) is not None) == case['solvable'],
            'selected-power closure control',
        )
    congruences = 0
    for data in all_data:
        for modulus in range(1, 65):
            solution = closing_class(data, modulus)
            expected = [
                t
                for t in range(modulus)
                if (data['B'] + data['delta'] * t) % modulus == 0
            ]
            obtained = (
                []
                if solution is None
                else list(range(solution[0], modulus, solution[1]))
            )
            need(obtained == expected, 'complete parameter congruence class')
            if solution is not None:
                t = solution[0] + 1000 * solution[1]
                if (data['r'] + data['M'] * t) % 3 == 0:
                    t += solution[1]
                path = lift(data, t)
                need(all(value % 3 for value in path), 'modular control prime to 3')
                need(min(path) > 1000, 'all actual states exceed the test cutoff')
                need(
                    (path[0] - path[-1]) % (2 * modulus) == 0,
                    'actual modular endpoint matching',
                )
                need(
                    path[0] != path[-1],
                    'large modular control is not a closed integer cycle',
                )
            congruences += 1
    checker.check(
        'integer return: complete CRT classes and complementary powers',
        congruences == 384,
    )

    family_count = 0
    for modulus in controls['fixed_moduli']:
        reduced = modulus
        for prime in (2, 3):
            while reduced % prime == 0:
                reduced //= prime
        totient = reduced
        for prime in factors(reduced):
            totient = totient // prime * (prime - 1)
        k = totient if totient >= 3 else 3 * totient
        word = (1,) + (2,) * (k - 1)
        data = return_data(word)
        need(least_period(word) == k and data['delta'] > 0, 'primitive positive family')
        need(
            pow(2, k, reduced) == pow(3, k, reduced) == 1 % reduced,
            'common modular period',
        )
        need(data['rho'] == data['delta'] + 2 * 3 ** (k - 1), 'family numerator')
        need(
            data['g'] == gcd(modulus, data['D']) == 1,
            'fixed modulus misses the conductor',
        )
        need(data['r'] == (2 * 4**k + 1) // 3, 'family least lift')
        need(data['end'] == 1 + 4 * 3 ** (k - 1), 'family last endpoint')
        need(3 * data['B'] == 2 * data['delta'] - 1, 'family return defect')
        solution = closing_class(data, modulus)
        need(solution is not None, 'family modular lift exists')
        if solution is None:
            raise ValueError('unreachable missing family solution')
        parameter = solution[0] + 1000 * solution[1]
        if (data['r'] + data['M'] * parameter) % 3 == 0:
            parameter += solution[1]
        path = lift(data, parameter)
        need(all(value % 3 for value in path), 'fixed-modulus states prime to 3')
        need(len(set(path)) == len(path), 'all fixed-modulus states distinct')
        need(
            min(path) > 1000 and path[0] != path[-1], 'positive nonclosing integer path'
        )
        need((path[0] - path[-1]) % (2 * modulus) == 0, 'fixed-modulus closure')
        family_count += 1
    checker.check(
        'integer return: exact fixed-modulus family instances', family_count == 7
    )
