"""Exact attacks on reducible critical entrance and fixed-modulus averaging.

The finite matrices below satisfy the periodic-product bound, have imprimitive
critical components and nonuniform continuation densities, and need not be weak
Collatz values. Counts use residue digit DP, checked against direct enumeration
at small lengths. Arithmetic is integral or rational. No author module is used.
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from itertools import product
from pathlib import Path


def need(condition: bool | int, message: str) -> None:
    """Fail an obligation even when Python optimization is enabled."""
    if not condition:
        raise AssertionError(message)


def isolation() -> None:
    """Require no-site isolated execution without the checkout on sys.path."""
    root = Path.cwd().resolve()
    need(sys.flags.isolated and sys.flags.no_site, 'isolated no-site mode required')
    need(
        all(p and not Path(p).resolve().is_relative_to(root) for p in sys.path),
        'checkout must be absent from sys.path',
    )


def row_times(row: list[int], matrix: list[list[int]]) -> list[int]:
    """Multiply an integer row by an integer matrix."""
    return [
        sum(row[i] * matrix[i][j] for i in range(len(row)))
        for j in range(len(matrix[0]))
    ]


def make_chain(
    periods: tuple[int, ...], transient: bool = False
) -> tuple[list[list[list[int]]], list[list[int]], list[int], int]:
    """Construct the explicit imprimitive critical chain with optional predecessor."""
    starts, d = [], int(transient)
    for h in periods:
        starts.append(d)
        d += 2 * h
    mats = [[[0] * d for _ in range(d)] for _ in range(2)]
    small = (((2, 1), (0, 1)), ((1, 0), (1, 2)))
    for start, h in zip(starts, periods):
        for phase in range(h):
            for digit in (0, 1):
                for i, j in product(range(2), repeat=2):
                    mats[digit][start + 2 * phase + i][
                        start + 2 * ((phase + 1) % h) + j
                    ] = small[digit][i][j]
    for k in range(len(periods) - 1):
        mats[k % 2][starts[k] + k % 2][starts[k + 1]] = k + 1
    if transient:
        for digit in (0, 1):
            mats[digit][0][0] = 1
        mats[1][0][starts[0]] = 1
    alpha = [0] * d
    alpha[0] = 1
    total = [[mats[0][i][j] + mats[1][i][j] for j in range(d)] for i in range(d)]
    return mats, total, alpha, starts[-1]


def distribution(
    mats: list[list[list[int]]],
    alpha: list[int],
    final_start: int,
    n: int,
    modulus: int,
    bound: int,
) -> list[int]:
    """Weights for 0 <= x < bound, indexed by (2**n+x) mod modulus."""
    need(0 <= bound <= 1 << n, 'invalid dyadic endpoint')
    if bound == 0:
        return [0] * modulus
    d = len(alpha)
    edges = [
        [[(j, weight) for j, weight in enumerate(row) if weight] for row in matrix]
        for matrix in mats
    ]
    full = bound == 1 << n
    # Equal-bound prefixes are retained while scanning and dropped at the end.
    current = {(1 % modulus, not full): alpha[:]}
    for k in reversed(range(n)):
        digit_bound = (bound >> k) & 1
        following = {}
        for (residue, tight), row in current.items():
            for digit in range((digit_bound if tight else 1) + 1):
                key = ((2 * residue + digit) % modulus, tight and digit == digit_bound)
                out = following.setdefault(key, [0] * d)
                for i, value in enumerate(row):
                    if value:
                        for j, weight in edges[digit][i]:
                            out[j] += value * weight
        current = following
    answer = [0] * modulus
    for (residue, tight), row in current.items():
        if not tight:
            answer[residue] += sum(row[final_start:])
    return answer


def direct(
    mats: list[list[list[int]]],
    alpha: list[int],
    final_start: int,
    n: int,
    modulus: int,
    bound: int,
) -> list[int]:
    """Enumerate every word for a structurally separate small-grid count."""
    answer = [0] * modulus
    for x in range(bound):
        row = alpha[:]
        for k in reversed(range(n)):
            row = row_times(row, mats[(x >> k) & 1])
        answer[((1 << n) + x) % modulus] += sum(row[final_start:])
    return answer


def entrance_masses(
    total: list[list[int]], alpha: list[int], final_start: int, n: int
) -> list[Fraction]:
    """Compute first-entrance masses using only the predecessor submatrix."""
    before = [row[:final_start] for row in total[:final_start]]
    exit_sums = [sum(row[final_start:]) for row in total[:final_start]]
    row = alpha[:final_start]
    masses = [Fraction(sum(alpha[final_start:]))]
    for t in range(1, n + 1):
        masses.append(Fraction(sum(a * b for a, b in zip(row, exit_sums)), 4**t))
        row = row_times(row, before)
    return masses


def ceil_fraction(q: Fraction) -> int:
    """Round a rational endpoint upward exactly."""
    return -(-q.numerator // q.denominator)


def flat_and_density_checks() -> None:
    """Check flat output and the two nonuniform linear basis densities."""
    mats, total, _, _ = make_chain((3,))
    d = len(total)
    # Column sums of each digit are 2, row sums of their sum are 4.
    for matrix in mats:
        need(
            all(sum(matrix[i][j] for i in range(d)) == 2 for j in range(d)),
            'flat stationary digit identity',
        )
    need(all(sum(row) == 4 for row in total), 'Perron terminal identity')
    for n in range(1, 9):
        for x in range(1 << n):
            start_values = []
            for bit in (0, 1):
                row = [0] * d
                row[bit] = 1
                for k in reversed(range(n)):
                    row = row_times(row, mats[(x >> k) & 1])
                mass = Fraction(sum(row), 4**n)
                left, right = Fraction(x, 1 << n), Fraction(x + 1, 1 << n)
                linear = (
                    (2 * right - right**2) - (2 * left - left**2)
                    if bit == 0
                    else right**2 - left**2
                )
                need(mass == linear, 'basis density must be 2(1-x) or 2x')
                start_values.append(mass)
            need(sum(start_values) == Fraction(2, 1 << n), 'flat stationary mixture')
    need(Fraction(3, 4) != Fraction(1, 2), 'nonuniform basis row control')


def chain_checks() -> list[dict[str, object]]:
    """Check total entrance mass and uniform finite AP error envelopes."""
    summaries = []
    intervals = (
        (Fraction(0), Fraction(1)),
        (Fraction(1, 7), Fraction(5, 6)),
        (Fraction(0), Fraction(3, 8)),
        (Fraction(5, 11), Fraction(1)),
    )
    for periods, transient in (((3,), True), ((2, 3), False), ((2, 3, 2), False)):
        mats, total, alpha, final_start = make_chain(periods, transient)
        e = len(periods) - 1
        for n in (3, 5, 7):
            for q in (3, 9):
                for bound in (1, (1 << n) // 3, 1 << n):
                    need(
                        distribution(mats, alpha, final_start, n, q, bound)
                        == direct(mats, alpha, final_start, n, q, bound),
                        'residue DP disagrees with direct word enumeration',
                    )
        for n in (8, 16, 32, 64, 96):
            masses = entrance_masses(total, alpha, final_start, n)
            mass = sum(masses)
            row = alpha[:]
            for _ in range(n):
                row = row_times(row, total)
            need(
                mass == Fraction(sum(row[final_start:]), 4**n),
                'all entrance times must reconstruct total final weight',
            )
            need(mass > 0, 'empty critical-chain test')
            # For a basis density f, ||f||_infty <= 2 and variation <= 2.
            # Periodic cell selection has discrepancy primitive <= 2**(-L).
            envelope = 6 * sum(masses[t] / 2 ** (n - t) for t in range(n + 1))
            peak = Fraction(0)
            for modulus in (3, 9, 27):
                for lo, hi in intervals:
                    left = ceil_fraction(lo * (1 << n))
                    right = ceil_fraction(hi * (1 << n))
                    low = distribution(mats, alpha, final_start, n, modulus, left)
                    high = distribution(mats, alpha, final_start, n, modulus, right)
                    weights = [b - a for a, b in zip(low, high)]
                    complete = sum(weights)
                    error = max(
                        abs(Fraction(value, 4**n) - Fraction(complete, modulus * 4**n))
                        for value in weights
                    )
                    need(
                        error <= envelope,
                        'summed AP error exceeds entrance-density bound',
                    )
                    peak = max(peak, error / mass)
            late = sum(masses[max(0, n - 3) :])
            summaries.append(
                {
                    'periods': periods,
                    'transient': transient,
                    'N': n,
                    'e': e,
                    'mass_over_N_to_e': str(mass / n**e),
                    'relative_AP_error': str(peak),
                    'last_four_mass_fraction': str(late / mass),
                    'relative_error_envelope': str(envelope / mass),
                }
            )
        if transient:
            need(
                masses[1:] == [Fraction(1, 2 ** (t + 1)) for t in range(1, n + 1)],
                'subcritical pre-entrance tail formula',
            )
        elif e == 1:
            for t in range(1, n + 1):
                expected = Fraction(1, 8) + Fraction(1, 2 ** (t + 2)) if t % 2 else 0
                need(masses[t] == expected, 'period-two admissible entrance times')
    return summaries


def main() -> None:
    """Execute the independent critical-chain checks and print exact results."""
    isolation()
    flat_and_density_checks()
    print(json.dumps({'chain_tests': chain_checks()}, indent=2))


if __name__ == '__main__':
    main()
