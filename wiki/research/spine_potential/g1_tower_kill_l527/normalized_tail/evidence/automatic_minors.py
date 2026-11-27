# evidence: entry
"""Finite column-stability and nonunit-tail tests for automatic constant minors.

Run from the repository root. No assets; python-flint; several seconds.
All reported local invariants are below the working precision. No all-order
cutoff or tail saturation bound is inferred from these finite checks.
"""

from __future__ import annotations

from flint import fmpq, fmpq_mat, fmpz_mat, nmod_mat

from tools import Checker, evidence_parser


def sigma(index: int) -> int:
    """Return the binary digit-sum sign."""
    return (-1) ** index.bit_count()


def valuation(value: int, prime: int, precision: int) -> int:
    """Return a valuation capped at the supplied precision."""
    value = int(value)
    if not value:
        return precision
    exponent = 0
    while value % prime == 0:
        exponent += 1
        value //= prime
    return min(exponent, precision)


def smith_orders(matrix: list[list[int]], prime: int, precision: int) -> list[int]:
    """Compute local Smith exponents by globally minimal valuation pivots.

    A pivot p^v times a unit divides every active entry. Elimination factors
    are computed modulo p^(precision-v); their ambiguity changes active
    entries only modulo p^precision. Row and column operations are units.
    An exponent equal to precision is only a lower bound, never a finite
    certificate. If all exponents are smaller, the spectrum is certified.
    """
    modulus = prime**precision
    matrix = [[int(value) % modulus for value in row] for row in matrix]
    height, width = len(matrix), len(matrix[0])
    orders = []
    for k in range(min(height, width)):
        best = (precision, k, k)
        for i in range(k, height):
            for j in range(k, width):
                exponent = valuation(matrix[i][j], prime, precision)
                if exponent < best[0]:
                    best = (exponent, i, j)
                if exponent == 0:
                    break
            if best[0] == 0:
                break
        exponent, i, j = best
        if exponent == precision:
            orders += [precision] * (min(height, width) - k)
            break
        matrix[k], matrix[i] = matrix[i], matrix[k]
        for row in matrix:
            row[k], row[j] = row[j], row[k]
        scale = prime**exponent
        inverse = pow(matrix[k][k] // scale, -1, modulus // scale)
        for i in range(k + 1, height):
            factor = matrix[i][k] // scale * inverse % (modulus // scale)
            for j in range(k + 1, width):
                matrix[i][j] = (matrix[i][j] - factor * matrix[k][j]) % modulus
            matrix[i][k] = 0
        orders.append(exponent)
    return orders


def matrices(
    n: int, cutoff: int, prime: int, precision: int
) -> tuple[list[list[int]], list[list[int]], list[list[int]]]:
    """Build the full normalized matrix, corrected cutoff, and binary minor."""
    modulus = prime**precision
    half = pow(2, -1, modulus)
    q = prime * half % modulus
    h_values, b_values = [0], [0]
    for m in range(1, 4 * (n - 1) + 1):
        beta = 1 + (m + 2) // 3
        b = pow(q, m.bit_count() % 2, modulus) * half * (h_values[-1] - 1) % modulus
        b_values.append(b)
        h_values.append(pow(q, beta, modulus) * b % modulus)
    row_powers = [1 + (i + 2) // 3 for i in range(n)]
    maximum, last = max(row_powers), n - 1
    full = [
        [b_values[i + 3 * j] for j in range(n)]
        + [pow(q, maximum - row_powers[i], modulus)]
        for i in range(n)
    ]
    full.append(
        [pow(q, last - j, modulus) for j in range(n)]
        + [pow(q, maximum + last, modulus)]
    )
    truncated = [row[:] for row in full]
    for i in range(n):
        for j in range(cutoff, n):
            m = i + 3 * j
            truncated[i][j] = (
                -half * pow(q, m.bit_count() % 2, modulus) % modulus if m else 0
            )
    first = [
        [int(i + 3 * j > 0 and (i + 3 * j).bit_count() % 2 == 0) for j in range(n - 1)]
        + [int(row_powers[i] == maximum)]
        for i in range(n)
    ]
    return full, truncated, first


def check_cutoffs(checker: Checker) -> None:
    """Test the candidate finite range, preserving its failed small base case."""
    for prime in (3, 5):
        orders_to_test = (
            range(4, 129) if prime == 3 else (4, 6, 12, 24, 32, 48, 64, 96, 128)
        )
        for n in orders_to_test:
            cutoff = (n + 2) // 3
            precision = cutoff + 4
            full, truncated, _ = matrices(n, cutoff, prime, precision)
            prefix = f'a={prime},n={n}'
            checker.check(
                f'{prefix}: column-weighted error',
                all(
                    (full[i][j] - truncated[i][j]) % prime ** min(j + 1, precision) == 0
                    for i in range(n)
                    for j in range(cutoff, n)
                ),
            )
            invariants = smith_orders(truncated, prime, precision)
            checker.check(
                f'{prefix}: finite cutoff certificate', max(invariants) <= cutoff
            )
            tail = [row[cutoff:] for row in truncated]
            tail_orders = smith_orders(tail, prime, precision)
            checker.check(
                f'{prefix}: finite tail saturation certificate',
                max(tail_orders) <= (1 if prime == 3 else 0),
            )
            if n in (12, 24, 32, 48, 64, 96, 128):
                checker.check(
                    f'{prefix}: full and cutoff spectra agree',
                    invariants == smith_orders(full, prime, precision),
                )
    _, truncated, _ = matrices(3, 1, 3, 8)
    checker.check(
        'n=3: unrestricted cutoff is false', max(smith_orders(truncated, 3, 8)) == 2
    )


def check_reported_data(checker: Checker) -> None:
    """Recompute the displayed ranks and independently check determinant orders."""
    data = {
        24: (22, 21, 11, 7),
        48: (43, 40, 29, 8),
        96: (86, 79, 97, 16),
        128: (122, 105, 81, 13),
    }
    for n, (rational_rank, modular_rank, total, maximum) in data.items():
        full, _, first = matrices(n, (n + 2) // 3, 3, 256)
        invariants = smith_orders(full, 3, 256)
        checker.check(
            f'n={n}: first rational rank', fmpz_mat(first).rank() == rational_rank
        )
        checker.check(
            f'n={n}: first modular rank', nmod_mat(first, 3).rank() == modular_rank
        )
        checker.check(
            f'n={n}: full invariant data',
            sum(invariants) == total and max(invariants) == maximum,
        )
        determinant = int(fmpz_mat(full).det()) % 3**256
        checker.check(
            f'n={n}: independent determinant order',
            valuation(determinant, 3, 256) == total,
        )
    _, truncated, _ = matrices(128, 43, 3, 48)
    tail_orders = smith_orders([row[43:] for row in truncated], 3, 48)
    checker.check('n=128: rectangular tail spectrum', tail_orders == [0] * 80 + [1] * 6)
    _, truncated, _ = matrices(9, 3, 3, 8)
    checker.check(
        'n=9: unit-tail shortcut is false',
        nmod_mat([[value % 3 for value in row[3:]] for row in truncated], 3).rank()
        == 6,
    )


def check_normalization(checker: Checker) -> None:
    """Compare with direct rational moments at both multipliers and signs."""
    for a in (3, 5):
        for n in (3, 6, 9, 12):
            full, _, _ = matrices(n, n, a, 64)
            local_orders = smith_orders(full, a, 64)
            if max(local_orders) >= 64:
                raise ArithmeticError('normalization comparison reached precision cap')
            extra = sum(local_orders)
            baseline = 2 * n * (n - 1) // 3
            for eta in (-1, 1):
                q, moments = fmpq(a, 2), [fmpq(-eta)]
                for m in range(1, 4 * (n - 1) + 1):
                    depth = 1 + (m + 2) // 3 + m.bit_count() % 2
                    moments.append(q**depth * moments[-1] - eta * 2**m)
                value = fmpq_mat(
                    [[moments[i + 3 * j] for j in range(n)] for i in range(n)]
                ).det()
                checker.check(
                    f'a={a},eta={eta},n={n}: direct constant order',
                    bool(value)
                    and valuation(int(value.p), a, 1000) == baseline + extra,
                )


def check_blocks(checker: Checker) -> None:
    """Check the integer block identity through exact finite-field evaluations."""
    for prime in (3, 5, 101):
        for n in range(1, 13):
            blocks = [
                nmod_mat(
                    [[sigma(i + 3 * j + shift) for j in range(n)] for i in range(n)],
                    prime,
                )
                for shift in range(3)
            ]
            doubled = nmod_mat(
                [[sigma(i + 3 * j) for j in range(2 * n)] for i in range(2 * n)], prime
            )
            checker.check(
                f'p={prime},n={n}: block determinant identity',
                int(doubled.det())
                == int(blocks[0].det()) * int((blocks[2] - blocks[1]).det()) % prime,
            )


def main() -> int:
    """Run all finite calibration checks, with no inferred infinite estimate."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    check_cutoffs(checker)
    check_reported_data(checker)
    check_normalization(checker)
    check_blocks(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
