"""Exact Gaussian families, dipole failures and paid same-space center repair.

Reconstructs explicit polynomial families at six finite orders, validates
literal coefficient witnesses and their full original-prefix integer prices,
and certifies the dimension-60 intersection in a primitive dimension-66
kernel. Uses python-flint and tools.Checker; no external inputs or discovery
logs. Finite checks do not prove the cofinal integral-height supplier.
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from pathlib import Path

from flint import ctx, fmpq_poly as QP, fmpz_mat, fmpz_poly as P, nmod_mat

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
ZERO, ONE = P([]), P([1])
ctx.threads = 1


def require(condition: bool, message: str) -> None:
    """Raise on a failed mathematical obligation, including under optimization."""
    if not condition:
        raise ValueError(message)


def mono(e: int) -> P:
    """Construct an exact monomial."""
    require(e >= 0, 'Nonnegative polynomial exponent')
    return P([0] * e + [1])


def degree(row: list[P] | list[QP]) -> int:
    """Return the largest coordinate degree."""
    return max(p.degree() for p in row)


def phi(n: int, word: list[int]) -> dict[int, int]:
    """Recover all local exponents from the literal binary window."""
    require(len(word) == 3 * n - 1, 'Complete local word')
    eps = dict(zip(range(6 * n + 1, 9 * n), word))
    return {
        h: h * (h - 1) // 2
        + (
            sum(eps[a] for a in range(8 * n, 8 * n + h))
            if h > 0
            else -sum(eps[a] for a in range(8 * n + h, 8 * n))
        )
        for h in range(1 - 2 * n, n + 1)
    }


def center(n: int) -> dict[int, int]:
    """Construct the center-defect exponent profile."""
    return phi(n, [0] * (2 * n - 1) + [1] + [0] * (n - 1))


def kernel(n: int, ph: dict[int, int], rows: list[list[P]]) -> None:
    """Check each complete polynomial kernel identity."""
    for row in rows:
        require(len(row) == 2 * n + 1, 'Original number of coordinates')
        for i in range(1, n + 1):
            require(
                sum((mono(ph[i - k]) * p for k, p in enumerate(row)), ZERO) == 0,
                'Exact polynomial kernel equation',
            )


def evaluate(row: list[P]) -> list[int]:
    """Homogenize at the row degree without removing an evaluated gcd."""
    d = degree(row)
    return [
        sum(int(p[a]) * 8**a * 9 ** (d - a) for a in range(p.degree() + 1)) for p in row
    ]


def prices(n: int, rows: list[list[P]], margin: int) -> list[list[int]]:
    """Verify evaluated rank and the complete integer price."""
    vals = [evaluate(row) for row in rows]
    require(fmpz_mat(vals).rank() == n + 1, 'Independent evaluated full span')
    height = max(abs(a) for row in vals for a in row)
    e, v = 68 * n * n + 46 * n, 120 * n * n + 75 * n + 7
    require(2**margin * 5 * height * 3**e < 2**v, 'Full original price')
    return vals


def gaussian(n: int, m: int) -> P:
    """Construct a Gaussian binomial by its integral recurrence."""
    rows = [ONE]
    for s in range(1, n + 1):
        rows = [
            (rows[j] if j < len(rows) else ZERO)
            + (mono(s - j) * rows[j - 1] if j else ZERO)
            for j in range(s + 1)
        ]
    return rows[m]


def constant(n: int, j: int, bit: int = 0) -> list[P]:
    """Construct one normalized constant-window row."""
    powers = [
        m * (m + 1) // 2 + bit * m - (j + m) * (j + m + 1) // 2 for m in range(n + 1)
    ]
    low = min(powers)
    row = [ZERO] * (2 * n + 1)
    for m in range(n + 1):
        row[j + m] = (-1) ** m * mono(powers[m] - low) * gaussian(n, m)
    return row


def families(checker: Checker) -> None:
    """Reconstruct and price both explicit special families."""
    for n in (2, 3, 4, 6, 12, 24):
        for bit in (0, 1):
            rows = [constant(n, j, bit) for j in range(n + 1)]
            kernel(n, phi(n, [bit] * (3 * n - 1)), rows)
            require(max(degree(row) for row in rows) <= n * n, 'Constant degree')
            require(
                max(sum(abs(int(a)) for a in p.coeffs()) for row in rows for p in row)
                <= 2**n,
                'Constant coefficient sum',
            )
            prices(n, rows, 0)
        z = constant(n, n)
        u = [
            (-1) ** (k - n) * mono((n - 1) * (2 * n - 1 - k)) * gaussian(n - 1, k - n)
            if n <= k < 2 * n
            else ZERO
            for k in range(2 * n + 1)
        ]
        divisor = ONE
        for h in range(2, n):
            divisor *= ONE - mono(h)
        shift = (n * n + 3 * n - 4) // 2
        w = [divisor * a - (-1) ** n * mono(shift) * b for a, b in zip(z, u)]
        rows = [constant(n, j) for j in range(n)] + [w]
        kernel(n, phi(n, [1] + [0] * (3 * n - 2)), rows)
        require(
            max(degree(row) for row in rows) <= (3 * n * n - n - 2) // 2,
            'Edge degree bound',
        )
        require(
            max(sum(abs(int(a)) for a in p.coeffs()) for row in rows for p in row)
            <= 2 ** (2 * n - 1),
            'Edge coefficient sum',
        )
        prices(n, rows, 0)
    checker.check('constant and edge families at six orders, full prices', True)


def failures(checker: Checker) -> None:
    """Check the literal residuals of both failed dipole constructions."""
    ph = center(3)
    raw = [ONE, -2 * mono(1), mono(2)] + [ZERO] * 4
    adaptive = [ONE, -mono(1) - mono(2), mono(2)] + [ZERO] * 4
    residual = lambda row, i: sum(
        (mono(ph[i - k]) * p for k, p in enumerate(row)), ZERO
    )
    require(
        residual(raw, 1) == mono(3) - mono(1) and residual(raw, 2) == 0,
        'Raw dipole counterexample',
    )
    require(
        residual(adaptive, 1) == mono(3) - mono(2)
        and residual(adaptive, 2) == mono(2) - mono(3),
        'Adaptive counterexample',
    )
    checker.check('two exact warped-dipole counterexamples', True)


def module_remainder(row: list[P], basis: list[list[P]]) -> list[QP]:
    """Divide over the rationals by a basis with distinct leading positions."""
    row = [QP(p.coeffs()) for p in row]
    basis = [[QP(p.coeffs()) for p in r] for r in basis]
    lookup = {
        max(j for j, p in enumerate(r) if p.degree() == degree(r)): (degree(r), r)
        for r in basis
    }
    require(len(lookup) == len(basis), 'Distinct leading positions')
    remainder = [QP([]) for _ in row]
    while any(row):
        d = degree(row)
        lp = max(j for j, p in enumerate(row) if p.degree() == d)
        c = row[lp][d]
        if lp in lookup and lookup[lp][0] <= d:
            bd, b = lookup[lp]
            factor = QP([0] * (d - bd) + [c / b[lp][bd]])
            row = [x - factor * y for x, y in zip(row, b)]
        else:
            term = QP([0] * d + [c])
            remainder[lp] += term
            row[lp] -= term
    return remainder


def full_pairs(n: int, vals: list[list[int]], bits: list[int] | None = None) -> None:
    """Evaluate the entire original center prefix and verify pair rank."""
    q, z, m = F(8, 9), F(128, 243), 8 * n
    e = 68 * n * n + 46 * n
    t = q**m * z
    if bits is None:
        bits = [int(j == m) for j in range(9 * n + 1)]
    prefix = [0]
    for bit in bits:
        prefix.append(prefix[-1] + bit)
    sums, total = [], F(0)
    for j in range(m + 1):
        total += q ** (j * (j - 1) // 2 + prefix[j]) * z**j
        sums.append(total)
    pairs = []
    for row in vals:
        a = 3**e * sum((row[k] * t**k * sums[m - k] for k in range(2 * n + 1)), F(0))
        b = 3**e * sum((row[k] * t**k for k in range(2 * n + 1)), F(0))
        require(a.denominator == b.denominator == 1, 'Full original integral pair')
        require(
            max(abs(a), abs(b)) <= 5 * max(map(abs, row)) * 3**e, 'Original pair height'
        )
        pairs.append([int(a), int(b)])
    require(fmpz_mat(pairs).rank() == 2, 'Full original pair rank two')


def coefficient_system(n: int, ph: dict[int, int], cutoff: int) -> list[list[int]]:
    """Build the zero-one equations for all polynomial coefficients."""
    rows = []
    for i in range(1, n + 1):
        for exponent in range(max(ph[i - k] for k in range(2 * n + 1)) + cutoff + 1):
            row = [0] * ((2 * n + 1) * (cutoff + 1))
            for k in range(2 * n + 1):
                a = exponent - ph[i - k]
                if 0 <= a <= cutoff:
                    row[k * (cutoff + 1) + a] = 1
            if any(row):
                rows.append(row)
    return rows


def fixtures(checker: Checker) -> None:
    """Verify literal height witnesses and the saturated module intersection."""
    for n, name, h, margin in ((5, 'five', 4, 246), (6, 'six', 6, 350)):
        data = json.loads((HERE / 'assets' / f'center_{name}.json').read_text())
        require(data['n'] == n, 'Fixture order')
        rows = [[P(p) for p in row] for row in data['selected']]
        kernel(n, center(n), rows)
        require(
            max(abs(int(a)) for row in rows for p in row for a in p.coeffs()) <= h,
            'Selected integral coefficient height',
        )
        full_pairs(n, prices(n, rows, margin))
        if n != 6:
            continue
        require(
            [degree(r) for r in rows] == [32, 32, 32, 33, 33, 33, 33],
            'Selected degrees',
        )
        basis = [[P(p) for p in row] for row in data['reduced']]
        kernel(n, center(n), basis)
        require(
            [degree(r) for r in basis] == [22, 32, 25, 22, 22, 22, 33],
            'Expensive degrees',
        )
        vals = [evaluate(r) for r in basis]
        require(fmpz_mat(vals).rank() == 7, 'Expensive point rank')
        height = max(abs(a) for row in vals for a in row)
        e, v = 68 * n * n + 46 * n, 120 * n * n + 75 * n + 7
        require(
            5 * height * 3**e > 2 ** (v + 222),
            'Basis price fails by more than 222 bits',
        )
        require(all(not any(module_remainder(r, basis)) for r in rows), 'Same module')
        cutoff, dim = 33, sum(34 - degree(r) for r in basis)
        require(dim == 60, 'Coefficient module dimension')
        equations = coefficient_system(n, center(n), cutoff)
        a, vv = fmpz_mat(equations), fmpz_mat(data['V'])
        require(
            vv.nrows() == 66 and vv.ncols() == 442 and vv.rank() == 66,
            'Full coefficient independent rows',
        )
        require(
            a * vv.transpose() == fmpz_mat(a.nrows(), 66), 'Full coefficient identities'
        )
        require(442 - nmod_mat(equations, 2**61 - 1).rank() == 66, 'Rank attainment')
        smith = vv.snf()
        require(
            all(smith[j, j] == 1 for j in range(66)),
            'Primitive complete integer kernel',
        )
        c = fmpz_mat(data['C'])
        require(
            c.nrows() == 6
            and c.ncols() == 66
            and c.rank() == 6
            and max(abs(int(c[i, j])) for i in range(6) for j in range(66)) <= 3,
            'Six small actual quotient equations',
        )
        hermite, transform = c.transpose().hnf(transform=True)
        require(
            hermite == transform * c.transpose() and abs(transform.det()) == 1,
            'Unimodular integer quotient kernel',
        )
        kk = fmpz_mat([[transform[i, j] for j in range(66)] for i in range(6, 66)])
        require(
            kk * c.transpose() == fmpz_mat(60, 6) and kk.rank() == 60,
            'Full quotient nullspace',
        )
        intersection = kk * vv
        for i in range(60):
            row = [
                P([intersection[i, j * 34 + a] for a in range(34)]) for j in range(13)
            ]
            require(not any(module_remainder(row, basis)), 'Exact module intersection')
    checker.check(
        'finite paid rows, failed basis, primitive same-space quotient and full prefix pairs',
        True,
    )


def thue_morse(checker: Checker) -> None:
    """Check the same fixed infinite Thue-Morse word with its whole prefix."""
    data = json.loads((HERE / 'assets/thue_morse_six.json').read_text())
    n = 6
    require(data['n'] == n, 'Thue-Morse fixture order')
    bits = [j.bit_count() % 2 for j in range(9 * n + 1)]
    rows = [[P(p) for p in row] for row in data['selected']]
    kernel(n, phi(n, bits[6 * n + 1 : 9 * n]), rows)
    full_pairs(n, prices(n, rows, 202), bits)
    checker.check(
        'fixed Thue-Morse order-six family and complete original prefix', True
    )


def controls(checker: Checker) -> None:
    """Retain the full quinary price and native signed cycles."""
    for n in (2, 3, 4, 8, 12, 24):
        e, v = 68 * n * n + 46 * n, 120 * n * n + 75 * n + 7
        require(5**e > 2**v, 'Full quinary denominator already unaffordable')
    for multiplier, sign, seed in (
        (3, -1, 1),
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 1),
        (5, 1, 13),
        (5, 1, 17),
    ):
        state, seen = seed, set()
        while state not in seen and len(seen) < 100:
            seen.add(state)
            state = state // 2 if state % 2 == 0 else (multiplier * state + sign) // 2
        require(state == seed and min(seen) > 0 and len(seen) < 100, 'Native cycle')
    checker.check('full quinary denominator and native signed cycles', True)


def main() -> int:
    """Run the full exact evidence suite and report failures."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    try:
        families(checker)
        failures(checker)
        fixtures(checker)
        thue_morse(checker)
        controls(checker)
    except Exception as error:
        checker.check('complete exact replay', False, repr(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
