"""Exact finite checks of the bounded-noise content barrier.

Run from the repository root with ``uv run --no-sync python <this file>``.
Uses python-flint and tools.Checker, no external inputs, a few seconds.
The infinite induction and formal H1 proof are separate mathematical text.
"""

from __future__ import annotations

from flint import fmpq, fmpq_mat, nmod_mat

from tools import Checker, evidence_parser


def binary_matrix(bits: list[int], n: int) -> list[list[int]]:
    """Return the binary minor, including its zero boundary entry."""
    return [[bits[i + 3 * j] for j in range(n)] for i in range(n)]


def indicator_matrix(bits: list[int], n: int) -> list[list[int]]:
    """Append the maximal-row indicator to the first n-1 binary columns."""
    rows = [1 + (i + 2) // 3 for i in range(n)]
    return [
        [bits[i + 3 * j] for j in range(n - 1)] + [int(rows[i] == rows[-1])]
        for i in range(n)
    ]


def det(matrix: list[list[int]], prime: int) -> int:
    """Compute a determinant exactly over the stated prime field."""
    return int(nmod_mat(matrix, prime).det())


def construct(nmax: int, prime: int, checker: Checker | None = None) -> list[int]:
    """Choose bits and optionally check both determinant cofactor identities."""
    bits = [0] * (4 * nmax + 8)
    bits[1] = bits[3] = 1
    for k in range(3, nmax + 1):
        index = 4 * k - 4
        old = det(binary_matrix(bits, k), prime)
        bits[index] = 1
        new = det(binary_matrix(bits, k), prime)
        cofactor = det(binary_matrix(bits, k - 1), prime)
        if checker is not None:
            checker.check(
                f'p={prime},k={k}: B cofactor', (new - old - cofactor) % prime == 0
            )
            checker.check(f'p={prime},k={k}: B previous unit', cofactor != 0)
        bits[index] = int(old == 0)
        n = k + 1
        if n % 3 != 2:
            index = 4 * k - 3
            old = det(indicator_matrix(bits, n), prime)
            bits[index] = 1
            new = det(indicator_matrix(bits, n), prime)
            cofactor = -det(indicator_matrix(bits, n - 1), prime)
            if checker is not None:
                checker.check(
                    f'p={prime},n={n}: A cofactor', (new - old - cofactor) % prime == 0
                )
                checker.check(f'p={prime},n={n}: A previous unit', cofactor != 0)
            bits[index] = int(old == 0)
        elif checker is not None:
            checker.check(
                f'p={prime},n={n}: unique maximal row',
                det(indicator_matrix(bits, n), prime)
                == det(binary_matrix(bits, k), prime),
            )
    return bits


def valuation(value: int, prime: int) -> int:
    """Return the exact valuation of a nonzero integer."""
    value, exponent = int(value), 0
    if value == 0:
        raise ValueError('zero has no finite valuation')
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def constant_determinant(n: int, bits: list[int], prime: int, eta: int) -> fmpq:
    """Expand rational moments independently of the first-level reduction."""
    q, moments = fmpq(prime, 2), [fmpq(-eta)]
    for m in range(1, 4 * (n - 1) + 1):
        depth = 2 + (m + 2) // 3 - bits[m]
        moments.append(q**depth * moments[-1] - eta * 2**m)
    return fmpq_mat([[moments[i + 3 * j] for j in range(n)] for i in range(n)]).det()


def check_prime(checker: Checker, prime: int) -> None:
    """Check protected determinants, stable prefixes and specialized orders."""
    bits = construct(80, prime, checker)
    checker.check(f'p={prime}: binary domain', all(bit in (0, 1) for bit in bits))
    checker.check(
        f'p={prime}: initial matrices',
        det(binary_matrix(bits, 2), prime) == prime - 1
        and det(indicator_matrix(bits, 3), prime) == prime - 1,
    )
    for n in range(2, 81):
        checker.check(
            f'p={prime},n={n}: protected B unit',
            det(binary_matrix(bits, n), prime) != 0,
        )
    for n in range(3, 82):
        checker.check(
            f'p={prime},n={n}: protected A unit',
            det(indicator_matrix(bits, n), prime) != 0,
        )
    for length in (3, 7, 16, 31):
        short = construct(length, prime)
        checker.check(
            f'p={prime},k={length}: stable prefix',
            short[: 4 * length - 2] == bits[: 4 * length - 2],
        )
    for n in range(3, 13):
        rows = [1 + (i + 2) // 3 for i in range(n)]
        expected = 2 * n * (n - 1) // 3
        checker.check(
            f'p={prime},n={n}: exponent identity',
            sum(rows) + n * (n - 1) // 2 - rows[-1] - n + 1 == expected,
        )
        values = []
        for eta in (1, -1):
            value = constant_determinant(n, bits, prime, eta)
            values.append(value)
            if checker.check(
                f'p={prime},n={n},eta={eta}: nonzero constant', bool(value)
            ):
                checker.check(
                    f'p={prime},n={n},eta={eta}: exact valuation',
                    valuation(value.p, prime) - valuation(value.q, prime) == expected,
                )
        checker.check(
            f'p={prime},n={n}: sign transport', values[1] == (-1) ** n * values[0]
        )
    ramp = [0] + [1] * 64
    checker.check(
        f'p={prime}: ramp control', det(indicator_matrix(ramp, 6), prime) == 0
    )
    depths = [1] + [2 + (j + 2) // 3 - bits[j] for j in range(1, 100)]
    checker.check(
        f'p={prime}: bounded depth increments',
        all(-1 <= depths[j + 1] - depths[j] <= 2 for j in range(99)),
    )
    checker.check(
        f'p={prime}: eventual reset-score decrease',
        all(
            3 * (depths[j + 1] - depths[j]) - 2 * (depths[j] + 1) < 0
            for j in range(4, 99)
        ),
    )


def main() -> int:
    """Run every finite check, preserving failures under Python optimization."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    for prime in (3, 5):
        check_prime(checker, prime)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
