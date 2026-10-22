"""Exact checks of the small orbit box and the linear phase boundary.

From the repository root:
uv run --no-sync python -O wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/integral_lattice/small_box_phase/evidence/main.py

Full deterministic coverage: the two integer tail comparisons at K=2048;
bounded local residuals for B=1,...,12; every positive-cell composition
2<=K<=5, K<A<=2K, and every coefficient vector in {-1,0,1}^K; the
literal L725 decoration (64,65), including its entire rational orbit and
constructed phase separator. Arithmetic is exact integers and fractions.
Dependencies are Python's standard library and tools.Checker. Runtime is
about ten seconds. No source proof is checked, no search for new cycles
is performed, and finite coverage does not prove a uniform exclusion.
"""

from __future__ import annotations

import json
from collections.abc import Iterator, Sequence
from fractions import Fraction
from itertools import combinations, product
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser


def require(ok: bool, message: str) -> None:
    """Enforce a construction precondition also under python -O."""
    if not ok:
        raise ArithmeticError(message)


def numerator(word: Sequence[int]) -> int:
    """Original unit-forcing numerator, by prefix accumulation."""
    rho, power = 0, 1
    for exponent in word:
        rho = 3 * rho + power
        power <<= exponent
    return rho


def compositions(total: int, length: int) -> Iterator[tuple[int, ...]]:
    """Every ordered positive composition, without a letter cutoff."""
    for cuts in combinations(range(1, total), length - 1):
        ends = (0, *cuts, total)
        yield tuple(ends[i + 1] - ends[i] for i in range(length))


def matrix(word: Sequence[int]) -> list[list[int]]:
    """Edge order: -3 on the source, 2**e on the next state."""
    length = len(word)
    rows = [[0] * length for _ in word]
    for i, exponent in enumerate(word):
        rows[i][i] -= 3
        rows[i][(i + 1) % length] += 1 << exponent
    return rows


def inverse(rows: Sequence[Sequence[int]]) -> list[list[Fraction]]:
    """Independent exact Gaussian inverse for the small matrix checks."""
    length = len(rows)
    work = [
        [Fraction(x) for x in row] + [Fraction(i == j) for j in range(length)]
        for i, row in enumerate(rows)
    ]
    for j in range(length):
        pivot = next((i for i in range(j, length) if work[i][j]), None)
        require(pivot is not None, 'Singular edge matrix.')
        if pivot is None:
            raise ArithmeticError('Unreachable singular pivot.')
        work[j], work[pivot] = work[pivot], work[j]
        diagonal = work[j][j]
        work[j] = [entry / diagonal for entry in work[j]]
        for i in range(length):
            if i == j:
                continue
            factor = work[i][j]
            work[i] = [x - factor * y for x, y in zip(work[i], work[j], strict=True)]
    return [row[length:] for row in work]


def divided_mod(value: int, exponent: int, modulus: int) -> int:
    """Divide by a small power of two modulo an odd integer, exactly."""
    denominator = 1 << exponent
    correction = (-value * pow(modulus, -1, denominator)) % denominator
    return ((value + modulus * correction) >> exponent) % modulus


def affine_prefixes(word: Sequence[int], modulus: int) -> tuple[list[int], list[int]]:
    """Prefix slopes and phases, including the terminal prefix."""
    slopes, phases = [1 % modulus], [0]
    for exponent in word:
        slopes.append(divided_mod(3 * slopes[-1], exponent, modulus))
        phases.append(divided_mod(3 * phases[-1] + 1, exponent, modulus))
    return slopes, phases


def check_threshold_and_lifting(checker: Checker, controls: dict) -> None:
    """Check the exact bases for the tail proof and the finite lifting box."""
    k = controls['threshold']
    checker.check(
        'tail base and monotone ratio',
        k == 2048 and (1 << 35) * k**44 * 3**k < 4**k and 3 * (k + 1) ** 44 < 4 * k**44,
    )
    count, bounded, exact = 0, True, True
    for bound in range(1, controls['residual_bound_max'] + 1):
        modulus = 6 * bound * bound + 1
        for x in range(1, bound + 1, 2):
            for y in range(1, bound + 1, 2):
                for exponent in range(1, (3 * bound + 1).bit_length()):
                    if (1 << exponent) > 3 * bound + 1:
                        continue
                    residual = (1 << exponent) * y - 3 * x - 1
                    bounded &= abs(residual) < 3 * bound * bound + bound < modulus
                    if residual % modulus == 0:
                        value = 3 * x + 1
                        exact &= residual == 0 and (value & -value) == 1 << exponent
                    count += 1
    checker.check(
        'all 788 bounded residuals and exact valuation implications',
        count == 788 and bounded and exact,
    )
    c = controls['missing_exponent_cutoff']
    residual = (1 << c['exponent']) * c['y'] - 3 * c['x'] - 1
    checker.check(
        'exponent-cutoff mutation has a nonzero divisible residual',
        c['modulus'] > 6 * c['bound'] ** 2
        and c['x'] == c['y'] == c['bound'] == 1
        and residual == c['residual'] == 28
        and residual % c['modulus'] == 0
        and (1 << c['exponent']) > 3 * c['bound'] + 1,
    )


def check_small_lattices(checker: Checker, controls: dict) -> None:
    """Compare coefficient kernels with an independently inverted matrix."""
    words = vectors = splits = 0
    closure = kernels = quotient = rows_ok = arcs = True
    proper_gcd = integral = False
    for length in range(controls['minimum_length'], controls['maximum_length'] + 1):
        for total in range(length + 1, 2 * length + 1):
            delta = (1 << total) - 3**length
            if delta <= 0:
                continue
            for word in compositions(total, length):
                words += 1
                rho = numerator(word)
                common = gcd(delta, rho)
                denominator = delta // common
                proper_gcd |= 1 < common < delta
                integral |= denominator == 1
                slopes, phases = affine_prefixes(word, common)
                full_slopes, _ = affine_prefixes(word, delta)
                closure &= (slopes[-1], phases[-1]) == (1 % common, 0)
                mat = matrix(word)
                inv = inverse(mat)
                states = [sum(row) for row in inv]
                rows_ok &= states[0] == Fraction(rho, delta)
                rows_ok &= all(
                    (1 << e) * states[(i + 1) % length] == 3 * states[i] + 1
                    for i, e in enumerate(word)
                )
                scaled = [
                    [delta * inv[j][i] for j in range(length)] for i in range(length)
                ]
                require(
                    all(x.denominator == 1 for row in scaled for x in row),
                    'Adjugate scaling failed.',
                )
                adjoint = [[int(x) for x in row] for row in scaled]
                # g times the first coordinate represents a class of exact order q.
                column = [common * row[0] for row in adjoint]
                order = delta // gcd(delta, *column)
                quotient &= order == denominator
                for ell in product((-1, 0, 1), repeat=length):
                    vectors += 1
                    z = [
                        sum(x * y for x, y in zip(row, ell, strict=True))
                        for row in adjoint
                    ]
                    in_rows = all(value % delta == 0 for value in z)
                    in_kernel = (
                        sum(x * y for x, y in zip(ell, full_slopes[:-1], strict=True))
                        % delta
                        == 0
                    )
                    in_g_kernel = (
                        sum(ell[i] * slopes[i] for i in range(length)) % common == 0
                    )
                    kernels &= in_rows == in_kernel
                    quotient &= in_g_kernel == all(
                        denominator * value % delta == 0 for value in z
                    )
                    if in_rows:
                        phase = sum(ell[i] * phases[i] for i in range(length)) % common
                        evaluation = sum(ell[i] * states[i] for i in range(length))
                        rows_ok &= evaluation.denominator == 1
                        rows_ok &= phase == int(evaluation) % common
                        rows_ok &= evaluation == Fraction(sum(z), delta)
                        radius = states[0] * abs(ell[0]) + max(states) * sum(
                            abs(c) for c in ell[1:]
                        )
                        rows_ok &= (
                            min(phase, common - phase) <= abs(evaluation) <= radius
                        )
                for j in range(1, length):
                    splits += 1
                    first, second = word[:j], word[j:]
                    p, r = 1 << sum(first), 3**j
                    pp, rr = 1 << sum(second), 3 ** (length - j)
                    arcs &= r * rr - p * pp == -delta
                    arcs &= p * states[j] - r * states[0] == numerator(first)
                    arcs &= pp * states[0] - rr * states[j] == numerator(second)
    checker.check(
        'complete 305-word and 61047-coefficient coverage',
        words == controls['words'] == 305
        and vectors == controls['coefficient_vectors'] == 61047,
    )
    checker.check(
        'proper original gcd and integral controls both represented',
        proper_gcd and integral,
    )
    checker.check('all affine prefix and closing congruences', closure)
    checker.check('edge-row lattice equals full-conductor annihilator', kernels)
    checker.check('quotient exponent and a generator of exact order Delta/g', quotient)
    checker.check('all integral row evaluations retain their small phase', rows_ok)
    checker.check(
        'every two-arc determinant and exact phase equation',
        splits == controls['proper_splits'] == 1124 and arcs,
        f'splits={splits}, identities={arcs}',
    )


def check_large_separator(checker: Checker, control: dict) -> None:
    """Reconstruct the literal word and every coordinate of its certificate."""
    p, r = control['decoration_periods']
    require(p >= 8 and r >= 8 and gcd(p, r) == 1, 'Invalid decoration parameters.')
    blocks = 2 * p * r
    decoration = [
        int((j % 2 == 0 and (j // 2) % p == 0) or (j % 2 == 1 and (j // 2) % r == 0))
        for j in range(blocks)
    ]
    word = [
        e
        for j in range(blocks)
        for e in (2, 1, 2 + decoration[(j + 1) % blocks] - decoration[j])
    ]
    k, a = len(word), sum(word)
    delta, rho = (1 << a) - 3**k, numerator(word)
    common = gcd(delta, rho)
    q = delta // common
    displayed = Fraction(29, 2) * (
        Fraction(1, 5)
        + Fraction(27 ** (2 * p - 1), 32 ** (2 * p) - 27 ** (2 * p))
        + Fraction(32 * 27 ** (2 * r - 2), 32 ** (2 * r) - 27 ** (2 * r))
    )
    checker.check(
        'literal L725 word and independent geometric numerator',
        (k, a) == (control['length'], control['exponent_sum'])
        and k < a < 2 * k
        and set(word) == {1, 2, 3}
        and Fraction(rho, delta) == displayed,
    )
    checker.check(
        'original gcd, denominator, and required coprimality',
        common.bit_length() == control['gcd_bits']
        and q.bit_length() == control['denominator_bits']
        and q > 1
        and gcd(q, common) == 1,
    )
    require(gcd(q, common) == 1, 'This certificate requires gcd(q,g)=1.')
    states, value = [], rho // common
    first = value
    for exponent in word:
        states.append(value)
        total = 3 * value + q
        require(total % (1 << exponent) == 0, 'Nonintegral denominator clearing.')
        value = total >> exponent
    cut = min(range(k), key=states.__getitem__)
    word, states = word[cut:] + word[:cut], states[cut:] + states[:cut]
    checker.check(
        'all rational orbit rows, closure and minimum rotation',
        value == first
        and cut == control['minimum_rotation']
        and numerator(word) == common * states[0]
        and all(x > 0 and x % 2 == 1 and gcd(x, q) == 1 for x in states),
    )
    height = (1 << 11) * k**15
    box = Fraction(height * 3**k, 1 << k)
    checker.check(
        'original real orbit fits the small box below sqrt(g/6)',
        q <= states[0] < q * height
        and max(states) < q * box
        and 6 * box**2 < common
        and all((1 << e) <= 3 * box + 1 for e in word),
    )
    z, inverse_three = [1], pow(3, -1, q)
    for exponent in word[:-1]:
        z.append(((z[-1] << exponent) * inverse_three) % q)
    coefficients = []
    for i in range(k):
        entry = (z[i - 1] << word[i - 1]) - 3 * z[i]
        require(entry % q == 0, 'Adjoint kernel failed at an original edge.')
        coefficients.append(entry // q)
    total = sum(z)
    slopes, phases = affine_prefixes(word, common)
    slope = sum(c * slopes[i] for i, c in enumerate(coefficients)) % common
    phase = sum(c * phases[i] for i, c in enumerate(coefficients)) % common
    distance = min(phase, common - phase)
    radius = height * abs(coefficients[0]) + box * sum(abs(c) for c in coefficients[1:])
    ceiling = (radius.numerator + radius.denominator - 1) // radius.denominator
    checker.check(
        'constructed coefficient norm and extrema',
        (sum(abs(c) for c in coefficients), min(coefficients), max(coefficients))
        == (
            control['coefficient_l1'],
            control['coefficient_min'],
            control['coefficient_max'],
        ),
    )
    checker.check(
        'complete original slope and phase pairings',
        (slopes[-1], phases[-1], slope) == (1, 0, 0)
        and (q * phase - total) % common == 0,
    )
    checker.check(
        'nontrivial denominator is spent in the coefficient construction',
        total % q != 0
        and sum(c * x for c, x in zip(coefficients, states, strict=True)) == total,
    )
    bound = sum((1 << e) + 3 for e in word)
    checker.check(
        'proved phase lower bound and sufficient radius comparison',
        distance >= Fraction(common - total, q)
        and Fraction(common, q) > k + box * bound
        and sum(abs(c) for c in coefficients) < bound,
    )
    checker.check(
        'strict actual phase separation with retained bit lengths',
        distance > radius
        and distance.bit_length() == control['phase_distance_bits']
        and ceiling.bit_length() == control['radius_ceiling_bits'],
    )
    # This form is an original row. It is a negative control for interpreting
    # a large modulus or a successful saturated form as a uniform exclusion.
    row = [-3, 1 << word[0]]
    row_phase = (row[0] * phases[0] + row[1] * phases[1]) % common
    checker.check(
        'unit edge cannot be mistaken for a phase separator',
        row_phase == 1
        and min(row_phase, common - row_phase) <= 3 * height + (1 << word[0]) * box,
    )
    # A repeated trivial orbit meets the large-modulus and height comparisons.
    # It is intentionally nonprimitive and outside the nontrivial target.
    trivial = (2,) * 2048
    trivial_delta = 4**2048 - 3**2048
    trivial_height = (1 << 11) * 2048**15
    trivial_box = Fraction(trivial_height * 3**2048, 1 << 2048)
    checker.check(
        'repeated trivial control is retained, never excluded',
        numerator(trivial) == trivial_delta
        and 6 * trivial_box**2 < trivial_delta
        and trivial_height >= 1
        and trivial_box >= 1,
    )


def main() -> int:
    """Run the complete declared evidence and propagate failure."""
    evidence_parser(__doc__, quick=False).parse_args()
    controls = json.loads(
        (Path(__file__).parent / 'assets' / 'controls.json').read_text()
    )
    checker = Checker()
    check_threshold_and_lifting(checker, controls)
    check_small_lattices(checker, controls['matrix_box'])
    check_large_separator(checker, controls['large_gcd'])
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
