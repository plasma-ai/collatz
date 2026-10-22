"""Exact pd-return, rank-recurrence and full-content controls."""

from __future__ import annotations

from fractions import Fraction
from math import gcd, prod
from typing import Any

from .mixed_runs import completed_profile, integer, two_runs
from .panels import depth, reciprocal, require, valuation, zero_coefficients


def canonical_return(
    word: list[int], seed: int, a: int, e: int, bridge: list[int], qmax: int
) -> tuple[list[int], int, int]:
    """Certify the next pd point, the selected later rows and the real ratio."""
    target = a + len(bridge)
    states = completed_profile(word, seed, [0, *range(target, target + qmax)])
    require(depth(seed) == a and depth(states[target]) == e, 'actual return depths')
    scores = [
        3 * depth(state) - 2 * time
        for time, state in enumerate(states[: len(word) + 1])
    ]
    require(
        all(scores[time] < scores[target] for time in range(1, target)),
        'no intervening pd point',
    )
    delta = scores[0] - scores[target]
    require(0 <= delta <= 4, 'consecutive-pd score phase')
    require(3 * e == 5 * a + 2 * len(bridge) - delta, 'exact pd-gap equation')
    u = (seed + 1) // 2**a
    v = (states[target] + 1) // 2**e
    require(
        v**3 * 32**target <= u**3 * 2**delta * 27**target,
        'integer comparison for real core contraction',
    )
    require(a < e - qmax + 1, 'all selected rank depths disjoint')
    return states, u, v


def contraction_checks(data: dict[str, Any]) -> None:
    """Check eight natural families through every stated finite rank."""
    entries = data['contractions']
    require(
        [(entry['a'], entry['g']) for entry in entries]
        == [(a, g) for a in (6, 12, 24, 48) for g in (1, 2)],
        'contracting-family coverage',
    )
    for entry in entries:
        a, g, e, qmax = (entry[key] for key in ('a', 'g', 'e', 'qmax'))
        require(e == (5 * a + 2 * g) // 3, 'retained depth phase')
        require(qmax == e - a - (g - 1), 'full retained rank interval')
        bridge = [0] * g
        word = [1] * a + bridge + [1] * e
        _, u, v = canonical_return(word, entry['seed'], a, e, bridge, qmax)
        require(v < u, 'actual core decreases on the retained controls')
        require(1 <= (e + 24) // 25 <= qmax, 'H1-supplied rank is included')
        padding = 3 * (a + e)
        exit_state = 3**e * v - 1
        require(exit_state > 0 and exit_state % 2**padding == 0, 'later even padding')
        for q in range(1, qmax + 1):
            mixed = two_runs(entry['seed'], a, e, 1, q, bridge)
            result = mixed.result
            require(mixed.correction == 0, 'complete simple-bridge convolution')
            if g == 1:
                require(3**a * u + 1 == 2 ** (e + 1) * v, 'one-zero core transport')
                require(result.value == 2 ** (e - q) * v, 'one-zero same integer')
                require(gcd(*result.matrix[0]) == 2**a * v, 'complete first-row gcd')
                row_contents = [gcd(*row) for row in result.matrix]
                reduced = [
                    [value // content for value in row]
                    for row, content in zip(result.matrix, row_contents)
                ]
                col_contents = [gcd(*column) for column in zip(*reduced)]
                primitive = integer(
                    Fraction(result.value, prod(row_contents) * prod(col_contents)),
                    'full row and column content division',
                )
                require(
                    primitive > 0 and primitive // 2 ** valuation(primitive, 2) == 1,
                    'contracting cores still saturate at one',
                )
            else:
                require(3**a * u + 3 == 2 ** (e + 2) * v, 'two-zero core transport')
                require(
                    all(gcd(*row) == 1 for row in result.matrix)
                    and all(gcd(*column) == 1 for column in zip(*result.matrix)),
                    'two-zero matrices have primitive rows and columns',
                )
                if q == 1:
                    expected = integer(
                        Fraction((2 ** (e + 1) - 3**e) * v - 1, 2),
                        'negative first-rank formula',
                    )
                    require(result.value == expected < -(3**a), 'negative large value')
                    require(valuation(result.value, 2) == 0, 'negative value is odd')
                else:
                    expected = integer(
                        Fraction((3**e + 2 ** (e + 1)) * v - 1, 2**q),
                        'positive higher-rank formula',
                    )
                    require(result.value == expected > 0, 'positive sign after jump')
                    require(
                        valuation(result.value, 2) == e + 1 - q,
                        'exact later binary content',
                    )
                    primitive = result.value // 2 ** (e + 1 - q)
                    require(
                        primitive == v + exit_state // 2 ** (e + 1) > 3**a,
                        'all later ranks have the same large primitive value',
                    )
                    require(
                        primitive % 3**a == pow(2, -(e + 2), 3**a),
                        'threshold transported after binary division',
                    )
                    require(
                        gcd(primitive, 6) == 1, 'no further binary or ternary content'
                    )
                require(
                    abs(result.value) > result.threshold, 'original norm not crossed'
                )


def rank_checks(data: dict[str, Any]) -> None:
    """Check the full convolution, paid boundary and exact recurrence."""
    entries = data['rank_profiles']
    require(
        [
            (entry['a'], entry['e'], entry['bridge_runs'], entry['exit_tail'])
            for entry in entries
        ]
        == [
            (6, 22, [20], [0, 1]),
            (12, 27, [1, 10, 1], [0, 1]),
            (8, 21, [1, 5, 1, 4, 1], [0, 1, 1, 0, 1]),
            (10, 38, [25, 4, 3], [0, 0, 1]),
        ],
        'canonical literal-rank profile coverage',
    )
    for entry, expected_corrections in zip(entries, (10, 5, 7, 10)):
        a, e, qmax = (entry[key] for key in ('a', 'e', 'qmax'))
        require(qmax == 10, 'rank-profile interval coverage')
        bridge = [
            bit
            for i, count in enumerate(entry['bridge_runs'])
            for bit in [i % 2] * count
        ]
        word = [1] * a + bridge + [1] * e + entry['exit_tail']
        states, u, v = canonical_return(word, entry['seed'], a, e, bridge, qmax)
        h_poly = zero_coefficients(states[a], len(bridge))
        b = reciprocal(zero_coefficients(3**e * v - 1, qmax))
        require(b == entry['reciprocal'], 'retained later-return reciprocal')
        require(any(b[2:]), 'coefficients beyond the initial reciprocal')
        n = e - a
        values, thresholds = [], []
        corrections = 0
        for q in range(1, qmax + 1):
            mixed = two_runs(entry['seed'], a, e, 1, q, bridge)
            values.append(mixed.result.value)
            thresholds.append(mixed.result.threshold)
            corrections += mixed.correction != 0
            vq = Fraction(0)
            for j in range(q):
                partial = sum(
                    (
                        Fraction(h_poly[k] * 2**k, 3**k)
                        for k in range(1, min(n - j, len(h_poly) - 1) + 1)
                    ),
                    start=Fraction(0),
                )
                vq += Fraction(b[j] * 2**j, 3**j) * partial
            require(
                2 ** (q + 1) * values[-1] == 1 + 3**a * u - 3**e * v * vq,
                'fixed-horizon convolution equals original determinant',
            )
        require(
            corrections == expected_corrections,
            'nonzero boundary corrections retained throughout the ranks',
        )
        modulus = 3 ** (a + 2) * v
        for q in range(1, qmax):
            visible = h_poly[1 : n - q + 1]
            weight = sum(
                value * 2 ** (k - 1) * 3 ** (e - q - k)
                for k, value in enumerate(visible, start=1)
            )
            require(
                weight >= 0 and weight % 3 ** (a + 1) == 0,
                'positive literal bridge weight and full divisor',
            )
            require(
                (weight > 0) == any(visible), 'weight sees precisely the later zeros'
            )
            increment = v * b[q] * weight
            require(
                2 * values[q] == values[q - 1] - increment,
                'exact rank recurrence on the same values',
            )
            require(increment % modulus == 0, 'rank increment integer lattice')
            if increment:
                require(abs(increment) >= modulus, 'nonzero increment cost')
            if values[q - 1] * values[q] < 0:
                require(
                    abs(values[q - 1]) + 2 * abs(values[q]) == abs(increment),
                    'signed overshoot identity',
                )
        for q, value in enumerate(values, start=1):
            residue = values[0] * pow(2, -(q - 1), modulus) % modulus
            threshold = min(residue, modulus - residue)
            require(value % modulus == residue, 'fixed-pair rank congruence')
            require(
                abs(value) >= threshold >= thresholds[q - 1] > 0,
                'stronger rank threshold retains the original normalization',
            )


def amortized_checks(data: dict[str, Any]) -> None:
    """Check several exact pd gaps before the finite completion's low-depth end."""
    entries = data['chains']
    require(
        [(entry['d'], entry['jumps']) for entry in entries]
        == [(20, 2), (20, 5), (25, 8)],
        'finite multi-gap coverage',
    )
    require(3**100 > 2**154 and 3**5 > 2**7, 'universal scalar-budget constants')
    for entry in entries:
        d, jumps = entry['d'], entry['jumps']
        word, starts, counts = [], [], []
        selected = []
        for i in range(jumps + 1):
            start = len(word)
            starts.append(start)
            word += [1] * (d + i)
            if i < jumps:
                count = (2 * (d + i) - 1) // 5 + 1
                counts.append(count)
                selected.extend(range(start, start + count))
                word.append(0)
        selected.append(starts[-1])
        states = completed_profile(word, entry['seed'], selected)
        scores = [
            3 * depth(state) - 2 * time
            for time, state in enumerate(states[: len(word) + 1])
        ]
        maxima = scores[:]
        for time in range(len(scores) - 2, -1, -1):
            maxima[time] = max(maxima[time], maxima[time + 1])
        for i, count in enumerate(counts):
            di = d + i
            start, target = starts[i], starts[i + 1]
            a = di - count + 1
            last = start + count - 1
            require(
                [scores[t] == maxima[t] for t in range(start, start + di)]
                == [True] * count + [False] * (di - count),
                'complete pd prefix in each nonfinal run',
            )
            require(
                all(scores[t] < scores[target] for t in range(last + 1, target)),
                'next pd point across the gap',
            )
            delta = scores[last] - scores[target]
            require(
                delta == (2 * di - 1) % 5 and target - last == a + 1,
                'chain gap and exact score phase',
            )
            u = (states[start] + 1) // 2**di
            v = (states[target] + 1) // 2 ** (di + 1)
            last_core = (states[last] + 1) // 2**a
            require(last_core == 3 ** (count - 1) * u, 'within-run integer cost')
            require(3**di * u + 1 == 2 ** (di + 2) * v, 'literal run-start transport')
            require(
                v**3 * 32 ** (a + 1) <= last_core**3 * 2**delta * 27 ** (a + 1)
                and v < last_core,
                'real contraction at every retained pd jump',
            )
            require(
                3**di > 2 ** (di + count + 2) and v > 2**count * u,
                'even the optimistic binary rank allowance cannot contract the core',
            )
