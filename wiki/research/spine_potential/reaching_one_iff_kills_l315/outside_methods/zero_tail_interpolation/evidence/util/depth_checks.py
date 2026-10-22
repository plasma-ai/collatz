"""Exact finite checks for depth panels and the affine quotient control.

Reconstruct actual orbit states, complete terminating pd certificates, two
row-content controls, five explicit common-depth lifts, and 38 coefficients
of the specified infinite ramp. Integer and Fraction arithmetic only; no
search or cached successful output is consumed. The universal identities,
the infinite lift family and the ramp's infinite-support argument have
written proofs. These tests establish no natural H1 realization or bound.
"""

from __future__ import annotations

import json
from fractions import Fraction
from itertools import pairwise
from math import gcd
from pathlib import Path

from util.companion_checks import exact_determinant, require, v2, v3

from tools import Checker


def step(x: int) -> int:
    """Apply one shortcut Collatz step to a positive natural integer."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def row_data(seed: int, length: int) -> tuple[list[int], list[int]]:
    """Construct s and c directly from the orbit and zero counts."""
    require(seed > 0, 'positive panel seed')
    x, zeros = seed, 0
    values = [seed + 1]
    coefficients = []
    for _ in range(length):
        bit = x % 2
        coefficients.append(0 if bit else 3**zeros)
        zeros += 1 - bit
        x = step(x)
        values.append(3**zeros * (x + 1))
    require(all(value % 3 == 0 for value in values[1:]), 'integral quotient rows')
    for k, coefficient in enumerate(coefficients):
        require(
            2 * values[k + 1] - 3 * values[k] == 3 * coefficient,
            'quotient recurrence from actual orbit',
        )
    return values, coefficients


def residual(coefficients: list[list[int]], depths: list[int]) -> list[list[int]]:
    """Evaluate the finite positive forcing sums, including their boundaries."""
    return [
        [
            sum(
                c[k] * 2 ** (k - depth) * 3 ** (target - k)
                for k in range(depth, target + 1)
            )
            if target >= depth
            else 0
            for target in depths
        ]
        for c, depth in zip(coefficients, depths, strict=True)
    ]


def interpolation_coefficients(rows: list[list[int]], depths: list[int]) -> list[int]:
    """Solve the unit upper triangular row system with integer arithmetic."""
    result: list[int] = []
    for j, depth in enumerate(depths):
        value = 3 ** (depth - depths[0]) - sum(result[i] * rows[i][j] for i in range(j))
        require(value % 2**j == 0, 'coefficient binary content')
        require(j == 0 or value % 3 == 0, 'coefficient ternary content')
        result.append(value)
    return result


def panel(states: list[int]) -> dict:
    """Check both determinant constructions against direct integer matrices."""
    depths = [v2(x + 1) for x in states]
    require(all(a < b for a, b in pairwise(depths)), 'strictly increasing depths')
    r = len(states)
    endpoints = [depth + 1 for depth in depths]
    data = [row_data(x, endpoints[-1]) for x in states]
    values = [item[0] for item in data]
    coefficients = [item[1] for item in data]
    cores = [(x + 1) // 2**depth for x, depth in zip(states, depths, strict=True)]
    rows = residual(coefficients, depths)
    for i in range(r):
        require(rows[i][i] == 1 and not any(rows[i][:i]), 'unit triangular residual')
        for j, endpoint in enumerate(endpoints):
            require(
                2**endpoint * values[i][endpoint] - 3**endpoint * (states[i] + 1)
                == 3 * 2 ** depths[i] * rows[i][j],
                'residual agrees with orbit evaluation',
            )
    augmented = [[1] + [3**endpoint for endpoint in endpoints]] + [
        [x + 1] + [2**endpoint * row[endpoint] for endpoint in endpoints]
        for x, row in zip(states, values, strict=True)
    ]
    raw = exact_determinant(augmented)
    require(raw == 3**r * 2 ** sum(depths), 'reference determinant identity')
    require(v2(raw) == sum(depths) and v3(raw) == r, 'full reference content')
    primitive = [augmented[0]]
    ternary_rows = 0
    for i, row in enumerate(augmented[1:]):
        common = gcd(*row)
        require(
            common == 2 ** depths[i] * gcd(cores[i], 3), 'exact primitive row content'
        )
        primitive.append([value // common for value in row])
        ternary_rows += int(cores[i] % 3 == 0)
    require(
        exact_determinant(primitive) == 3 ** (r - ternary_rows),
        'primitive reference determinant saturates',
    )
    cs = interpolation_coefficients(rows, depths)
    weighted = sum(c * u for c, u in zip(cs, cores, strict=True))
    matrix = [[row[endpoint] // 3 for endpoint in endpoints] for row in values]
    value = exact_determinant(matrix)
    require(2**r * value == 1 + 3 ** depths[0] * weighted, 'core determinant identity')
    require(weighted % 2 == 1, 'weighted core is odd')
    if depths[0] >= 1:
        require(value != 0 and v3(value) == 0, 'ternary nonvanishing')
        require(2**r * abs(value) >= 3 ** depths[0] - 1, 'integer norm lower bound')
        require(
            v2(value) == v2(1 + 3 ** depths[0] * weighted) - r,
            'exact residual binary content',
        )
    return {
        'depths': depths,
        'cores': cores,
        'residual': rows,
        'coefficients': cs,
        'weighted_core': weighted,
        'determinant': value,
    }


def terminating_pd(seed: int, times: list[int]) -> list[int]:
    """Certify the entire future using an observed entry into the 1,2 cycle."""
    orbit = [seed]
    while orbit[-1] != 1 and len(orbit) <= 2000:
        orbit.append(step(orbit[-1]))
    require(orbit[-1] == 1, 'retained control reaches the known cycle')
    require(step(1) == 2 and step(2) == 1, 'literal terminal cycle')
    require(max(times) < len(orbit), 'selected times lie in the certified trajectory')
    # The maximum score on the infinite cycle tail is attained at its first 1.
    future = 3 - 2 * (len(orbit) - 1)
    pd = set()
    for t in range(len(orbit) - 1, -1, -1):
        score = 3 * v2(orbit[t] + 1) - 2 * t
        if score >= future:
            pd.add(t)
        future = max(future, score)
    require(all(t in pd for t in times), 'whole-future pd certificate')
    return [orbit[t] for t in times]


def check_affine_lifts(checks: Checker, witnesses: list[dict]) -> None:
    """Check fixed-prefix geometric convergence against increasing actual values."""
    asset = Path(__file__).resolve().parents[1] / 'assets' / 'companion_pairs.json'
    pairs = json.loads(asset.read_text())['witnesses']
    pair = next(item for item in pairs if item.get('seed') == 72)
    a, b = pair['primitive_rows'][1]
    require([a, b] == [1967, -23] and pair['order'] == 3, 'fixed companion row')
    base_s, base_c = row_data(72, 6)
    base_g = [value // 3 for value in base_s[1:]]
    for witness in witnesses:
        lift, seed = witness['lift'], witness['seed']
        require(seed == 72 + 64 * lift, 'affine seed lift')
        s, c = row_data(seed, 6)
        g = [value // 3 for value in s[1:]]
        require(c == base_c == [1, 3, 9, 0, 27, 0], 'unchanged full auxiliary prefix')
        require(
            all(g[k] - base_g[k] == lift * 2 ** (5 - k) * 3**k for k in range(6)),
            'affine geometric quotient component',
        )
        error = max(Fraction(g[k], g[k - 1]) - Fraction(3, 2) for k in range(1, 6))
        target_value = a + (seed + 1) * b
        require(target_value % 32 == 0, 'companion target divisibility')
        value = target_value // 32
        require(v2(target_value) == 5, 'lift preserves exact companion contact')
        require(
            error == Fraction(*witness['error']) == Fraction(1, 10 + 8 * lift),
            'exact near-geometric error',
        )
        require(
            value == witness['companion_value'] == 9 - 46 * lift, 'affine exact value'
        )
    checks.check(
        'affine quotient controls', True, 'four actual prefixes; no H1 assertion'
    )


def check_depth_panels(checks: Checker) -> None:
    """Run the retained depth-panel controls and the exact coefficient prefix."""
    asset = Path(__file__).resolve().parents[1] / 'assets' / 'depth_panels.json'
    data = json.loads(asset.read_text())
    require(
        len(data['affine_lifts']) == 4 and len(data['orbit_panels']) == 4,
        'declared affine and orbit coverage',
    )
    check_affine_lifts(checks, data['affine_lifts'])
    for witness in data['orbit_panels']:
        states = terminating_pd(witness['seed'], witness['times'])
        require(states == witness['states'], 'retained same-orbit states')
        result = panel(states)
        for field in ('depths', 'coefficients', 'weighted_core', 'determinant'):
            require(result[field] == witness[field], f'orbit panel {field}')
        times = witness['times']
        depths = result['depths']
        length = max(times) + max(depths) + 1
        global_s, global_c = row_data(witness['seed'], length)
        global_g = [value // 3 for value in global_s[1:]]
        zero_counts = [0]
        for coefficient in global_c:
            zero_counts.append(zero_counts[-1] + int(coefficient != 0))
        minor = [[global_g[t + depth] for depth in depths] for t in times]
        ternary_content = sum(zero_counts[t] for t in times)
        require(
            exact_determinant(minor) == 3**ternary_content * result['determinant'],
            'sparse common-orbit quotient minor',
        )
        if depths[0] >= 1:
            require(
                v3(exact_determinant(minor)) == ternary_content,
                'exact common-orbit ternary content',
            )
        for state, t in zip(states, times, strict=True):
            local_s, local_c = row_data(state, max(depths) + 1)
            scale = 3 ** zero_counts[t]
            require(
                all(
                    scale * value == global_c[t + k] for k, value in enumerate(local_c)
                ),
                'common-orbit zero-coefficient shift',
            )
            require(
                all(scale * local_s[d + 1] // 3 == global_g[t + d] for d in depths),
                'common-orbit quotient-coefficient shift',
            )
        if witness['seed'] == 523:
            require(result['residual'] == [[1, 21], [0, 1]], 'sharp residual witness')
            require(
                4 * abs(result['determinant']) == 3 ** result['depths'][0] - 1,
                'same-orbit sharp norm',
            )
    checks.check(
        'same-orbit depth panels', True, 'four complete pd certificates, including d=0'
    )
    require(len(data['independent_content_panels']) == 2, 'declared content coverage')
    for witness in data['independent_content_panels']:
        result = panel(witness['states'])
        for field in ('depths', 'coefficients', 'weighted_core', 'determinant'):
            require(result[field] == witness[field], f'content panel {field}')
    checks.check(
        'primitive panel contents', True, 'two controls with ternary core factors'
    )
    cutoff = data['pd_cutoff']
    require(
        cutoff == 128 and 32**cutoff > 393**3 * 27**cutoff, 'exact infinite-tail cutoff'
    )
    require(data['depth_lifts'] == [0, 4, 128, 132, 256], 'declared lift coverage')
    for lift in data['depth_lifts']:
        require(lift % 4 == 0, 'depth lift parameter')
        states = [131 * 2 ** (lift + 2) - 1, 11 * 2 ** (lift + 4) - 1]
        result = panel(states)
        require(result['residual'] == [[1, 21], [0, 1]], 'depth lift residual')
        require(
            result['coefficients'] == [1, -12] and result['weighted_core'] == -1,
            'depth lift retains weighted core',
        )
        value = result['determinant']
        require(
            value == (1 - 3 ** (lift + 2)) // 4 and v2(value) == 1,
            'sharp lift and exact binary content',
        )
        require(abs(value) // 2 == (3 ** (lift + 2) - 1) // 8, 'primitive lift value')
        if lift >= cutoff:
            for state, depth, core in zip(
                states, result['depths'], result['cores'], strict=True
            ):
                require(
                    depth >= cutoff and 32**cutoff > core**3 * 27**cutoff,
                    'proved tail bound after the finite odd run',
                )
                x = state
                for k in range(cutoff):
                    require(v2(x + 1) == depth - k, 'certified initial odd run')
                    require(3 * v2(x + 1) - 2 * k <= 3 * depth, 'initial pd scores')
                    x = step(x)
    checks.check(
        'sharp depth lifts',
        True,
        'five exact lifts; three pairs have pd tail certificates',
    )
    count = data['ramp_orders']
    require(count == 38, 'declared ramp coefficient coverage')
    depths = list(range(5, 5 + count))
    word: list[int] = []
    starts = []
    for depth in depths + list(range(depths[-1] + 1, depths[-1] + 4)):
        starts.append(len(word))
        word.extend([1] * depth + [0])
    coefficients = []
    for start in starts[:count]:
        zeros, row = 0, []
        for bit in word[start : start + depths[-1] + 1]:
            row.append(0 if bit else 3**zeros)
            zeros += 1 - bit
        require(len(row) == depths[-1] + 1, 'complete ramp row prefix')
        coefficients.append(row)
    rows = residual(coefficients, depths)
    cs = interpolation_coefficients(rows, depths)
    scaled = [c // 2**j for j, c in enumerate(cs)]
    for j in range(1, count):
        require(
            scaled[j] == -sum(scaled[i] * coefficients[i][5 + j] for i in range(j)),
            'independent consecutive-depth recurrence',
        )
    nonzero = [[j, c] for j, c in enumerate(scaled) if c]
    require(
        nonzero == data['ramp_nonzero_scaled_coefficients'],
        'retained ramp coefficients',
    )
    checks.check(
        'ramp coefficient control',
        True,
        '38 exact coefficients; infinitude has a written proof',
    )
