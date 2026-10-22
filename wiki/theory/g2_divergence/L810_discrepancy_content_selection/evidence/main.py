"""Check four integral selectors and four complete pulse successors.

Default coverage: 240 normalized, 20 filtered, 20 affine and 56 delayed small
constructions; exact recurrence consistency, both prime ranks and all kernel
equations; rejected content/boundary mutations; all 508 binary score controls
of lengths 2..8; 84 complete defect-update matrix controls; and all four literal enlarged windows, including
their complete signed scores, boundary filters and integer height budgets.

The universal constructor, primitive-family obstruction and large implicit
polynomial identities are proved on the owning pages. This driver does not
materialize the large output polynomials or replace those proofs by
sampled residues. It reconstructs every finite source letter and every input
of those deductions. --quick omits the four large windows and warrants no
large-window qualification. No unbounded occurrence is computationally claimed.

Input: assets/windows.json. Runtime imports additionally include the unchanged
L809 evidence/util/signed_score.py, whose exact algorithm and coverage proof
are read with this owner. Dependencies: standard Python, python-flint with one
thread, and tools.Checker/evidence_parser. No writes or external inputs.
Run from repository root: uv run --no-sync python -O <this file>.
Full execution takes about a minute and less than 1 GiB.
"""

from __future__ import annotations

import gc
import importlib.util
import json
import math
import resource
import sys
import time
from pathlib import Path

from flint import ctx, fmpz_poly, nmod_mat, nmod_poly

from tools import Checker, evidence_parser

ctx.threads = 1
HERE = Path(__file__).resolve().parent
INPUT = HERE / 'assets/windows.json'
SCORE_HELPER = (
    HERE.parents[1] / 'L809_principal_block_certificate/evidence/util/signed_score.py'
)
spec = importlib.util.spec_from_file_location('l810_signed_score', SCORE_HELPER)
if spec is None or spec.loader is None:
    raise ImportError('the declared signed-score helper is unavailable')
score_helper = importlib.util.module_from_spec(spec)
spec.loader.exec_module(score_helper)


def require(condition: bool, message: str) -> None:
    """Keep mathematical failures active under optimized Python."""
    if not condition:
        raise ArithmeticError(message)


def trim(values: list[int]) -> list[int]:
    """Return the canonical coefficient list, including the zero polynomial."""
    values = values[:]
    while len(values) > 1 and values[-1] == 0:
        values.pop()
    return values or [0]


def add(left: list[int], right: list[int], scale: int = 1) -> list[int]:
    """Add exact coefficient lists."""
    out = left[:] + [0] * max(0, len(right) - len(left))
    for index, value in enumerate(right):
        out[index] += scale * value
    return trim(out)


def multiply(left: list[int], right: list[int], size: int | None = None) -> list[int]:
    """Direct convolution for the bounded small controls only."""
    length = len(left) + len(right) - 1
    if size is not None:
        length = min(length, size)
    out = [0] * length
    for i, first in enumerate(left):
        if first:
            for j, second in enumerate(right[: max(0, length - i)]):
                out[i + j] += first * second
    return trim(out)


def inverse_unit(poly: list[int], size: int) -> list[int]:
    """Integral reciprocal truncated below size, with constant coefficient one."""
    require(poly[0] == 1, 'reciprocal has integer unit constant')
    out = [1] + [0] * (size - 1)
    for i in range(1, size):
        out[i] = -sum(poly[j] * out[i - j] for j in range(1, min(i + 1, len(poly))))
    return out


def height(poly: list[int]) -> int:
    """Coefficient sup norm."""
    return max(map(abs, poly), default=0)


def weight(poly: list[int]) -> int:
    """Coefficient one-norm."""
    return sum(map(abs, poly))


def divide_unit(poly: list[int], divisor: list[int]) -> tuple[list[int], list[int]]:
    """Independent ordinary integer long division on the small controls."""
    require(abs(divisor[-1]) == 1, 'integer unit leading coefficient')
    remainder = poly[:]
    degree = len(divisor) - 1
    quotient = [0] * max(1, len(poly) - degree)
    for index in range(len(poly) - 1, degree - 1, -1):
        value = remainder[index] // divisor[-1]
        quotient[index - degree] = value
        for j, coefficient in enumerate(divisor):
            remainder[index - degree + j] -= value * coefficient
    return trim(quotient), trim(remainder[:degree])


def pulse_remainder(
    poly: list[int], constant: int, degree: int
) -> tuple[list[int], int]:
    """Horner remainder and exact quotient height for constant-X-...-X^degree.

    Keep only degree registers. The quotient update Xq-top has disjoint
    support, so its exact height is the maximum of the emitted abs(top).
    """
    remainder = [0] * degree
    quotient_height = 0
    for value in reversed(poly):
        top = remainder[-1]
        quotient_height = max(quotient_height, abs(top))
        remainder = [value + constant * top] + [
            remainder[j - 1] - top for j in range(1, degree)
        ]
    return remainder, quotient_height


def rank(matrix: list[list[int]], prime: int) -> int:
    """Exact dense rank on a declared small control."""
    return nmod_mat(matrix, prime).rank() if matrix else 0


def complexity(sequence: list[int], prime: int) -> int:
    """Find the least order by every recurrence consistency system."""
    for order in range(len(sequence) + 1):
        if order == 0:
            if all(value % prime == 0 for value in sequence):
                return 0
            continue
        rows = [
            [sequence[j - k] for k in range(1, order + 1)]
            for j in range(order, len(sequence))
        ]
        augmented = [[*row, -sequence[order + index]] for index, row in enumerate(rows)]
        if rank(rows, prime) == rank(augmented, prime):
            return order
    raise ArithmeticError('the vacuous full-order recurrence was lost')


def check_window(signs: list[int], phase: int, allowance: int, q: list[int]) -> None:
    """Verify every small kernel equation, actual jump and both ranks."""
    level = phase // 2
    require(len(q) <= 2 * level + 1, 'output degree fits the original window')
    require(all(a in (-1, 1) for a in signs), 'literal sign input')
    product = multiply(q, signs)
    require(
        all(product[j] == 0 for j in range(2 * level + 1, 3 * level + 1)),
        'every original kernel equation',
    )
    differences = [signs[j] - signs[j - 1] for j in range(2, phase + 1)]
    matrix = [
        [signs[2 * level + 1 + i - k] for k in range(2 * level + 1)]
        for i in range(level)
    ]
    for prime in (5, 23):
        before = complexity(differences[:-1], prime)
        after = complexity(differences, prime)
        require(
            before <= allowance < phase - 1 - allowance <= after,
            'cross-polynomial jump with exact difference indexing',
        )
        require(rank(matrix, prime) == level, 'same-prime full row rank')
        require(
            rank([*matrix, [1] * (2 * level + 1)], prime) == level + 1,
            'same-prime appended rank, independently of the constructed character',
        )


def normalized(
    signs: list[int], factor: list[int], phase: int
) -> tuple[list[int], int]:
    """Use the entire discrepancy operator or refuse it."""
    level = phase // 2
    shift = 2 * level + 1 - phase
    product = multiply(factor, signs)
    delta = product[phase]
    require(delta != 0, 'nonzero first discrepancy')
    errors = product[phase : phase + level]
    require(all(value % delta == 0 for value in errors), 'entire common content')
    reciprocal = inverse_unit([value // delta for value in errors], level)
    tail = signs[2 * level + 1 : 3 * level + 1]
    v = multiply(tail, reciprocal, level)
    q = add([delta], [0] * shift + multiply(factor, v), -1)
    require(sum(q) == delta, 'normalized selector evaluation')
    bound = abs(delta) + weight(factor) * weight(reciprocal)
    require(height(q) <= bound, 'paid normalized inverse height')
    return q, bound


def filtered(
    continuation: list[int],
    factor: list[int],
    error: list[int],
    filt: list[int],
    phase: int,
) -> tuple[list[int], int]:
    """Evaluate the exact boundary-filter formula on a small control."""
    level, degree = phase // 2, len(factor) - 1
    product = multiply(filt, continuation)
    require(
        all(product[phase - j] == 0 for j in range(1, len(error))),
        'every boundary equation',
    )
    numerator = multiply(factor, product[phase : phase + 2 * degree], 2 * degree)
    require(len(trim(numerator)) <= degree, 'whole rational tail numerator degree')
    reciprocal = inverse_unit(factor, level)
    first = multiply(numerator, multiply(reciprocal, reciprocal, level), level)
    w = multiply(error, filt)
    v = add(first, multiply(w, reciprocal, level))
    q = add(w, multiply(factor, v), -1)
    require(sum(q) == sum(error) * sum(filt), 'filtered evaluation identity')
    k_bound = max(map(abs, continuation[phase - len(filt) + 1 : phase + degree]))
    inverse_cost = weight(reciprocal)
    bound = (
        weight(error) * height(filt) * (1 + weight(factor) * inverse_cost)
        + k_bound * weight(factor) ** 2 * weight(filt) * inverse_cost**2
    )
    require(height(q) <= bound, 'paid filter and reconstruction height')
    return q, bound


def affine(
    continuation: list[int],
    factor: list[int],
    error_half: list[int],
    filt: list[int],
    phase: int,
) -> tuple[list[int], int]:
    """Evaluate the prescribed-boundary formula on a complete small window."""
    level, degree = phase // 2, len(factor) - 1
    width = len(error_half) - 1
    quotient, remainder = divide_unit(continuation[phase : phase + level], error_half)
    require(sum(filt) == 0, 'affine filter has zero evaluation')
    product = multiply(filt, continuation)
    boundary = [
        sum(error_half[k] * product[phase + i - k] for k in range(i + 1, width + 1))
        for i in range(width)
    ]
    require(
        trim(boundary) == trim([-2 * c for c in remainder]), 'affine boundary target'
    )
    numerator = multiply(factor, product[phase : phase + 2 * degree], 2 * degree)
    require(len(trim(numerator)) <= degree, 'whole affine tail numerator degree')
    require(all(c % 2 == 0 for c in numerator), 'whole affine numerator is even')
    numerator = [c // 2 for c in numerator]
    reciprocal = inverse_unit(factor, level)
    first = multiply(numerator, multiply(reciprocal, reciprocal, level), level)
    w = add([2], multiply(error_half, filt))
    v = add(first, multiply(add(quotient, w), reciprocal, level))
    q = add(w, multiply(factor, v), -1)
    require(sum(q) == 2, 'affine escape independent of the error character')
    k_bound = max(map(abs, continuation[phase - len(filt) + 1 : phase + degree]))
    inverse_cost = weight(reciprocal)
    # Double the bound to keep the general half-integral expression exact.
    bound_twice = (
        2 * height(w) * (1 + weight(factor) * inverse_cost)
        + 2 * weight(factor) * height(quotient) * inverse_cost
        + k_bound * weight(factor) ** 2 * weight(filt) * inverse_cost**2
    )
    require(2 * height(q) <= bound_twice, 'paid affine reconstruction height')
    return q, bound_twice


def small_normalized() -> int:
    """All periods of lengths2..5, both N parities and two scalar contents."""
    count = 0
    for period in range(2, 6):
        for word in range(1 << period):
            pattern = [1 if word >> j & 1 else -1 for j in range(period)]
            for phase in (2 * period, 2 * period + 1):
                level = phase // 2
                signs = [pattern[j % period] for j in range(3 * level + 1)]
                signs[phase] *= -1
                for scalar in (1, 3):
                    factor = [scalar] + [0] * (period - 1) + [-scalar]
                    q, _ = normalized(signs, factor, phase)
                    check_window(signs, phase, period - 1, q)
                    require(all(sum(q) % p for p in (5, 23)), 'both literal escapes')
                    count += 1
    require(count == 240, 'complete normalized control grid')
    return count


def small_filtered() -> int:
    """Twenty boundary systems, including zero and nonzero output characters."""
    count = 0
    for period in (5, 7, 9, 11, 13):
        phase = 3 * period
        level = phase // 2
        continuation = [
            -1 if j % period == 0 else 1 for j in range(phase + 4 * period + 1)
        ]
        factor = [1] + [0] * (period - 1) + [-1]
        for width in range(1, (period - 1) // 2 + 1):
            error = [2] + [-2] * width
            filt = [2 - width] + [0] * (period - 1)
            for j in range(period - width, period):
                filt[j] += 1
            signs = continuation[: 3 * level + 1]
            for j, value in enumerate(error):
                signs[phase + j] += value
            q, _ = filtered(continuation, factor, error, filt, phase)
            check_window(signs, phase, period - 1, q)
            require(sum(filt) == 2, 'nonzero boundary-filter evaluation')
            require(sum(q) == 4 - 4 * width, 'both sides of the character boundary')
            count += 1
    require(count == 20, 'complete filtered control grid')
    return count


def small_affine() -> int:
    """Twenty complete affine repairs, with independent division identities."""
    count = 0
    for period in (5, 7, 9, 11, 13):
        phase = 3 * period
        level = phase // 2
        continuation = [
            -1 if j % period == 0 else 1 for j in range(phase + 4 * period + 1)
        ]
        factor = [1] + [0] * (period - 1) + [-1]
        for width in range(1, (period - 1) // 2 + 1):
            half = [1] + [-1] * width
            tail = continuation[phase : phase + level]
            quotient, remainder = divide_unit(tail, half)
            exact_q, exact_r = divmod(fmpz_poly(tail), fmpz_poly(half))
            require(fmpz_poly(quotient) == exact_q, 'independent whole quotient')
            require(fmpz_poly(remainder) == exact_r, 'independent whole remainder')
            streamed, q_height = pulse_remainder(tail, 1, width)
            require(
                trim(streamed) == remainder, 'streamed remainder equals exact division'
            )
            require(q_height == height(quotient), 'streamed exact quotient height')
            padded = remainder + [0] * (width + 1 - len(remainder))
            filt = [0] * period
            for j in range(1, width + 1):
                value = padded[width - j + 1] - padded[width - j]
                filt[period - j] += value
                filt[0] -= value
            require(any(filt), 'nonzero affine control')
            signs = continuation[: 3 * level + 1]
            for j, value in enumerate(half):
                signs[phase + j] += 2 * value
            q, _ = affine(continuation, factor, half, trim(filt), phase)
            check_window(signs, phase, period - 1, q)
            require(all(sum(q) % p for p in (5, 23)), 'both affine literal escapes')
            count += 1
    require(count == 20, 'complete affine control grid')
    return count


def small_delayed() -> int:
    """Every one-error position in three complete two-period controls."""
    count = 0
    for periods in ((5, 7), (7, 11), (11, 13)):
        old_level = sum(p - 1 for p in periods)
        phase = 3 * old_level + 1
        level = phase // 2
        continuation = [
            1 - 2 * sum((j - phase) % p == 0 for p in periods)
            for j in range(3 * level + 1)
        ]
        factor = [1, -1]
        for period in periods:
            factor = multiply(factor, [1] * period)
        for delay in range(1, level):
            if continuation[phase + delay] != 1:
                continue
            signs = continuation[:]
            signs[phase] = 1
            signs[phase + delay] = -1
            count_terms = (level - 1) // delay
            geometric = [0] * level
            for j in range(count_terms + 1):
                geometric[j * delay] = 2 ** (count_terms - j)
            reciprocal = inverse_unit(factor, level)
            tail = signs[phase : phase + level]
            v = multiply(multiply(tail, geometric, level), reciprocal, level)
            evaluation = 2 ** (count_terms + 2)
            q = add([evaluation], multiply(factor, v), -1)
            require(sum(q) == evaluation, 'delayed inverse exact character')
            bound = evaluation + weight(factor) * weight(reciprocal) * weight(geometric)
            require(height(q) <= bound, 'delayed inverse full height')
            check_window(signs, phase, old_level, q)
            count += 1
    require(count == 56, 'complete delayed control grid')
    return count


def rejected_controls() -> None:
    """Reject a nondivisible operator and an omitted boundary condition."""
    period, phase = 3, 8
    signs = [1 if j % period else -1 for j in range(3 * (phase // 2) + 1)]
    signs[phase] *= -1
    factor = multiply([3, -1], [1, 0, 0, -1])
    try:
        normalized(signs, factor, phase)
    except ArithmeticError as error:
        require(str(error) == 'entire common content', 'content rejection reason')
    else:
        raise ArithmeticError('the nondivisible discrepancy was accepted')
    continuation = [-1 if j % 7 == 0 else 1 for j in range(50)]
    filt = [1, 0, 0, 0, 0, 1, 1]  # The correct constant is zero.
    try:
        filtered(continuation, [1] + [0] * 6 + [-1], [2, -2, -2], filt, 21)
    except ArithmeticError as error:
        require(str(error) == 'every boundary equation', 'boundary rejection reason')
    else:
        raise ArithmeticError('the missing boundary equation was accepted')
    try:
        affine(continuation, [1] + [0] * 6 + [-1], [1, -1, -1], [-1, 1], 21)
    except ArithmeticError as error:
        require(str(error) == 'affine boundary target', 'affine rejection reason')
    else:
        raise ArithmeticError('the wrong affine boundary was accepted')


def score_controls() -> None:
    """Compare complete suffix scanning with direct pair enumeration."""
    count = 0
    for size in range(2, 9):
        for word in range(1 << size):
            signs = [1 if word >> j & 1 else -1 for j in range(size)]
            require(
                score_helper.scan(signs)[0]['bound'] == score_helper.brute(signs),
                'complete signed-score small control',
            )
            count += 1
    require(count == 508, 'all binary words of lengths2 through8')


def defect_update_controls() -> None:
    """Check every entry of the proposed defect-position matrix interface."""
    count = 0
    for level in range(2, 9):
        for pattern in (0, 1, 2):
            signs = [
                1 if (j * j + pattern * j + pattern) % 5 < 3 else -1
                for j in range(3 * level + 1)
            ]
            for width in range(level - 1):
                phase = 3 * level - width
                delta = -2 * signs[phase]
                changed = signs[:]
                changed[phase] *= -1
                for i in range(level):
                    for k in range(2 * level + 1):
                        observed = (
                            changed[2 * level + 1 + i - k]
                            - signs[2 * level + 1 + i - k]
                        )
                        expected = (
                            delta
                            if i >= level - width - 1 and k == i - (level - width - 1)
                            else 0
                        )
                        require(
                            observed == expected, 'every defect-update matrix entry'
                        )
                count += 1
    require(count == 84, 'complete defect-position control grid')
    require(3 * 47 + 2 == 143, 'at most three unchanged run components')
    require(1750 * 143 - 231 * (18021 - 142) < 0, 'whole-family changed-run bound')
    require(5 * (2 * 8191 - 6552 - 1) >= 6 * 8191 - 5, 'whole-family surplus bound')


def prime(number: int) -> bool:
    """Complete trial division on the small literal periods."""
    return number >= 2 and all(number % d for d in range(2, math.isqrt(number) + 1))


def large_affine(
    signs: list[int],
    phase: int,
    level: int,
    weight_bound: int,
    inverse_bound: int,
) -> dict[str, int]:
    """Pay the full affine input using thirteen integer registers, not a dense lift."""
    tail = signs[phase : phase + level]
    tail[0] = -255
    tail[1:14] = [1] * 13
    remainder, quotient_height = pulse_remainder(tail, 128, 13)
    require(any(remainder), 'the affine remainder is nonzero')
    padded = [*remainder, 0]
    corrections = [padded[14 - j] - padded[13 - j] for j in range(1, 14)]
    terms = [(0, -sum(corrections))] + [
        (1949 - j, corrections[j - 1]) for j in range(1, 14)
    ]
    require(sum(c for _, c in terms) == 0, 'large affine filter has zero sum')
    boundary = []
    for j in range(1, 14):
        value = sum(c * signs[phase - j - k] for k, c in terms)
        require(value == -2 * corrections[j - 1], 'entire isolated-pulse boundary map')
        boundary.append(value)
    require(
        [-sum(boundary[: 13 - i]) for i in range(13)] == [-2 * c for c in remainder],
        'every coordinate of the large prescribed boundary',
    )
    scale = 3**level
    require(height(remainder) < scale, 'complete integer remainder height')
    require(quotient_height < level * scale, 'complete integer quotient height')
    filter_height = max(abs(c) for _, c in terms)
    filter_weight = sum(abs(c) for _, c in terms)
    require(
        filter_height < 2 * scale and filter_weight < 52 * scale, 'paid affine filter'
    )
    require(max(k for k, _ in terms) + 13 < 186917, 'affine output degrees fit')
    w_height = 2 + 141 * filter_height
    require(w_height < 284 * scale, 'paid W0 height')
    bound_twice = (
        2 * w_height * (1 + weight_bound * inverse_bound)
        + 2 * weight_bound * quotient_height * inverse_bound
        + 255 * weight_bound**2 * filter_weight * inverse_bound**2
    )
    require(bound_twice < 2 * scale * 2**5390, 'full affine reconstruction bound')
    require(3**5 < 2**8 and 2 * level > 5 * 5390, 'fixed rate-two exponential budget')
    require(scale * 2**5390 < 2 ** (2 * level), 'exact final affine exponential bound')
    return {
        'sum': 2,
        'remainder_height_bits': height(remainder).bit_length(),
        'quotient_height_bits': quotient_height.bit_length(),
        'filter_height_bits': filter_height.bit_length(),
        'height_bound_bits': ((bound_twice + 1) // 2).bit_length(),
    }


def large_windows(checker: Checker) -> None:
    """Reconstruct every source letter and all four complete score domains."""
    data = json.loads(INPUT.read_text())
    periods, phase, level = data['periods'], data['N'], data['R']
    require(
        len(periods) == 128 and periods == sorted(set(periods)), '128 literal periods'
    )
    require(all(prime(p) and 1000 < p < 2048 for p in periods), 'literal prime periods')
    old_level = sum(p - 1 for p in periods)
    degree = old_level + 1
    require((old_level, phase, level) == (186916, 560749, 280374), 'exact window sizes')
    require(phase == 3 * old_level + 1 == 2 * level + 1, 'old and new index identities')
    require(
        periods[0] * periods[1] > max(phase, 3 * level - phase),
        'no two pulses coincide anywhere in the entire new window except N',
    )
    require(
        degree <= level and phase >= 2 * old_level + 2, 'degree and jump thresholds'
    )
    require(all(256 % p for p in (5, 23)), 'same-prime first discrepancy units')
    require((phase - 1 + 1) // 2 == level, 'actual N1=N-2 jump level')
    require(phase - 1 - old_level > level, 'post-jump lower bound exceeds window rank')
    weight_bound = 2 * math.prod(periods)
    inverse_bound = 2**127 * math.prod(1 + (level - 1) // p for p in periods)
    require(weight_bound < 2**1409, 'full generator weight bound')
    require(inverse_bound < 2**1279, 'entire truncated reciprocal one-norm bound')
    require(243**250 > 2**1981, 'strict rational enclosure for beta')
    require([row['flips'] for row in data['cases']] == [0, 1, 13], 'all three cases')
    for case in data['cases']:
        flips = case['flips']
        signs = [1] * (3 * level + 1)
        for period in periods:
            for index in range(phase % period, len(signs), period):
                signs[index] -= 2
        require(signs[phase] == -255, 'first simultaneous integer pulse')
        require(
            all(a in (-1, 1) for index, a in enumerate(signs) if index != phase),
            'all other continuation coefficients in the full window are signs',
        )
        require(
            all(signs[phase + j] == 1 for j in range(1, flips + 1)), 'literal flips'
        )
        signs[phase] = 1
        for j in range(1, flips + 1):
            signs[phase + j] = -1
        require(all(a in (-1, 1) for a in signs), 'entire actual sign prefix')
        error = [256] + [-2] * flips
        if flips == 0:
            bound = 256 + weight_bound * inverse_bound
            require(
                bound < 2**2689 < 2**level, 'normalized paid height at the new level'
            )
            evaluation = 256
        else:
            terms = case['filter']
            require(
                len({j for j, _ in terms}) == len(terms), 'distinct filter positions'
            )
            require(all(j >= 0 and c != 0 for j, c in terms), 'literal filter support')
            filter_degree = max(j for j, _ in terms)
            filter_height = max(abs(c) for _, c in terms)
            filter_weight = sum(abs(c) for _, c in terms)
            filter_sum = sum(c for _, c in terms)
            require(filter_degree + flips < degree, 'entire low-degree filter chart')
            for t in range(1, flips + 1):
                require(
                    sum(c * signs[phase - t - j] for j, c in terms) == 0,
                    'every exact boundary equation of the supplied filter',
                )
            require(filter_sum == 2, 'the filter itself escapes both primes')
            require(32510 % 256 != 0, 'the second discrepancy destroys common content')
            bound = (
                weight(error) * filter_height * (1 + weight_bound * inverse_bound)
                + 255 * weight_bound**2 * filter_weight * inverse_bound**2
            )
            exponent = 5386 if flips == 1 else 5390
            require(bound < 2**exponent < 2**level, 'paid full reconstruction bound')
            evaluation = sum(error) * filter_sum
        if flips < 13:
            require(
                all(evaluation % p for p in (5, 23)), 'same-prime actual integer escape'
            )
        else:
            require(sum(error) == 230 and evaluation == 460, 'trapped error character')
            require(
                all(error[0] % p and sum(error) % p == 0 for p in (5, 23)),
                'both hypotheses of the whole-family primitive-content obstruction',
            )
        result, longest = score_helper.scan(signs[1:])
        require(
            result['bound'] == case['score_numerator'] < 25 * level,
            'complete low score',
        )
        require(
            longest == case['longest_signed_agreement'], 'complete longest agreement'
        )
        i, lag, length, sigma = result['i'], result['k'], result['R'], result['sigma']
        require(
            i >= 1 and lag >= 1 and i + lag + length - 1 <= 3 * level, 'attainer domain'
        )
        require(
            all(signs[i + t] == sigma * signs[i + lag + t] for t in range(length)),
            'literal attaining comparison',
        )
        checker.check(
            f'complete qualifying pulse successor with {flips} later flips', True
        )
        print(
            json.dumps(
                {
                    'flips': flips,
                    'score': result,
                    'longest': longest,
                    'sum': evaluation,
                    'height_bound_bits': bound.bit_length(),
                },
                sort_keys=True,
            )
        )
        if flips == 13:
            repaired = large_affine(signs, phase, level, weight_bound, inverse_bound)
            checker.check(
                'same thirteen-change window has a paid affine sum-two selector', True
            )
            print(json.dumps({'affine_repair': repaired}, sort_keys=True))
        del signs
        gc.collect()
    case = data['late_flip_control']
    positions = case['positions']
    require(
        len(positions) == 13 and positions == sorted(set(positions)), 'literal late set'
    )
    require(min(positions) > 0 and max(positions) < level, 'all late changes fit')
    signs = [1] * (3 * level + 1)
    for period in periods:
        for index in range(phase % period, len(signs), period):
            signs[index] -= 2
    tail = signs[phase : phase + level]
    require(
        all(tail[j] == 1 for j in positions), 'every late change is a real sign flip'
    )
    signs[phase] = 1
    for j in positions:
        signs[phase + j] = -1
    require(all(a in (-1, 1) for a in signs), 'fourth entire sign window')
    modulus = case['obstruction_prime']
    require(modulus == 5, 'fixed exact obstruction field')
    reduced_c = nmod_poly([1], modulus)
    for period in periods:
        reduced_c *= nmod_poly([1] * period, modulus)
    half = [0] * level
    half[0] = 128
    for j in positions:
        half[j] = -1
    reduced_j = nmod_poly(half, modulus)
    require(
        reduced_j.degree() > reduced_c.degree(),
        'degree hypothesis of affine obstruction',
    )
    remainder = nmod_poly(tail, modulus) % reduced_j
    obstruction = (2 * reduced_c * remainder) % reduced_j
    witness_degree = case['obstruction_degree']
    require(witness_degree == reduced_c.degree() == 186916, 'exact obstruction degree')
    require(
        int(obstruction[witness_degree]) == case['obstruction_residue'] == 3,
        'nonzero whole-affine-family obstruction coefficient',
    )
    require(2 * min(positions) >= level, 'all products of two late errors vanish')
    bound = 32768 + 141 * weight_bound * inverse_bound
    require(bound < 2**2696 < 2**level, 'paid late inverse reconstruction')
    require(all(32768 % p for p in (5, 23)), 'both late direct escapes')
    result, longest = score_helper.scan(signs[1:])
    require(
        result['bound'] == case['score_numerator'] < 25 * level, 'fourth complete score'
    )
    require(
        longest == case['longest_signed_agreement'], 'fourth complete longest agreement'
    )
    checker.check('qualified whole-affine obstruction and paid late-error repair', True)
    print(
        json.dumps(
            {
                'late_flips': positions,
                'score': result,
                'longest': longest,
                'sum': 32768,
                'height_bound_bits': bound.bit_length(),
                'obstruction_degree': witness_degree,
                'obstruction_residue': int(obstruction[witness_degree]),
            },
            sort_keys=True,
        )
    )


def main() -> int:
    """Run exactly the declared finite coverage, with no cached success input."""
    args = evidence_parser(__doc__).parse_args()
    sys.stdout.reconfigure(line_buffering=True)
    checker = Checker()
    started = time.monotonic()
    try:
        small_normalized()
        checker.check(
            '240 complete normalized constructions, both parities and primes', True
        )
        small_filtered()
        checker.check(
            '20 complete filtered constructions, including trapped evaluations', True
        )
        small_affine()
        checker.check(
            '20 complete affine repairs and independent exact divisions', True
        )
        small_delayed()
        checker.check(
            '56 complete delayed inverse constructions at every valid position', True
        )
        rejected_controls()
        checker.check(
            'nondivisible operator and incorrect zero/affine boundaries are rejected',
            True,
        )
        score_controls()
        checker.check('508 complete binary signed-score controls', True)
        defect_update_controls()
        checker.check(
            '84 complete defect-position matrix controls and qualification bounds', True
        )
        if args.quick:
            print(
                'QUICK: the four enlarged windows and their qualifications are not checked'
            )
        else:
            large_windows(checker)
        print(
            json.dumps(
                {
                    'seconds': time.monotonic() - started,
                    'peak_rss_mib': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
                    / (2**20 if sys.platform == 'darwin' else 2**10),
                },
                sort_keys=True,
            )
        )
    except (ArithmeticError, ValueError, TypeError, KeyError, OSError) as error:
        checker.check('all declared mathematical obligations', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
