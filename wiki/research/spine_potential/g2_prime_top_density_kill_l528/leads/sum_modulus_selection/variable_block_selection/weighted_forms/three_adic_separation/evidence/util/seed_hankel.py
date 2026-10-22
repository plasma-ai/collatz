"""Exact bordered seed-Hankel forms and finite height discriminators.

The assignment routine verifies matching integer primal and dual values;
no floating-point minimum or determinant is used. The retained source is
read by the same public path as the owning evidence driver.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path

from flint import fmpq_mat, fmpz_mat

from tools import Checker


def counts(bits: tuple[int, ...]) -> list[int]:
    """Return exclusive cumulative counts, including the endpoint."""
    result = [0]
    for bit in bits:
        if bit not in (0, 1):
            raise ValueError('Nonbinary source')
        result.append(result[-1] + bit)
    return result


def v2(value: int) -> int:
    """Return the finite two-adic valuation, rejecting zero."""
    if not value:
        raise ValueError('Zero has no finite valuation')
    value = abs(value)
    return (value & -value).bit_length() - 1


def minimum_sum(sums: list[int], size: int) -> int:
    """Minimize the assignment and check its exact integer dual certificate."""
    potential_row = [0] * (size + 1)
    potential_col = [0] * (size + 1)
    matched_row = [0] * (size + 1)
    predecessor = [0] * (size + 1)
    infinity = 1 + size * (1 + max(sums))
    for row in range(1, size + 1):
        matched_row[0] = row
        col = 0
        slack = [infinity] * (size + 1)
        used = [False] * (size + 1)
        while True:
            used[col] = True
            current_row = matched_row[col]
            delta, next_col = infinity, 0
            for candidate in range(1, size + 1):
                if not used[candidate]:
                    reduced = (
                        sums[current_row + candidate - 1]
                        - potential_row[current_row]
                        - potential_col[candidate]
                    )
                    if reduced < slack[candidate]:
                        slack[candidate] = reduced
                        predecessor[candidate] = col
                    if slack[candidate] < delta:
                        delta, next_col = slack[candidate], candidate
            if not next_col:
                raise RuntimeError('Assignment augmentation did not find a column')
            for candidate in range(size + 1):
                if used[candidate]:
                    potential_row[matched_row[candidate]] += delta
                    potential_col[candidate] -= delta
                else:
                    slack[candidate] -= delta
            col = next_col
            if matched_row[col] == 0:
                break
        while True:
            old_col = predecessor[col]
            matched_row[col] = matched_row[old_col]
            col = old_col
            if col == 0:
                break
    assignment = [0] * size
    for col in range(1, size + 1):
        assignment[matched_row[col] - 1] = col - 1
    if sorted(assignment) != list(range(size)):
        raise RuntimeError('Assignment is not a permutation')
    cost = sum(sums[i + assignment[i] + 1] for i in range(size))
    dual = sum(potential_row[1:]) + sum(potential_col[1:])
    if cost != dual or any(
        potential_row[i + 1] + potential_col[j + 1] > sums[i + j + 1]
        for i in range(size)
        for j in range(size)
    ):
        raise RuntimeError('Assignment primal-dual certificate failed')
    return cost


def primitive_form(
    sums: list[int], size: int
) -> tuple[int, int, int, int, int, int] | None:
    """Return primitive coefficients, content loss, clearing, and raw coefficients."""
    maximum = sums[2 * size - 2]
    denominator = 3**maximum
    weights = [2**v * 3 ** (maximum - v) for v in sums[: 2 * size - 1]]
    entries = [[0] + [217 * weights[j] for j in range(1, size)]]
    for i in range(1, size):
        entries.append(
            [217 * 512 * weights[i]]
            + [
                217 * (512 * weights[i + j] - 729 * weights[i + j - 1])
                for j in range(1, size)
            ]
        )
    matrix = fmpz_mat(entries)
    beta = int(matrix.det())
    matrix[0, 0] = 128 * denominator
    alpha = int(matrix.det()) - beta
    content = gcd(alpha, beta)
    if not content:
        return None
    return alpha // content, beta // content, v2(content), denominator, alpha, beta


def direct_hankel(sums: list[int], size: int, seed: int) -> F:
    """Build the original rational coefficient sequence without row operations."""
    values = [F(128 * seed)]
    for j in range(1, 2 * size - 1):
        values.append(F(729, 512) * values[-1] + 217 * F(2, 3) ** sums[j])
    matrix = fmpq_mat([[str(values[i + j]) for j in range(size)] for i in range(size)])
    return F(str(matrix.det()))


def check_seed_hankel(
    checker: Checker,
    quick: bool,
    literal_anchor: Callable[[tuple[int, ...]], int],
    literal_step: Callable[[int, int], int],
) -> None:
    """Compare the identities directly and retain the exact scalar-height failure."""
    cases = 0
    for size in (1, 2, 3):
        for bits in product((0, 1), repeat=2 * size - 1):
            sums = counts(bits)
            result = primitive_form(sums, size)
            if result is None:
                checker.check(
                    'zero bordered form versus direct Hankel determinant',
                    all(direct_hankel(sums, size, z) == 0 for z in (0, 1, 7)),
                )
            else:
                a, b, loss, denominator, alpha, beta = result
                checker.check('primitive scalar content', gcd(a, b) == 1)
                for seed in (0, 1, 7):
                    checker.check(
                        'exact bordered determinant clearing',
                        alpha * seed + beta
                        == 512 ** (size - 1)
                        * denominator**size
                        * direct_hankel(sums, size, seed),
                    )
                mu = minimum_sum(sums, size)
                seed = literal_anchor(bits)
                actual = seed
                for bit in bits:
                    actual = literal_step(actual, bit)
                checker.check('small seed-Hankel literal depths', actual > 0)
                value = a * seed + b
                checker.check(
                    'primitive valuation on a literal cylinder',
                    value == 0 or v2(value) >= 18 * size - 9 + mu - loss,
                )
            cases += 1
    checker.check('seed-Hankel small coverage', cases == 42)
    weighted = Path(__file__).resolve().parents[3]
    asset = weighted / 'evidence' / 'assets' / 'normal_plane_obstruction.json'
    bits = tuple(map(int, json.loads(asset.read_text())['eta_prefix']))
    expected = {
        32: (530, 507, 590, 402),
        128: (8912, 8778, 2429, 2359),
        256: (34444, 34191, 4852, 6977),
    }
    for size in (32,) if quick else (32, 128, 256):
        prefix = bits[: 2 * size - 1]
        checker.check('seed-Hankel prefix length', len(prefix) == 2 * size - 1)
        sums = counts(prefix)
        result = primitive_form(sums, size)
        if result is None:
            raise RuntimeError('The retained scalar form is identically zero')
        a, b, loss, _, _, _ = result
        mu = minimum_sum(sums, size)
        valuation = 18 * size - 9 + mu - loss
        norm = abs(a) + abs(b)
        checker.check(
            'retained primitive scalar data',
            (mu, loss, valuation, norm.bit_length()) == expected[size]
            and gcd(a, b) == 1,
        )
        checker.check('source-only integer nonvanishing', abs(a) > 1)
        seed = literal_anchor(prefix)
        actual = seed
        for bit in prefix:
            actual = literal_step(actual, bit)
        checker.check('retained seed-Hankel literal depths', actual > 0)
        checker.check(
            'retained actual-cylinder valuation', v2(a * seed + b) >= valuation
        )
        checker.check(
            'changing the anchor breaks the literal congruence',
            a % 2 != 0 and v2(a * (seed + 1) + b) == 0,
        )
        if size == 32:
            checker.check(
                'finite prescribed-prefix height certificate',
                2**188 * norm < 2**valuation and seed > 2**188,
            )
        if size == 256:
            checker.check('all-index scalar norm estimate fails', norm > 2**valuation)
        print(
            f'Primitive seed-Hankel s={size}: valuation {valuation}, norm bits '
            f'{norm.bit_length()}, content valuation {loss}.',
            flush=True,
        )
