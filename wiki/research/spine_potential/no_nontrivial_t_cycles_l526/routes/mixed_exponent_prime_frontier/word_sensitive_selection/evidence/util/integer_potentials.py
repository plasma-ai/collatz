"""Exact unit-forcing paths used to test the integer-potential proof attempt.

The unbounded obstruction is proved on integer_phase_potentials.md. These
finite replays check its formulas, exact exponents, neighbor valuations,
future windows and arithmetic progressions; no numerical logarithm is used.
They are open integer paths, never claimed to be cycles or integral words.
"""

from __future__ import annotations

from itertools import product
from math import gcd
from typing import Any

from util.structural_selectors import need, rho, valuation

from tools import Checker


def step(n: int) -> tuple[int, int]:
    """An exact positive odd integer step with forcing constant one."""
    need(n > 1 and n % 2 == 1 and n % 3 != 0, 'valid nontrivial integer source')
    exponent = int(valuation(3 * n + 1, 2))
    target = (3 * n + 1) // 2**exponent
    need(target % 2 == 1 and target % 3 != 0, 'valid integer target')
    return target, exponent


def window(n: int, length: int) -> tuple[int, ...]:
    """Read the actual future exponents, without reducing their values."""
    result = []
    for _ in range(length):
        n, exponent = step(n)
        result.append(exponent)
    return tuple(result)


def neighbors(n: int, prime: int = 2) -> tuple[int, int]:
    """Return the exact plus-neighbor and minus-neighbor valuations."""
    return int(valuation(n + 1, prime)), int(valuation(n - 1, prime))


def run(checker: Checker, controls: dict[str, Any]) -> None:
    """Replay every declared path, jump and finite-window progression."""
    paths = edges = jumps = transition_words = triadic_rows = 0
    for length in controls['window_lengths']:
        scale = 3 * 2 ** (2 * length + 2)
        for count in controls['run_lengths']:
            for exponent, sign in ((1, -1), (2, 1)):
                states = [
                    scale * 3**j * 2 ** (exponent * (count - j)) + sign
                    for j in range(count + 1)
                ]
                need(
                    all(
                        step(states[j]) == (states[j + 1], exponent)
                        for j in range(count)
                    ),
                    'every row in the prescribed long integer path',
                )
                need(
                    all(
                        window(n, length) == (exponent,) * length
                        for n in (states[0], states[-1])
                    ),
                    'both endpoints have the prescribed future window',
                )
                left, right = neighbors(states[0]), neighbors(states[-1])
                expected = (-count, 0) if exponent == 1 else (0, -2 * count)
                need(
                    tuple(b - a for a, b in zip(left, right, strict=True)) == expected,
                    'exact accumulated neighboring dyadic valuations',
                )
                before3, after3 = neighbors(states[0], 3), neighbors(states[-1], 3)
                expected3 = (count, 0) if exponent == 1 else (0, count)
                need(
                    tuple(b - a for a, b in zip(before3, after3, strict=True))
                    == expected3,
                    'exact accumulated neighboring triadic valuations',
                )
                paths += 1
                edges += count

        for s in controls['minus_jump_exponents']:
            need(s % 18 == 3 and s > 2 * length + 2, 'minus-jump parameters')
            t = (2**s + 1) // 3
            n, target = 4 * t - 1, 2 ** (s + 1) + 1
            need(step(n) == (target, 1), 'exact minus-neighbor jump')
            need(
                neighbors(n) == (2, 1) and neighbors(target) == (1, s + 1),
                'only the target minus-neighbor valuation grows',
            )
            need(
                neighbors(n, 3) == (1, 0) and neighbors(target, 3) == (2, 0),
                'minus-jump triadic costs stay fixed',
            )
            need(
                window(n, length) == (1,) + (2,) * (length - 1)
                and window(target, length) == (2,) * length,
                'minus-jump window labels',
            )
            jumps += 1
        for s in controls['plus_jump_exponents']:
            need(s % 18 == 5 and s > length + 1, 'plus-jump parameters')
            target = 2**s - 1
            n = (4 * target - 1) // 3
            need(step(n) == (target, 2), 'exact plus-neighbor jump')
            need(
                neighbors(n) == (1, 3) and neighbors(target) == (s, 1),
                'only the target plus-neighbor valuation grows',
            )
            need(
                neighbors(n, 3) == (1, 0) and neighbors(target, 3) == (0, 1),
                'plus-jump triadic costs stay fixed',
            )
            need(
                window(n, length) == (2,) + (1,) * (length - 1)
                and window(target, length) == (1,) * length,
                'plus-jump window labels',
            )
            jumps += 1

        for word in product((1, 2), repeat=length + 1):
            total = sum(word)
            modulus = 2 ** (total + 1)
            residue = (
                (2**total - rho(word)) * pow(3 ** len(word), -1, modulus)
            ) % modulus
            n = residue + modulus * (controls['progression_seed_floor'] // modulus + 1)
            while n % 3 == 0:
                n += modulus
            target, exponent = step(n)
            before, after = neighbors(n), neighbors(target)
            bits = max(
                total + 1, *(v + 1 for v in before), *(exponent + v + 1 for v in after)
            )
            before3, after3 = neighbors(n, 3), neighbors(target, 3)
            trits = max(1, *(v + 1 for v in before3), *(v + 1 for v in after3))
            second = n + 3**trits * 2**bits
            second_target, second_exponent = step(second)
            need(
                window(n, len(word)) == word == window(second, len(word)),
                'the whole finite exponent string is realized twice',
            )
            need(
                exponent == second_exponent and gcd(6, n) == gcd(6, second) == 1,
                'integer progression preserves the first branch and coprimality',
            )
            need(
                neighbors(second) == before and neighbors(second_target) == after,
                'all four neighbor valuations remain fixed while height grows',
            )
            need(
                neighbors(second, 3) == before3
                and neighbors(second_target, 3) == after3,
                'all triadic neighbor valuations also remain fixed',
            )
            transition_words += 1
            for root in (-1, 1):
                for s in controls['triadic_transport_exponents']:
                    two_power, three_power = 2**bits, 3 ** (s + 1)
                    seed = n % two_power
                    coefficient = (
                        (root + 3**s - seed) * pow(two_power, -1, three_power)
                    ) % three_power
                    source = seed + two_power * coefficient
                    combined = two_power * three_power
                    source += combined * max(
                        0, (controls['progression_seed_floor'] - source) // combined + 1
                    )
                    image, actual = step(source)
                    need(
                        actual == exponent and window(source, len(word)) == word,
                        'CRT keeps every prescribed binary transition',
                    )
                    need(
                        neighbors(source) == before and neighbors(image) == after,
                        'CRT keeps all dyadic costs fixed',
                    )
                    if root == -1:
                        expected_input = (s, 0)
                        expected_output = (s + 1, 0) if exponent == 1 else (0, 1)
                    else:
                        expected_input = (0, s)
                        expected_output = (1, 0) if exponent == 1 else (0, s + 1)
                    need(
                        neighbors(source, 3) == expected_input
                        and neighbors(image, 3) == expected_output,
                        'exact triadic transport or reset, with forcing one',
                    )
                    triadic_rows += 1

    need(
        paths == controls['expected_paths']
        and edges == controls['expected_path_edges'],
        'complete stated long-path domain',
    )
    need(jumps == controls['expected_jumps'], 'complete stated jump domain')
    need(
        transition_words == controls['expected_transition_words'],
        'complete finite binary-window transition domain',
    )
    need(
        triadic_rows == controls['expected_triadic_rows'],
        'complete triadic transport domain',
    )
    checker.check(
        'integer potentials: exact unit paths and both accumulated valuation costs',
        True,
    )
    checker.check(
        'integer potentials: unbounded-jump formulas and future windows', True
    )
    checker.check(
        'integer potentials: finite strings and fixed-valuation progressions', True
    )
    checker.check(
        'integer potentials: exact triadic transport and resets in every stated window',
        True,
    )
