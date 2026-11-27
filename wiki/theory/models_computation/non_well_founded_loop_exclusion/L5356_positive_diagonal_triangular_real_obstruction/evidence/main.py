"""Exact integer fibers and rational identities for the triangular barrier.

No numerical asymptotics or solver status is used as a proof. Run from the
repository root with uv run --no-sync python and this path.
"""

from __future__ import annotations

from fractions import Fraction as Q
from itertools import product
from math import comb

from tools import Checker, evidence_parser


def step(n: int) -> int:
    """Take one shortcut Collatz step, including the coding value zero."""
    return (3 * n + 1) // 2 if n % 2 else n // 2


def parities(n: int, length: int) -> tuple[int, ...]:
    """Read a specified finite number of parities directly."""
    out = []
    for _ in range(length):
        out.append(n % 2)
        n = step(n)
    return tuple(out)


def inverse(bits: tuple[int, ...]) -> int:
    """Construct the exact residue with the specified parity word."""
    modulus = 1 << len(bits)
    count = 0
    value = 0
    for j, b in enumerate(bits):
        if b:
            count += 1
            value -= (1 << j) * pow(3**count, -1, modulus)
    return value % modulus


def evaluate(
    word: tuple[int, ...],
    x: Q,
    y: Q,
    aa: tuple[Q, Q],
    bb: tuple[Q, Q],
    cc: tuple[Q, Q],
) -> Q:
    """Evaluate the triangular matrices by direct column updates."""
    state = [Q(0), Q(1), Q(1)]
    for b in word:
        state = [
            state[0] + aa[b] * state[1] + bb[b] * state[2],
            x * state[1] + cc[b] * state[2],
            y * state[2],
        ]
    return state[0]


def main() -> int:
    """Check the integer segments, exact products and calibration."""
    evidence_parser(__doc__ or '', quick=False).parse_args()
    check = Checker(quiet=True)
    fibers = 0
    for s in range(1, 7):
        for r in range(1 << s):
            eta = parities(r, s)
            for k in (8, 16, 32, 64):
                m = k + s
                bits = eta + (1,) * k + eta
                residue = inverse(bits)
                n = 2 * (1 << (m + s)) + residue
                out = n
                smallest = n
                for _ in range(m):
                    out = step(out)
                    smallest = min(smallest, out)
                odd = k + sum(eta)
                remainder = residue
                for _ in range(m):
                    remainder = step(remainder)
                ok = (
                    parities(n, len(bits)) == bits
                    and n % (1 << s) == r
                    and out % (1 << s) == r
                    and out == 3**odd * 2 * (1 << s) + remainder
                    and 0 <= remainder < 3**odd * ((1 << s) + 1)
                    and smallest > 1
                    and (k < 16 or out.bit_length() > n.bit_length())
                )
                check.check(f'fiber s={s}, r={r}, odd block={k}', ok)
                fibers += 1

    aa, bb, cc = (Q(1, 3), Q(2)), (Q(3, 5), Q(4, 7)), (Q(2, 5), Q(7, 4))
    identities = 0
    for length in range(9):
        for word in product((0, 1), repeat=length):
            x = Q(2, 3)
            formula = (
                sum(bb[b] for b in word)
                + sum(aa[b] * x**i for i, b in enumerate(word))
                + sum(
                    aa[word[i]] * cc[word[j]] * x ** (i - 1 - j)
                    for i in range(length)
                    for j in range(i)
                )
            )
            check.check(
                f'contracting middle formula {word}',
                evaluate(word, x, Q(1), aa, bb, cc) == formula,
            )
            formula = sum(aa[b] + bb[b] for b in word) + sum(
                aa[word[i]] * cc[word[j]] for i in range(length) for j in range(i)
            )
            check.check(
                f'two unit diagonals formula {word}',
                evaluate(word, Q(1), Q(1), aa, bb, cc) == formula,
            )
            y, c = Q(3, 4), Q(2, 5)
            coefficient = 1 + c / (1 - y)
            formula = coefficient * sum(aa[b] for b in word) + sum(
                (bb[b] - aa[b] * c / (1 - y)) * y**i for i, b in enumerate(word)
            )
            check.check(
                f'constant boundary coefficient formula {word}',
                evaluate(word, Q(1), y, aa, bb, (c, c)) == formula,
            )
            identities += 3

    for dimension in range(2, 8):
        state = [Q(0)] + [Q(1)] * (dimension - 1)
        for length in range(21):
            check.check(
                f'critical Jordan chain dimension={dimension}, length={length}',
                state[0] == sum(comb(length, j) for j in range(1, dimension)),
            )
            state = [state[i] + state[i + 1] for i in range(dimension - 1)] + [
                state[-1]
            ]

    aa, bb, cc, rho = Q(1, 3), Q(2, 5), Q(7, 4), Q(3, 4)
    state = [Q(0), Q(1), Q(1), Q(1)]
    for length in range(41):
        geometric_sum = length / (1 - rho) - (1 - rho**length) / (1 - rho) ** 2
        formula = aa * length + aa * bb * (
            cc / (1 - rho) * Q(length * (length - 1), 2)
            + (1 - cc / (1 - rho)) * geometric_sum
        )
        check.check(
            f'contracting bridge exact formula length={length}', state[0] == formula
        )
        state = [
            state[0] + aa * state[1],
            state[1] + bb * state[2],
            rho * state[2] + cc * state[3],
            state[3],
        ]

    rho = Q(2, 3)
    for length in range(1, 20):
        # The even-only calibration has an exact positive shrinking margin.
        old, new = 1 - rho**length, 1 - rho ** (length + 1)
        check.check(
            f'even-only calibration length={length}',
            new - old == (1 - rho) * rho**length > 0,
        )
    check.check('odd control comparison fails at n=3', 1 - rho < 1 - rho**2)
    print(f'{fibers} exact fibers; {identities} rational product identities')
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
