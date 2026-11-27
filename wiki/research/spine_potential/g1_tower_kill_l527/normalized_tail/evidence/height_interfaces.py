# evidence: entry
"""Exact finite controls for recurrence-sensitive height interfaces.

Rebuilds actual reset/deflation identities, 561 complete-window kernels,
six shorter-window Thue pairs, 21 reset-index Pade identities, 64 cycle
prefixes and ten real-shadow enclosures. Uses exact integers, fractions
and python-flint; all inputs are specified here. No saved output is read.
Run with uv run --no-sync python -O and this path. The full domain takes
less than a minute on ordinary hardware. No H1 supplier, shortest-vector
minimum or asymptotic height estimate is certified by these finite tests.
"""

from __future__ import annotations

import json
from fractions import Fraction
from math import gcd, lcm
from pathlib import Path

from flint import fmpq, fmpq_mat
from util.harness import CHECKER, check

from tools import evidence_parser


def depth(j: int) -> int:
    """Return the stated bounded-noise Thue depth."""
    return 1 + (j + 2) // 3 + j.bit_count() % 2


def valuation(number: int) -> int:
    """Return the exact dyadic valuation, refusing zero or negative inputs."""
    check(number > 0, 'positive finite valuation input')
    return (number & -number).bit_length() - 1


def odd_data(
    seed: int, a: int = 3, eta: int = 1, count: int = 32
) -> list[tuple[int, int, int, int]]:
    """Return odd states, even counts, integral deflations and deposits."""
    state, evens, records = seed, 0, []
    initial = (a - 2) * seed + eta
    previous_even, previous_deflation = 0, None
    while len(records) < count:
        if state % 2 == 0:
            check(state > 0, 'positive actual state before an even step')
            state //= 2
            evens += 1
            continue
        numerator = (1 << evens) * ((a - 2) * state + eta)
        check(numerator % 2 == 0, 'deflated coefficient is integral')
        coefficient = numerator // 2
        deposit = eta * ((1 << evens) - (1 << previous_even))
        predecessor = initial if previous_deflation is None else a * previous_deflation
        check(2 * coefficient == predecessor + deposit, 'deflation recurrence')
        records.append((state, evens, coefficient, deposit))
        previous_even, previous_deflation = evens, coefficient
        state = (a * state + eta) // 2
    return records


def kernel(coefficients: list[int], n: int, order: int) -> list[list[fmpq]]:
    """Full rational kernel of P*f-B modulo q**order, both degrees <=n."""
    rows = [
        [coefficients[k - i] if k >= i else 0 for i in range(n + 1)]
        + [-int(k == i) for i in range(n + 1)]
        for k in range(order)
    ]
    matrix = fmpq_mat(rows)
    reduced, rank = matrix.rref()
    width = 2 * n + 2
    pivots = [next(j for j in range(width) if reduced[i, j]) for i in range(rank)]
    basis = []
    for free in range(width):
        if free in pivots:
            continue
        vector = [fmpq(int(j == free)) for j in range(width)]
        for i, pivot in enumerate(pivots):
            vector[pivot] = -reduced[i, free]
        check(
            not any((matrix * fmpq_mat([vector]).transpose()).entries()),
            'returned Pade vector satisfies every coefficient equation',
        )
        basis.append(vector)
    check(len(basis) + rank == width, 'complete rational kernel dimension')
    return basis


def image(vector: list[fmpq], n: int, a: int = 3) -> list[fmpq]:
    """Evaluate the pair at 2/a, clearing the common odd denominator a**n."""
    return [
        sum(
            (vector[offset + i] * 2**i * a ** (n - i) for i in range(n + 1)),
            fmpq(0),
        )
        for offset in (0, n + 1)
    ]


def deflation_controls() -> list[dict[str, int]]:
    """Check actual-bank translation, minor signs and seven root windows."""
    reports = []
    for seed in (1, 7, 27, 31, 63, 127):
        data = odd_data(seed, count=50)
        initial_depth = valuation(seed + 1)
        bank = (seed + 1) // (1 << initial_depth)
        odd_clock, value_clock, intercept, resets = 0, 0, 0, 0
        while odd_clock < len(data):
            state, evens, coefficient, _ = data[odd_clock]
            run_depth = valuation(state + 1)
            form_value = 3**odd_clock * bank + intercept
            check(
                (form_value << initial_depth) == (coefficient << (odd_clock + 1)),
                'deflation uses the original integer bank',
            )
            check(
                value_clock == evens + run_depth - initial_depth + odd_clock,
                'reset-clock translation',
            )
            check(
                valuation(coefficient) == evens + run_depth - 1,
                'reset coefficient valuation',
            )
            resets += 1
            if odd_clock + run_depth >= len(data):
                break
            next_state, next_evens, _, _ = data[odd_clock + run_depth]
            gap = next_evens - evens
            next_depth = valuation(next_state + 1)
            intercept = 3**run_depth * intercept + ((1 << gap) - 1) * (1 << value_clock)
            odd_clock += run_depth
            value_clock += gap + next_depth
        for k in range(1, len(data) - 1):
            before, current, after = (data[i][2] for i in (k - 1, k, k + 1))
            deposit, next_deposit = data[k][3], data[k + 1][3]
            if deposit > 0 and next_deposit == 0:
                minor = before * after - current**2
                check(
                    2 * minor == -deposit * current and minor < 0,
                    'positive deposit followed by a zero forces a negative minor',
                )
        reports.append({'seed': seed, 'resets': resets})
    data = odd_data(27, count=4)
    check([row[2] for row in data] == [14, 21, 32, 48], 'seed-27 coefficients')
    check(data[1][2] * data[3][2] - data[2][2] ** 2 == -16, 'seed-27 minor')
    for a, eta, seed in ((3, -1, 17), (5, 1, 7)):
        data = odd_data(seed, a, eta, count=20)
        for k in range(1, len(data) - 1):
            if data[k + 1][3] == 0:
                minor = data[k - 1][2] * data[k + 1][2] - data[k][2] ** 2
                check(
                    2 * minor == -data[k][3] * data[k][2], 'sign/multiplier transport'
                )
        reports.append({'a': a, 'eta': eta, 'seed': seed, 'odd_steps': len(data)})
    for seed, n, order in (
        (27, 1, 4),
        (27, 2, 5),
        (27, 4, 7),
        (27, 4, 11),
        (7, 2, 5),
        (31, 4, 9),
        (63, 5, 11),
    ):
        coefficients = [row[3] for row in odd_data(seed, count=order + 1)]
        windows = [
            k
            for k in range(n, order)
            if all(coefficients[j] == 0 for j in range(k - n + 1, k + 1))
        ]
        check(bool(windows), 'actual prefix has a complete zero window')
        basis = kernel(coefficients, n, order)
        images = [image(row, n) for row in basis]
        for p, b in images:
            check(
                not (p or b) or b + (seed + 1) * p != 0,
                'nonzero image avoids actual root',
            )
        rank = fmpq_mat(images).rref()[1] if images else 0
        check(rank <= 1, 'complete-window image rank at most one')
        if seed == 27 and n == 4:
            check(
                len(basis) == (3 if order == 7 else 0),
                'explicit nonempty/empty kernels',
            )
        reports.append(
            {'seed': seed, 'n': n, 'N': order, 'dimension': len(basis), 'rank': rank}
        )
    return reports


def complete_windows() -> list[dict[str, int]]:
    """Rebuild every admitted complete-window case in the finite domain."""
    reports = []
    controls = [(3, 1, seed) for seed in (1, 7, 27, 31, 63, 127)]
    controls += [(3, -1, 17), (5, 1, 7)]
    for a, eta, seed in controls:
        coefficients = [row[3] for row in odd_data(seed, a, eta)]
        for n in range(1, 9):
            for order in range(n + 1, 25):
                windows = [
                    k
                    for k in range(n, order)
                    if all(coefficients[j] == 0 for j in range(k - n + 1, k + 1))
                ]
                if not windows:
                    continue
                k = windows[-1]
                support = [j for j in range(k + 1) if coefficients[j]]
                degree = max(support) if support else 0
                next_deposit = next(
                    (j for j in range(k + 1, order) if coefficients[j]), order
                )
                shift = max(0, order - next_deposit)
                prediction = max(0, n - degree - shift + 1)
                basis = kernel(coefficients, n, order)
                check(len(basis) == prediction, 'complete-window kernel classification')
                images = [image(row, n, a) for row in basis]
                rank = fmpq_mat(images).rref()[1] if images else 0
                check(rank == int(prediction > 0), 'nonempty kernel has rank-one image')
                truncation = sum(
                    (fmpq(coefficients[j] * 2**j, a**j) for j in range(k + 1)),
                    fmpq(0),
                )
                for p, b in images:
                    check(
                        b == truncation * p, 'image equals truncated-source direction'
                    )
                reports.append(
                    {
                        'a': a,
                        'eta': eta,
                        'seed': seed,
                        'n': n,
                        'N': order,
                        'dimension': prediction,
                    }
                )
    check(len(reports) == 561, 'complete actual-prefix domain')
    return reports


def thue_source(length: int) -> list[int]:
    """Construct the odd-index deposit source through the requested order."""
    coefficients = [0] * (length + 1)
    ordinal, j = 0, 0
    while ordinal <= length:
        if j:
            coefficients[ordinal] = 1 << (j - 1)
        ordinal += depth(j)
        j += 1
    return coefficients


def shorter_windows() -> list[dict[str, int]]:
    """Recompute the six primitive shorter-window witnesses."""
    reports = []
    expected = {
        4: (11, 5),
        8: (22, 15),
        12: (31, 25),
        16: (42, 35),
        24: (60, 54),
        32: (80, 83),
    }
    for n, target in expected.items():
        order = 2 * n + 1
        precision = 4 * order + 512
        modulus = 1 << precision
        coefficients = thue_source(precision)
        bank_y = (
            -sum(
                coefficients[j]
                * pow(2, j, modulus)
                * pow(pow(3, j, modulus), -1, modulus)
                for j in range(precision)
            )
            % modulus
        )
        check(bank_y % 4 == 2, 'Thue original-bank chart has depth one')
        bank = bank_y // 2
        basis = kernel(coefficients, n, order)
        candidates = []
        for row in basis:
            p, b = image(row, n)
            if not (p or b):
                continue
            p *= 2
            denominator = lcm(int(p.q), int(b.q))
            slope, intercept = int(p * denominator), int(b * denominator)
            content = gcd(slope, intercept)
            slope, intercept = slope // content, intercept // content
            check(gcd(slope, intercept) == 1, 'complete primitive division')
            value = (slope * bank + intercept) % (1 << (precision - 1))
            value_order = valuation(value)
            height_bits = (abs(slope) + abs(intercept)).bit_length()
            candidates.append((value_order - height_bits, value_order, height_bits))
        check(bool(candidates), 'a finite nonzero shorter-window basis image exists')
        margin, value_order, height_bits = max(candidates)
        check((value_order, height_bits) == target, 'retained shorter-window witness')
        reports.append(
            {
                'n': n,
                'N': order,
                'V': value_order,
                'height_bits': height_bits,
                'margin_lower': margin,
            }
        )
    return reports


def pade_form(r: int, a: int, eta: int) -> dict[str, int]:
    """Compare a homogeneous reset-index pair with the affine determinant."""
    precision = 4 * r**3 + 512
    modulus = 1 << precision
    odd_clock, value_clock, bank, j = 0, 0, 0, 0
    moments, partial_sums = [], [fmpq(0)]
    while value_clock < precision:
        next_clock = odd_clock + depth(j)
        term = eta * (1 << value_clock) * pow(a**next_clock, -1, modulus)
        bank = (bank - term) % modulus
        if j < 2 * r:
            coefficient = fmpq(eta * (1 << value_clock), a**next_clock)
            moments.append(coefficient)
            partial_sums.append(partial_sums[-1] + coefficient)
        odd_clock = next_clock
        value_clock += 1 + depth(j + 1)
        j += 1
    check(len(moments) == 2 * r, 'all reset-index moments supplied')
    matrix = fmpq_mat([[moments[k - i] for i in range(r + 1)] for k in range(r, 2 * r)])
    reduced, rank = matrix.rref()
    check(rank == r, 'tested homogeneous denominator has dimension one')
    pivots = [next(j for j in range(r + 1) if reduced[i, j]) for i in range(r)]
    free = next(j for j in range(r + 1) if j not in pivots)
    q = [fmpq(int(j == free)) for j in range(r + 1)]
    for i, pivot in enumerate(pivots):
        q[pivot] = -reduced[i, free]
    p = [sum((q[i] * moments[k - i] for i in range(k + 1)), fmpq(0)) for k in range(r)]
    check(
        all(
            sum((q[i] * moments[k - i] for i in range(r + 1)), fmpq(0)) == 0
            for k in range(r, 2 * r)
        ),
        'homogeneous Pade tail cancellation',
    )
    slope, intercept = sum(q, fmpq(0)), sum(p, fmpq(0))

    def determinant(x: int) -> fmpq:
        return fmpq_mat(
            [[x + partial_sums[i + j] for j in range(r + 1)] for i in range(r + 1)]
        ).det()

    affine_b = determinant(0)
    affine_a = determinant(1) - affine_b
    check(
        (affine_a or affine_b)
        and (slope or intercept)
        and affine_a * intercept == affine_b * slope,
        'Pade image equals the nonzero unsampled affine-tail direction',
    )
    if r == 2:
        check(q[0] == 0, 'constant-denominator normalization fails at Thue order two')
    denominator = lcm(int(slope.q), int(intercept.q))
    slope, intercept = int(slope * denominator), int(intercept * denominator)
    content = gcd(slope, intercept)
    slope, intercept = slope // content, intercept // content
    value_order = valuation((slope * bank + intercept) % modulus)
    height_bits = (abs(slope) + abs(intercept)).bit_length()
    return {'r': r, 'a': a, 'eta': eta, 'V': value_order, 'height_bits': height_bits}


def cycle_control(n: int) -> dict[str, int]:
    """Check the actual cycle's positive split and necessary error bound."""
    terms = [3**n] + [4**j * 3 ** (n - j - 1) for j in range(n)]
    check(sum(terms) == 4**n, 'actual seed-one prefix sum')
    check(gcd(*terms) == 1 and all(t > 0 for t in terms), 'primitive positive terms')
    height = max(terms)
    if n >= 5:
        check(height == 4 ** (n - 1), 'exact prefix maximum')
        check(
            Fraction(4 ** (4 * n), height) == 2 ** (6 * n + 2),
            'linear error lower bound at epsilon one quarter',
        )
    return {'N': n, 'terms': n + 1, 'height': height}


def real_shadow(j: int) -> dict[str, int | list[str]]:
    """Enclose a real shadow and its rescaled fractional part rationally."""
    end = max(j + 36, 120)
    depths = [depth(k) for k in range(end + 3)]
    term = Fraction(1, 3 ** depths[j])
    total = term
    for k in range(j + 1, end + 1):
        term *= 2 * Fraction(2, 3) ** depths[k]
        total += term
    first_omitted = term * 2 * Fraction(2, 3) ** depths[end + 1]
    ratio = 2 * Fraction(2, 3) ** (1 + (end + 4) // 3)
    check(0 < ratio < 1, 'geometric remainder ratio')
    lower, upper = total, total + first_omitted / (1 - ratio)
    shift = j + depths[j] - depths[0]
    check(shift >= 0, 'integral dyadic rescaling')
    scaled_lower, scaled_upper = lower * 2**shift, upper * 2**shift
    integer = scaled_lower.numerator // scaled_lower.denominator
    check(
        integer == scaled_upper.numerator // scaled_upper.denominator,
        'one certified fractional-part interval',
    )
    lo, hi = scaled_lower - integer, scaled_upper - integer
    check(0 < lower < upper < Fraction(1, 3), 'small reset shadow')
    if j == 12:
        check(
            Fraction(66625340049, 10**11) < lo < hi < Fraction(66625340050, 10**11),
            'retained rescaled-shadow interval',
        )
    return {
        'j': j,
        'depth': depths[j],
        'shift': shift,
        'shadow_bounds': [str(lower), str(upper)],
        'fractional_scaled_bounds': [str(lo), str(hi)],
    }


def main() -> int:
    """Run every stated finite domain and optionally save disposable tables."""
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument(
        '--output', type=Path, help='Optional disposable JSON table path'
    )
    args = parser.parse_args()
    results = {}
    domains = (
        ('deflation', deflation_controls),
        ('complete_windows', complete_windows),
        ('shorter_windows', shorter_windows),
        (
            'reset_pade',
            lambda: [
                pade_form(r, a, eta)
                for a, eta in ((3, 1), (3, -1), (5, 1))
                for r in (1, 2, 3, 4, 6, 8, 10)
            ],
        ),
        ('cycle', lambda: [cycle_control(n) for n in range(1, 65)]),
        (
            'real_shadow',
            lambda: [real_shadow(j) for j in (6, 12, 18, 24, 30, 36, 48, 60, 72, 90)],
        ),
    )
    for name, run in domains:
        results[name] = run()
        print(f'{name}: {len(results[name])} exact cases', flush=True)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(results, indent=2) + '\n')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
