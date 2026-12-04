"""Native moving-offset identities and conservative BL specialization tests.

The published Bugeaud--Laurent theorem is an external premise.  This
program checks exact specialization algebra and ordinary integer examples;
it does not verify that theorem or establish full Collatz payment.
"""

from __future__ import annotations

import json
from pathlib import Path

from .power_transport import macro, require, step, v2

OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(parents=True, exist_ok=True)


def power_of_three(n):
    while n > 1 and n % 3 == 0:
        n //= 3
    return n == 1


def coarse_bl(exponent, constant):
    require(exponent >= 1 and constant >= 3 and constant & 1, 'two rational unit input')
    require(not power_of_three(constant), 'multiplicative independence')
    return 500 * constant.bit_length() * max(exponent.bit_length() + 2, 10) ** 2


def budget(s, t):
    return 500 * (2 * t + 3) * max((2 * s + t).bit_length() + 2, 10) ** 2


def actual_history(s):
    x = (9**s - 1) // 8
    t, exponent, constant = 0, 2 * s, -1
    initial = x
    first = []
    largest_height = x.bit_length()
    cores = 0
    previous_credit = None
    first_equal_credit = None
    first_scaled_failure = None
    while x > 1:
        require(x & 1, 'complete-core boundary')
        J = t + 3
        C = constant + (1 << J)
        require(C > 1 and C & 1, 'positive shifted constant')
        require(C <= 7 * 3**t, 'global positive offset envelope')
        require(C.bit_length() <= 2 * t + 3, 'uniform offset height')
        require(not power_of_three(C), 'compatibility excludes dependent odd face')
        require((x << J) == 3**exponent + constant, 'same original exponent')
        numerator = 3**exponent
        credit = numerator // C
        scaled = ((x + 1) * numerator) // C
        current_credit = {
            'x': x,
            't': t,
            'E': exponent,
            'D': constant,
            'C': C,
            'floor_credit': credit,
            'scaled_credit': scaled,
        }
        if previous_credit is not None:
            old_numerator = 3 ** previous_credit['E']
            require(
                numerator * previous_credit['C'] < old_numerator * C,
                'strict rational ratio decrease',
            )
            require(
                credit <= previous_credit['floor_credit'],
                'natural quantizer is nonincreasing',
            )
            if credit == previous_credit['floor_credit'] and first_equal_credit is None:
                first_equal_credit = {
                    'source': previous_credit,
                    'target': current_credit,
                }
            if (
                scaled >= previous_credit['scaled_credit']
                and first_scaled_failure is None
            ):
                first_scaled_failure = {
                    'source': previous_credit,
                    'target': current_credit,
                }
        previous_credit = current_credit
        target, k, a = macro(x)
        require(v2(3**exponent + C) == J + k, 'creation valuation identity')
        require(
            J + k <= coarse_bl(exponent, C) <= budget(s, t),
            'creation bound at actual source',
        )
        old_t = t
        constant = 3**k * C - (1 << (J + k))
        exponent += k
        t += k
        J = t + 3
        require(
            constant >= 5 and constant % 3 != 0 and constant & 1,
            'positive independent exit constant',
        )
        require(constant <= 7 * 3**t - 8 * 2**t, 'actual offset envelope')
        require(v2(3**exponent + constant) == J + a, 'exit valuation identity')
        require(
            J + a <= coarse_bl(exponent, constant) <= budget(s, t),
            'exit bound at actual image',
        )
        t += a
        x = target
        require(t + 3 <= budget(s, budget(s, old_t)), 'two-run bound')
        require((x << (t + 3)) == 3**exponent + constant, 'literal next core')
        largest_height = max(largest_height, x.bit_length())
        if len(first) < 6:
            first.append(
                {
                    'k': k,
                    'a': a,
                    't': t,
                    'h_x': x.bit_length(),
                    'h_D': constant.bit_length(),
                }
            )
        cores += 1
        require(cores <= 10000, 'finite test cap')
    return {
        's': s,
        'initial_h': initial.bit_length(),
        'cores': cores,
        'stop_from_v': t,
        'first_cores': first,
        'max_core_h': largest_height,
        'first_equal_credit': first_equal_credit,
        'first_scaled_failure': first_scaled_failure,
    }


def threshold(r):
    ell = 1
    while True:
        M = max(ell + 4, 10)
        A = 1000 * M * M
        if 3 * A ** (2 * r) <= 1 << (ell - 1):
            # The left/right ratio improves at every larger bit length.
            require(ell + 4 >= 10, 'stable max branch')
            require(
                (ell + 5) ** (4 * r) <= 2 * (ell + 4) ** (4 * r),
                'threshold persists at every larger height',
            )
            return {
                'r': r,
                'min_bitlen_s': ell,
                'M': M,
                'budget_at_min_height': 3 * A ** (2 * r),
                'smallest_s_at_height': 1 << (ell - 1),
            }
        ell += 1


def direct_witness(s, pair):
    """Replay single shortcut steps independently of the macro formulas."""
    x = (9**s - 1) // 8
    odd_steps = 0
    snapshots = {pair[side]['t']: pair[side] for side in ('source', 'target')}
    for t in range(pair['target']['t'] + 1):
        if t in snapshots:
            record = snapshots[t]
            exponent = 2 * s + odd_steps
            constant = (x << (t + 3)) - 3**exponent
            require(
                (x, exponent, constant) == (record['x'], record['E'], record['D']),
                'independent shortcut witness replay',
            )
        if t < pair['target']['t']:
            require(x > 1, 'literal witness halt guard')
            odd_steps += x & 1
            x = step(x)


def run():
    require(9**12 > 4 * 8**12, 'fastest-halving return barrier')
    # The dependent face really has valuation <=2, even when exponents
    # coincide; no independence assumption is silently imposed there.
    for e in range(1, 65):
        for r in range(65):
            require(v2(3**e + 3**r) <= 2, 'dependent plus face')
    histories = [actual_history(s) for s in [3, 7, 15, 23, 55, 87, 291]]
    for row in histories:
        for key in ('first_equal_credit', 'first_scaled_failure'):
            if row[key] is not None:
                direct_witness(row['s'], row[key])
    # The affine offset is word-dependent, not the fixed -7 in the first
    # use of the source theorem. This is exact even on the small s=3 path.
    require(
        len({row['h_D'] for row in histories[0]['first_cores']}) > 1,
        'moving heights are not a fixed coefficient interface',
    )
    result = {
        'external_premise': 'Bugeaud--Laurent (1996), Theorem 3',
        'histories': histories,
        'fixed_core_thresholds': [threshold(r) for r in range(1, 6)],
    }
    (OUT / 'moving_offset.json').write_text(json.dumps(result, indent=2) + '\n')
    return result
