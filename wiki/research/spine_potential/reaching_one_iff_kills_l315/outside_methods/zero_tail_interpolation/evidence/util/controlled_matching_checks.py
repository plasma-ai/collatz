"""Replay two complete integer spaces and a two-place changed-carrier model.

Every value is an integer or Fraction. The two natural controls reconstruct
their coefficients from the actual shortcut map. Integer kernel completeness
uses explicit unit determinants; joint images use explicit generators.
The modified model is checked for sixteen blocks, with a proved geometric
majorant bounding its infinite real tail. Finite replay is not the warrant
for its infinite H1 property, and the model is not a Collatz orbit.
"""

from __future__ import annotations

import json
from fractions import Fraction
from math import gcd
from pathlib import Path

from util.companion_checks import (
    evaluation,
    exact_determinant,
    multiply,
    require,
    v2,
    v3,
    zero_coefficients,
)

from tools import Checker


def pair_values(pair: list[list[int]], degree: int, a: int) -> dict[str, int]:
    """Evaluate both places and retain complete evaluated content."""
    p, q = pair
    av, bv = evaluation(p, degree), evaluation(q, degree)
    return {
        'A': av,
        'B': bv,
        'S': av + a * bv,
        'trace': 2 * sum(p) + sum(q),
        'content': gcd(av, bv),
    }


def check_contact(pair: list[list[int]], c: list[int], d: int, m: int) -> list[int]:
    """Check the whole formal contact, including degrees above P."""
    p, q = pair
    require(len(p) == len(q) == d + 1 < m + 1, 'controlled pair degrees')
    require(any(q), 'nonzero controlled denominator')
    residual = multiply(q, c)
    for k, value in enumerate(p):
        residual[k] -= value
    require(not any(residual[:m]), 'controlled full formal contact')
    return residual


def check_conditioning(pair: list[list[int]], c: list[int], a: int, m: int) -> None:
    """Check both finite sums and the real inequality on a literal prefix."""
    d, q = len(pair[1]) - 1, Fraction(2, 3)
    values = pair_values(pair, d, a)
    partial = [Fraction(a)]
    zeros = [0]
    for k, value in enumerate(c[:m]):
        partial.append(partial[-1] + value * q**k)
        zeros.append(zeros[-1] + int(value != 0))
    r = [3 ** zeros[s] * q**s for s in range(m + 1)]
    weights = [value * q**j for j, value in enumerate(pair[1])]
    norm = sum(abs(value) for value in weights)
    require(norm > 0, 'positive controlled polynomial norm')
    require(
        Fraction(values['S'], 3**d)
        == sum(weight * partial[m - j] for j, weight in enumerate(weights)),
        'finite target evaluation identity',
    )
    require(
        values['trace']
        == sum(pair[1][j] * 3 ** zeros[m - j] for j in range(d + 1))
        == q ** (-m) * sum(weight * r[m - j] for j, weight in enumerate(weights)),
        'literal finite ternary trace',
    )
    theta = abs(sum(weights)) / norm
    eta = 1 - partial[m - d] / partial[m]
    kappa = Fraction(3 ** (m - d), 2**m)
    bound = (
        eta
        + kappa * max(r[m - d : m + 1]) / partial[m]
        + Fraction(abs(values['S'] - values['trace']), 3**d) / (partial[m] * norm)
    )
    require(theta <= bound, 'finite bounded-defect conditioning inequality')

    x = a - 1
    endpoints = [x]
    for _ in range(m):
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        endpoints.append(x)
    require(
        all(partial[s] == r[s] * (endpoints[s] + 1) for s in range(m + 1)),
        'same-natural-orbit partial values',
    )
    require(
        max(r[m - d : m + 1]) / partial[m]
        <= Fraction(1, min(x + 1 for x in endpoints[m - d : m + 1])),
        'same-natural-orbit conditioning bound',
    )


def check_natural_space(item: dict) -> None:
    """Verify the whole integer module and its two-dimensional exact image."""
    n, d, m = item['seed'], item['degree'], item['contact']
    c = zero_coefficients({'family': 'natural', 'seed': n}, m)
    require(c == item['coefficients'], 'actual natural coefficient prefix')
    rows = []
    for k in range(d + 1, m):
        row = [c[k - j] if 0 <= k - j < m else 0 for j in range(d + 1)]
        content = gcd(*row)
        require(content > 0, 'nonzero integer kernel constraint')
        rows.append([value // content for value in row])
    require(rows == item['constraint_rows'], 'primitive constraint rows')

    basis = item['basis']
    free = item['free_columns']
    fixed = [j for j in range(d + 1) if j not in free]
    require(len(basis) == len(free) and len(rows) == len(fixed), 'kernel dimensions')
    require(
        abs(exact_determinant([[row[j] for j in fixed] for row in rows])) == 1,
        'integer-solvable pivot constraints',
    )
    require(
        abs(exact_determinant([[pair[1][j] for j in free] for pair in basis])) == 1,
        'basis covers every integer free coordinate',
    )
    values = []
    for pair in basis:
        check_contact(pair, c, d, m)
        check_conditioning(pair, c, n + 1, m)
        values.append(pair_values(pair, d, n + 1))
    sigma, gamma = item['joint_steps']
    require(
        all(value['S'] % sigma == value['trace'] % gamma == 0 for value in values),
        'joint image inclusion',
    )
    for coefficients, target in zip(
        item['joint_generators'], ((sigma, 0), (0, gamma)), strict=True
    ):
        require(
            tuple(
                sum(
                    coefficient * value[key]
                    for coefficient, value in zip(coefficients, values, strict=True)
                )
                for key in ('S', 'trace')
            )
            == target,
            'explicit generators of the complete joint image',
        )
    index = gcd(*(value['S'] - value['trace'] for value in values))
    require(index == item['defect_index'] == gcd(sigma, gamma), 'exact defect index')

    witness = item['witness']
    coordinates = item['witness_coordinates']
    require(
        witness
        == [
            [
                sum(
                    weight * pair[component][j]
                    for weight, pair in zip(coordinates, basis, strict=True)
                )
                for j in range(d + 1)
            ]
            for component in range(2)
        ],
        'minimal-defect witness belongs to full integer kernel',
    )
    check_contact(witness, c, d, m)
    check_conditioning(witness, c, n + 1, m)
    result = pair_values(witness, d, n + 1)
    require(result == item['witness_values'], 'retained natural evaluations')
    require(result['S'] - result['trace'] == index, 'minimal positive defect')
    require(result['S'] % 2**m == 0, 'natural binary divisibility')
    require(v3(result['trace']) > v3(index), 'strict ternary nonvanishing test')
    require(v3(result['S']) == v3(index), 'exact ternary target valuation')
    g = result['content']
    require(gcd(result['A'] // g, result['B'] // g) == 1, 'full primitive reduction')
    require(abs(result['S'] // g) >= 2 ** max(0, m - v2(g)), 'primitive integer floor')
    if n == 72:
        require(index == g == 9 and result['S'] // g == -32, 'nine-content control')
    else:
        require(n == 3 and index == g == 1, 'unit-defect control')
        residue = pow(sigma, -1, gamma)
        least = min(residue, gamma - residue)
        require(least * sigma == abs(result['S']) == 512, 'optimal raw target size')


def check_carrier(item: dict, checks: Checker) -> None:
    """Replay the specified changed zero operation and its exact invariants."""
    a, core, count = item['initial_depth'], item['initial_core'], item['block_count']
    require((a, core, count) == (5, 1, 16), 'two-place model parameters')
    rows = item['rows']
    require(len(rows) == count, 'two-place block coverage')
    beta_previous = 0
    position = a
    c = [0] * (rows[-1]['k'] + 1)
    beta_values = [0]
    partial_one = 0
    for j, row in enumerate(rows):
        d = a + j
        beta, alpha = row['beta'], row['alpha']
        require(
            (row['j'], row['d'], row['k'], row['core']) == (j, d, position, core),
            'explicit block depth, position and odd core',
        )
        require(position == a + (a + 2) * j + j * (j - 1) // 2, 'zero positions')
        modulus = 2 ** (d + 3)
        require(beta >= 0 and beta % 6 == 0, 'nonnegative six-divisible beta')
        require(alpha == 1 + 3 * beta - beta_previous, 'telescoping carrier')
        tail_value = -Fraction(1, 2) - beta_previous
        next_tail_value = -Fraction(1, 2) - beta
        require(tail_value == alpha + 3 * next_tail_value, 'shifted ternary targets')
        require(
            (tail_value == -Fraction(1, 2)) == (j == 0),
            'the fixed ternary target is initial, not cofinal',
        )
        require(0 < alpha < 9 * modulus and alpha % 6 == 1, 'carrier unit and bound')
        numerator = 3**d * core + alpha
        require(numerator % modulus == modulus // 2, 'exact next-depth congruence')
        require(
            alpha - 9 * modulus <= 0, 'least admissible beta in its congruence class'
        )
        next_core = numerator // 2 ** (d + 2)
        require(
            next_core == row['next_core'] > 0 and next_core % 2 == 1, 'next odd core'
        )
        require(Fraction(next_core, core) > Fraction(243, 128), 'uniform core growth')
        c[position] = 3**j * alpha
        require(v2(c[position]) == 0 and v3(c[position]) == j, 'coefficient valuations')
        partial_one += c[position]
        require(
            1 + 2 * partial_one == 3 ** (j + 1) * (1 + 2 * beta),
            'exact ternary prefix with its unit',
        )
        require(v3(1 + 2 * partial_one) == j + 1, 'exact ternary prefix valuation')
        beta_values.append(beta)

        start = position - d
        score = 3 * d - 2 * start
        next_score = 3 * (d + 1) - 2 * (position + 1)
        require(next_score - score == 1 - 2 * d < 0, 'decreasing block maximum')
        for h in range(d + 1):
            require(
                (score - 5 * h >= next_score) == (5 * h <= 2 * d - 1),
                'pd classification against the proved future block maximum',
            )
        beta_previous, core = beta, next_core
        position += d + 2

    y, ones, zeros, g = 2**a, 0, 0, 0
    q = Fraction(2, 3)
    partial = Fraction(0)
    for t in range(len(c) + 1):
        r = Fraction(2**t, 3**ones)
        require(32 + partial == r * y, 'positive integral binary normalization')
        require(
            v2((32 + partial).numerator) == t + v2(y), 'exact binary prefix contact'
        )
        if t == len(c):
            break
        if c[t]:
            require(y % 2 == 1, 'zero occurs at odd y and even x')
            alpha = c[t] // 3**zeros
            y = (y + alpha) // 2
            zeros += 1
        else:
            require(y % 2 == 0, 'one occurs at even y and odd x')
            y = 3 * y // 2
            ones += 1
        numerator = 3 * g + c[t] + (32 if t == 0 else 0)
        require(numerator > 0 and numerator % 2 == 0, 'positive integral quotient')
        g = numerator // 2
        require(g == Fraction(3) ** (zeros - 1) * y, 'quotient-state identity')
        require(v2(g) == v2(y), 'exact quotient depth')
        partial += c[t] * q**t
    require(len(c) == 216 and c[5] == 397, 'fixed replay size and first changed unit')
    checks.check('two-place changed carrier: 16 exact positive integral blocks', True)

    majorant = 72 * 2**a * q**a
    ratio = 6 * q ** (a + 2)
    require(0 < ratio < 1, 'summable infinite real majorant')
    for row in rows:
        j = row['j']
        require(
            c[row['k']] * q ** row['k'] < majorant * ratio**j * q ** (j * (j - 1) // 2),
            'coefficientwise real majorant',
        )
    tail = (
        majorant
        * ratio**count
        * q ** (count * (count - 1) // 2)
        / (1 - ratio * q**count)
    )
    low, high = item['real_interval']
    require(
        (low, high) == (92, 93) and low < partial < partial + tail < high,
        'infinite real value in retained exact interval',
    )
    require(c[5] * q**5 == Fraction(12704, 243), 'first real term')
    checks.check(
        'two-place changed carrier: exact real interval with infinite tail', True
    )

    zero_counts = [0]
    for value in c:
        zero_counts.append(zero_counts[-1] + int(value != 0))
    require(len(item['pairs']) == 2, 'modified-model polynomial coverage')
    for pair in item['pairs']:
        d, m = pair['degree'], pair['contact']
        p, denominator = pair['polynomials']
        residual = check_contact([p, denominator], c, d, m)
        require(residual[m] % 2 == 1, 'odd first formal error in modified model')
        result = pair_values([p, denominator], d, 32)
        require(result == pair['values'], 'modified-model exact evaluations')
        trace = sum(
            value * 3 ** zero_counts[m - j] * (1 + 2 * beta_values[zero_counts[m - j]])
            for j, value in enumerate(denominator)
        )
        require(trace == result['trace'], 'modified finite trace with complete units')
        floor = zero_counts[m - d]
        require(trace % 3**floor == 0, 'preserved ternary divisibility floor')
        require(v2(result['S']) == m, 'exact raw binary value from first error')
        content = result['content']
        exponent = m - v2(content)
        height = max(abs(result['A']), abs(result['B'])) // content
        require(
            2**exponent <= abs(result['S'] // content) <= 33 * height,
            'nonzero primitive height floor after full content',
        )
        if m == 14:
            literal_trace = sum(
                value * 3 ** zero_counts[m - j] for j, value in enumerate(denominator)
            )
            require(
                (literal_trace, trace, floor, content, exponent) == (3, 795, 1, 4, 12),
                'literal finite trace differs and binary content is charged',
            )
    checks.check(
        'two-place changed carrier: exact-error rows and complete content', True
    )


def check_prefix_transport(inputs: dict, checks: Checker) -> None:
    """Lift local pairs using actual prefixes and strip every common factor."""
    asset_dir = Path(__file__).parents[1] / 'assets'
    companions = json.loads((asset_dir / 'companion_pairs.json').read_text())[
        'witnesses'
    ]
    controls = {item['seed']: item for item in inputs['natural_controls']}
    cases = inputs['prefix_transports']
    require(len(cases) == 3, 'prefix transport coverage')
    for case in cases:
        seed, time = case['seed'], case['time']
        x = seed
        for _ in range(time):
            x = (3 * x + 1) // 2 if x % 2 else x // 2
        require(x == case['local_seed'], 'actual local seed after prefix')
        if case['source'] == 'defect':
            local = controls[x]
            d, m = local['degree'], local['contact']
            pair = local['witness']
        else:
            require(case['source'] == 'companion', 'declared local pair source')
            local = next(item for item in companions if item.get('seed') == x)
            d, m = local['order'], 2 * local['order'] - 1
            pair = [
                polynomial + [0] * (d + 1 - len(polynomial))
                for polynomial in local['polynomials'][1]
            ]
        local_c = zero_coefficients({'family': 'natural', 'seed': x}, m)
        check_contact(pair, local_c, d, m)
        before = pair_values(pair, d, x + 1)

        degree, contact = time + d, time + m
        c = zero_coefficients({'family': 'natural', 'seed': seed}, contact)
        prefix = c[:time]
        zeros = sum(value != 0 for value in prefix)
        ones = time - zeros
        p = [*multiply(prefix, pair[1]), 0]
        require(len(p) == degree + 1, 'transported numerator length')
        for j, value in enumerate(pair[0]):
            p[time + j] += 3**zeros * value
        q = pair[1] + [0] * time
        check_contact([p, q], c, degree, contact)
        after = pair_values([p, q], degree, seed + 1)
        require(after == case['values'], 'retained transported evaluations')
        require(after['S'] == 2**time * 3**zeros * before['S'], 'target transport')
        require(after['trace'] == 3**zeros * before['trace'], 'literal trace transport')
        require(
            after['A']
            == 3**zeros * (2**time * before['S'] - (seed + 1) * 3**ones * before['B'])
            and after['B'] == 3**zeros * 3**ones * before['B'],
            'both transported evaluated coordinates',
        )
        require(
            after['content']
            == 3**zeros * gcd(2**time * before['S'], 3**ones * before['B']),
            'complete prefix transport content',
        )
        require(
            (after['S'] - after['trace']) // 3**zeros
            == (2**time - 1) * before['S'] + before['S'] - before['trace'],
            'inhomogeneous defect changes under transport',
        )
        if seed == 6:
            require(
                (after['content'], after['S'] // 3, after['trace'] // 3)
                == (3, -1024, -513),
                'unit defect becomes minus 511 after primitive transport',
            )
    checks.check(
        'literal cofinal-tail transport: full content and changed defect', True
    )


def check_controlled_matching(checks: Checker) -> None:
    """Run two integer controls, three model checks, and prefix transport."""
    asset = Path(__file__).parents[1] / 'assets' / 'controlled_matching.json'
    inputs = json.loads(asset.read_text())
    controls = inputs['natural_controls']
    require([item['seed'] for item in controls] == [72, 3], 'natural-space coverage')
    for item in controls:
        check_natural_space(item)
        checks.check(
            f'natural {item["seed"]}: complete integer defect image and conditioning',
            True,
        )
    check_carrier(inputs['two_place_carrier'], checks)
    check_prefix_transport(inputs, checks)
