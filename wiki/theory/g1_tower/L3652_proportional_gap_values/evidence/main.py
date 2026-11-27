"""Exact certificate for L3652, exhausting all 128 odd classes modulo 256.

Full coverage only; exact Python integers and python-flint determinants.
The proof separately justifies the reduction from the infinite kernel.
No inputs, writes, or cached success records. Expected runtime: seconds.
"""

from __future__ import annotations

import random
from fractions import Fraction

from flint import fmpz_mat

from tools import Checker, evidence_parser

BITS = 8
WINDOW = 40
BASE_G = (0, 4, 8, 12, 17, 22, 27, 33, 39, 45)


def require(condition: bool, message: str) -> None:
    """Keep every internal certificate obligation active under python -O."""
    if not condition:
        raise ValueError(message)


def g(i: int) -> int:
    return (3 * (11 + i) + 9) // 10


def G(i: int) -> int:
    block, phase = divmod(i, 10)
    return 15 * block * block + (36 + 3 * phase) * block + BASE_G[phase]


def S(i: int) -> int:
    return i * (i + 19) // 2


BASE_U = [0]
for index in range(1, 20):
    BASE_U.append(BASE_U[-1] + g(index // 2 - 1) - index // 2)


def u(i: int) -> int:
    block, phase = divmod(i, 20)
    return BASE_U[phase] - 70 * block * block + (69 - 7 * phase) * block


def exponent(i: int, j: int) -> int:
    v = G(j // 2) - j * (j // 2) - u(j)
    return G(i - (j + 1) // 2) - i * (j // 2) - u(i) - v


def entry(i: int, j: int, a: int, bits: int) -> int:
    power = exponent(i, j)
    require(power >= 0, f'negative kernel exponent at {(i, j)}')
    if power >= bits:
        return 0
    difference = i // 2 - j // 2
    odd_power = -difference * difference - (i % 2) * difference
    modulus = 1 << bits
    return (1 << power) * pow(a, odd_power, modulus) % modulus


def v2(value: int, cap: int) -> int:
    return (value & -value).bit_length() - 1 if value else cap


def boundary(matrix, precision, labels, cut, a):
    size = len(matrix)
    permutation = [
        (j - cut, labels[j] - cut) for j in range(cut, size) if labels[j] != j
    ]
    deficits = [
        (i - cut, BITS - precision[i]) for i in range(cut, size) if precision[i] != BITS
    ]
    changes = []
    for i in range(cut, size):
        modulus = 1 << precision[i]
        for j in range(cut, size):
            delta = (matrix[i][j] - entry(i, labels[j], a, BITS)) % modulus
            if delta:
                changes.append((i - cut, j - cut, delta))
    return dict(permutation=permutation, deficits=deficits, changes=changes)


def initialized(size, a, state=None):
    labels, precision = list(range(size)), [BITS] * size
    if state is not None:
        for j, label in state['permutation']:
            labels[j] = label
        for i, loss in state['deficits']:
            precision[i] -= loss
    matrix = [
        [entry(i, labels[j], a, BITS) % (1 << precision[i]) for j in range(size)]
        for i in range(size)
    ]
    if state is not None:
        for i, j, delta in state['changes']:
            matrix[i][j] = (matrix[i][j] + delta) % (1 << precision[i])
    return matrix, precision, labels


def transition(size, steps, a, state=None):
    matrix, precision, labels = initialized(size, a, state)
    total, minimum_precision = 0, BITS
    for i in range(steps):
        valuation, j = min((v2(matrix[i][j], precision[i]), j) for j in range(i, size))
        require(valuation < precision[i], f'unresolved pivot: a={a}, row={i}')
        total += valuation
        if size == WINDOW and steps == 20:
            require(j <= 24, 'pivot escapes finite window support')
            require(
                all(matrix[i][c] == 0 for c in range(25, size)),
                'processed row escapes support',
            )
        if j != i:
            for row in matrix:
                row[i], row[j] = row[j], row[i]
            labels[i], labels[j] = labels[j], labels[i]
        precision[i] -= valuation
        minimum_precision = min(minimum_precision, precision[i])
        modulus = 1 << precision[i]
        row = [(x >> valuation) % modulus for x in matrix[i][i:]]
        inverse = pow(row[0], -1, modulus)
        row = [x * inverse % modulus for x in row]
        for r in range(i + 1, size):
            coefficient = matrix[r][i]
            if coefficient == 0:
                continue
            if size == WINDOW and steps == 20:
                require(r <= 29, 'affected row escapes finite window support')
            retained = min(precision[r], precision[i] + v2(coefficient, precision[r]))
            mod = 1 << retained
            matrix[r][i:] = [
                (x - coefficient * y) % mod for x, y in zip(matrix[r][i:], row)
            ]
            precision[r] = retained
            minimum_precision = min(minimum_precision, retained)
    require(minimum_precision >= 4, 'insufficient retained precision')
    result = dict(valuation=total)
    if steps < size:
        result['state'] = boundary(matrix, precision, labels, steps, a)
    return result


def check_band() -> None:
    for i in range(20):
        for delta in range(-25, 26):
            j = i + delta
            power = exponent(i, j)
            require(power >= 0, 'band-box nonnegativity')
            require(exponent(i + 20, j + 20) == power, 'simultaneous period')
            require(
                exponent(i, j + 20) - power == 13 * delta + 127 - 7 * (j % 2),
                'outward difference',
            )
            if abs(delta) > 5:
                require(power >= BITS, 'band-box vanishing')


def certify(a: int):
    first = transition(WINDOW, 20, a)
    state = first['state']
    require(state['permutation'] == [(0, -3)], 'unexpected surviving column')
    require(state['deficits'] == [(0, 2)], 'unexpected precision deficit')
    require(all(i <= 4 and j <= 3 for i, j, _ in state['changes']), 'boundary support')
    middle = transition(WINDOW, 20, a, state)
    require(middle['state'] == state, 'complete boundary state does not repeat')
    terminal = transition(20, 20, a, state)
    base = transition(20, 20, a)
    require(
        [case['valuation'] for case in (first, middle, terminal, base)]
        == [8, 10, 12, 10],
        'transition valuations',
    )
    return state


def determinant_order(matrix) -> int:
    determinant = abs(int(fmpz_mat(matrix).det()))
    require(determinant != 0, 'direct determinant vanished')
    return v2(determinant, 0)


def check_direct(checker: Checker) -> None:
    rng = random.Random(20261026)
    for a in (1, 3, 5, 7, 17, 31, 127, 255):
        state = transition(WINDOW, 20, a)['state']
        for initial, expected in ((None, 10), (state, 12)):
            matrix, precision, _ = initialized(20, a, initial)
            for trial in range(4):
                lifted = [
                    [
                        matrix[i][j] + (rng.randrange(-100, 101) << precision[i])
                        for j in range(20)
                    ]
                    for i in range(20)
                ]
                checker.check(
                    f'a={a}, terminal={initial is not None}, lift={trial}',
                    determinant_order(lifted) == expected,
                )
        for size in (20, 40, 60):
            matrix = [[entry(i, j, a, 40) for j in range(size)] for i in range(size)]
            checker.check(
                f'a={a}, direct size={size}', determinant_order(matrix) == size // 2
            )


def check_clocks(checker: Checker) -> None:
    for n in (20, 40, 60, 100):
        m, b = n // 2, n // 20
        removed_sum = 0
        for i in range(n):
            removed_sum += i * (m + 3 * b) - G(i) + u(i)
        for j in range(n):
            v = G(j // 2) - j * (j // 2) - u(j)
            col = G(m) - 3 * b * ((j + 1) // 2) + S(m - j // 2) + v
            removed_sum += col
            for i in range(n):
                original = G(i + m - (j + 1) // 2) - G(i) + S(i + m - j // 2) - S(i)
                row = i * (m + 3 * b) - G(i) + u(i)
                require(
                    original - row - col == exponent(i, j),
                    'tail-to-kernel exponent normalization',
                )
        W = Fraction(13, 80) * n**3 + Fraction(279, 80) * n**2 + Fraction(19, 4) * n
        checker.check(f'n={n}: removed row/column sum', removed_sum == W)
        theta = lambda r: 13 * ((r + 1) // 2) + (10 if r % 2 == 0 else 0)
        T = lambda columns: (
            sum(S(i + 10 * j) + G(i + 10 * j) - 10 for i, j in enumerate(columns))
            + W
            + sum(theta(r) * columns[n - 1 - r] for r in range(n))
        )
        checker.check(
            f'n={n}: square exact value formula',
            T(list(range(n))) + n // 2
            == Fraction(2197, 80) * n**3
            + Fraction(2967, 80) * n**2
            - Fraction(1291, 20) * n,
        )
        checker.check(
            f'n={n}: rectangular K formula',
            T(list(range(n, 2 * n)))
            == Fraction(13377, 80) * n**3
            + Fraction(8127, 80) * n**2
            - Fraction(1301, 20) * n,
        )


def main() -> int:
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    try:
        check_band()
        checker.check('complete band reduction box', True)
        for a in range(1, 256, 2):
            certify(a)
            checker.check(f'odd class {a}: complete induction certificate', True)
        check_direct(checker)
        check_clocks(checker)
    except (ValueError, ArithmeticError) as exc:
        checker.check('certificate obligations', False, str(exc))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
