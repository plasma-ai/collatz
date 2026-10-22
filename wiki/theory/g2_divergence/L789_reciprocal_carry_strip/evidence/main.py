"""L789 finite controls; the universal assertions are proved in _proof.md.

Run from the repository root with uv run --no-sync python <this path>.
Stdlib exact integers/Fraction and tools.Checker; no files written.
Both modes run the full scope: local-cell exhaustion, 64 exponent cells on
eight 129-bit inputs, seven compatible ladder pairs at both signs through
257 digits, the prescribed first-pair split BEFORE larger tests, and
bounded-height wall controls at rows 0..8, columns 64..95, q=8,16,32.
Only the first pair checks the original source shift. Later source anchors
are compatible canonical anchors, not asserted transports of old windows.
Expected runtime is a few seconds. No evidence here proves a window floor,
unbounded-row frame rule, fixed-size transducer, or orbit inventory.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product
from math import gcd
from time import perf_counter

from tools import Checker, evidence_parser

from util.strip import (
    add_cell,
    add_streams,
    bits_value,
    correction_bits,
    division_free_det,
    integer_bits,
    rational_digits,
    reciprocal_strip,
    require,
    third_cell,
    toeplitz,
    valuation_symbol,
    wall_symbol,
)


RUNGS = ((5, 3), (8, 5), (19, 12), (27, 17), (46, 29), (65, 41), (84, 53), (149, 94))


def rational_det(matrix: list[list[int]]) -> int:
    """Disjoint determinant control by Gaussian elimination over Q."""
    a = [[Fraction(x) for x in row] for row in matrix]
    answer = Fraction(1)
    for column in range(len(a)):
        pivot_row = next((i for i in range(column, len(a)) if a[i][column]), None)
        if pivot_row is None:
            return 0
        if pivot_row != column:
            a[column], a[pivot_row] = a[pivot_row], a[column]
            answer = -answer
        pivot = a[column][column]
        answer *= pivot
        for i in range(column + 1, len(a)):
            ratio = a[i][column] / pivot
            for j in range(column, len(a)):
                a[i][j] -= ratio * a[column][j]
    require(answer.denominator == 1, 'integer determinant had a denominator')
    return answer.numerator


def first_pair(checks: Checker) -> None:
    """Always run before grids or wall scans; both prescribed columns/signs."""
    for sigma, original, g, b, expected in (
        (1, 5, 4, 2201, ((1, 1), (1, 0))),
        (-1, 8, 9, 4952, ((0, 0), (0, 1))),
    ):
        length = 77
        source = rational_digits(original, 13, length + 19)[19:]
        correction = correction_bits((8, 5), (19, 12), sigma, length)
        output, carries = add_streams(source, correction)
        states = tuple((correction[n], carries[n]) for n in (64, 76))
        require(states == expected and states[0] != states[1], 'first split failed')
        require(source == rational_digits(g, 13, length), 'source shift +19 failed')
        require(output == rational_digits(b, 7153, length), 'target control disagrees')
        require(
            Fraction(-g, 13) + Fraction(-sigma, 13 * 7153) == Fraction(-b, 7153),
            'ordinary-rational anchor identity failed',
        )
        print(
            {
                'first_pair_sign': sigma,
                'states_at_64_76': states,
                'source_at_83_95': [source[n] for n in (64, 76)],
                'target_at_64_76': [output[n] for n in (64, 76)],
            }
        )
        checks.check(f'prescribed first collision separated, sign {sigma:+d}', True)
        wrong = [(s + d) % 2 for s, d in zip(source, correction)]
        checks.check(
            f'mutation: deleting final carry fails, sign {sigma:+d}', wrong != output
        )


def local_cells(checks: Checker) -> None:
    for bit, carry in product(range(2), range(3)):
        out, new = third_cell(bit, carry)
        require(3 * out + carry == bit + 2 * new, 'division relation')
        require(
            sum(3 * w + carry == bit + 2 * c for w in range(2) for c in range(3)) == 1,
            'division uniqueness',
        )
    for left, right, carry in product(range(2), repeat=3):
        out, new = add_cell(left, right, carry)
        require(left + right + carry == out + 2 * new, 'addition relation')
    checks.check('all six division and eight addition cell inputs', True)


def exponent_grid(checks: Checker) -> None:
    length = 129
    inputs = [integer_bits(v, length) for v in (-17, -1, 0, 1, 3, 19)]
    inputs.extend(
        [
            [int(n % 5 in (0, 2, 3)) for n in range(length)],
            [int(n.bit_count() % 2) for n in range(length)],
        ]
    )
    cases = 0
    for a in range(1, 9):
        for k in range(8):
            denominator = 3**k - 2**a  # Independent control only.
            for bits in inputs:
                output = reciprocal_strip(a, k, bits)
                x = u = 0
                for n, (out, bit) in enumerate(zip(output, bits), start=1):
                    x += out << (n - 1)
                    u += bit << (n - 1)
                    require(
                        (denominator * x - u) % (1 << n) == 0,
                        f'prefix reciprocal identity at {(a, k, n)}',
                    )
                modulus = 1 << length
                require(
                    x == bits_value(bits) * pow(denominator, -1, modulus) % modulus,
                    'independent odd-unit modular inverse disagrees',
                )
                cases += 1
    checks.check('64 exponent cells x 8 inputs, all 129 prefixes', cases == 512)


def compatible_rungs(checks: Checker) -> None:
    cases = 0
    length = 257
    for source, target in zip(RUNGS, RUNGS[1:]):
        e0, e1 = (3**k - 2**a for a, k in (source, target))
        p, q = abs(e0), abs(e1)
        require(gcd(p, q) == 1, 'non-coprime pinned conductors')
        eta = 1 if e0 * e1 > 0 else -1
        for sigma in (1, -1):
            g = -sigma * pow(q, -1, p) % p
            b, remainder = divmod(g * q + sigma, p)
            require(remainder == 0 and 0 < b < q, 'canonical anchor failed')
            correction = correction_bits(source, target, -sigma * eta, length)
            output, _ = add_streams(rational_digits(g, p, length), correction)
            require(output == rational_digits(b, q, length), 'rung output mismatch')
            require(b == sigma * pow(p, -1, q) % q, 'target anchor mismatch')
            cases += 1
        # General signed-lift variant, not a canonical +/-3^beta assertion.
        for h in (-27, 0, 81):
            correction = correction_bits(source, target, -h * eta, length)
            modulus = 1 << length
            require(
                bits_value(correction) == -h * pow(p * q, -1, modulus) % modulus,
                'general integer h correction mismatch',
            )
    checks.check('seven compatible rung pairs, both signs, 257 digits', cases == 14)
    checks.check('general h=-27,0,81 correction at all seven pairs', True)


def wall_controls(checks: Checker) -> None:
    # Small exhaustive controls include singular, even and negative determinants.
    count = 0
    for m in range(4):
        for segment in product(range(2), repeat=2 * m + 1):
            matrix = toeplitz(list(segment))
            exact = rational_det(matrix)
            require(division_free_det(matrix, 256) == exact % 256, 'small determinant')
            require(
                wall_symbol(list(segment), 3, 1) == valuation_symbol(exact, 1),
                'exact-zero symbol at low output precision',
            )
            count += 1
    checks.check('170 exhaustive binary Toeplitz controls through row 3', count == 170)
    for sigma, original, b, row8 in ((1, 5, 2201, (41, 15)), (-1, 8, 4952, (30, 8))):
        length = 104
        source = rational_digits(original, 13, length + 19)[19:]
        correction = correction_bits((8, 5), (19, 12), sigma, length)
        output, _ = add_streams(source, correction)
        independent = rational_digits(b, 7153, length)
        require(output == independent, 'wall digit input mismatch')
        for m in range(9):
            for n in range(64, 96):
                segment = output[n - m : n + m + 1]
                exact = rational_det(toeplitz(independent[n - m : n + m + 1]))
                for q in (8, 16, 32):
                    require(
                        wall_symbol(segment, 8, q) == valuation_symbol(exact, q),
                        f'bounded-height alphabet mismatch {(sigma, m, n, q)}',
                    )
        require(
            tuple(rational_det(toeplitz(output[n - 8 : n + 9])) for n in (64, 76))
            == row8,
            'inherited row-eight witness mismatch',
        )
    checks.check(
        'bounded-height decoder: both signs, rows 0..8, columns [64,96), q=8,16,32',
        True,
        '576 integer determinants, 1728 valuation symbols',
    )


def main() -> int:
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    started = perf_counter()
    try:
        first_pair(checks)
        local_cells(checks)
        exponent_grid(checks)
        compatible_rungs(checks)
        wall_controls(checks)
    except (ValueError, ArithmeticError, TypeError) as error:
        checks.check(
            'complete finite instrument', False, f'{type(error).__name__}: {error}'
        )
    print(f'Elapsed seconds: {perf_counter() - started:.3f}')
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
