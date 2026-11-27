"""Small exact bivariate lifts; no asymptotic basis-height claim."""

from __future__ import annotations

from math import gcd

from flint import fmpq_mat, fmpz_mat

from tools import Checker


def thue_deposits(length: int) -> list[tuple[int, int]]:
    """Return the odd ordinals and carry exponents of the formal Thue tape."""
    ordinal, j, result = 0, 0, []
    while ordinal < length:
        if j:
            result.append((ordinal, j - 1))
        ordinal += 1 + (j + 2) // 3 + j.bit_count() % 2
        j += 1
    return result


def check_bivariate_lifts(checker: Checker) -> None:
    """Recompute integral kernels and independent fully primitive images."""
    precision = 1024
    modulus = 2 ** (precision + 1)
    carry = thue_deposits(precision + 1)
    y = (
        -sum(2**e * pow(2, k, modulus) * pow(3, -k, modulus) for k, e in carry)
        % modulus
    )
    checker.check('bivariate lift: fixed original bank chart', y % 4 == 2)
    bank = y // 2
    for n, order, degree_x, expected_dim, pair_floor in (
        (8, 15, 12, 32, 6),
        (12, 22, 20, 72, 11),
        (16, 29, 24, 105, 14),
    ):
        support = thue_deposits(order)
        largest = support[-1][1]
        rows = []
        for k in range(n + 1, order):
            for e in range(degree_x + largest + 1):
                row = [0] * ((n + 1) * (degree_x + 1))
                for s, j in support:
                    i, ell = k - s, e - j
                    if 0 <= i <= n and 0 <= ell <= degree_x:
                        row[i * (degree_x + 1) + ell] = 1
                if any(row):
                    rows.append(row)
        matrix = fmpz_mat(rows)
        hermite, transform = matrix.transpose().hnf(transform=True)
        tag = f'bivariate n={n},N={order},D={degree_x}'
        checker.check(
            f'{tag}: exact Hermite transform', transform * matrix.transpose() == hermite
        )
        checker.check(f'{tag}: unimodular transform', abs(int(transform.det())) == 1)
        rank = sum(
            any(hermite[i, j] for j in range(hermite.ncols()))
            for i in range(hermite.nrows())
        )
        kernel = fmpz_mat(
            [
                [transform[i, j] for j in range(transform.ncols())]
                for i in range(rank, transform.nrows())
            ]
        ).lll()
        checker.check(
            f'{tag}: full integral kernel dimension', kernel.nrows() == expected_dim
        )
        checker.check(
            f'{tag}: all exact source equations',
            kernel * matrix.transpose() == fmpz_mat(kernel.nrows(), matrix.nrows()),
        )
        images, margins, specialized = [], [], []
        for row in kernel.tolist():
            p = [
                sum(
                    int(row[i * (degree_x + 1) + j]) * 2**j for j in range(degree_x + 1)
                )
                for i in range(n + 1)
            ]
            b = [0] * (n + 1)
            for s, j in support:
                if s <= n:
                    for i in range(n - s + 1):
                        b[s + i] += 2**j * p[i]
            specialized.append(p)
            aa = 2 * sum(p[i] * 2**i * 3 ** (n - i) for i in range(n + 1))
            bb = sum(b[i] * 2**i * 3 ** (n - i) for i in range(n + 1))
            if not (aa or bb):
                continue
            content = gcd(aa, bb)
            aa, bb = aa // content, bb // content
            checker.check(
                f'{tag}: complete primitive coefficient gcd', gcd(aa, bb) == 1
            )
            value = (aa * bank + bb) % 2**precision
            checker.check(f'{tag}: finite exact value', value != 0)
            if not value:
                continue
            valuation = (value & -value).bit_length() - 1
            margin = valuation - (abs(aa) + abs(bb)).bit_length()
            images.append((aa, bb))
            margins.append(margin)
        image_rank = fmpq_mat(images).rref()[1]
        checker.check(
            f'{tag}: whole specialized P-space rank',
            fmpq_mat(specialized).rref()[1] == 2 * n + 2 - order,
        )
        checker.check(f'{tag}: independent images', image_rank == 2)
        pair_margin = max(
            min(margins[i], margins[j])
            for i in range(len(images))
            for j in range(i)
            if images[i][0] * images[j][1] != images[j][0] * images[i][1]
        )
        checker.check(
            f'{tag}: finite pair certificate floor {pair_floor}',
            pair_margin >= pair_floor,
        )
        height_bits = max(
            abs(int(x)) for row in kernel.tolist() for x in row
        ).bit_length()
        print(
            f'  finite lift n={n},N={order},D={degree_x}: coefficient bits={height_bits}, image rank={image_rank}, pair margin>={pair_margin}'
        )
    points = {(1, 0), (4, 1), (7, 2), (9, 3), (13, 4), (16, 5)}
    cols = [(4, 1), (7, 2), (9, 3)]
    rows = [(11, 3), (13, 4), (16, 5)]
    minor = fmpz_mat(
        [[int((k - i, e - j) in points) for i, j in cols] for k, e in rows]
    )
    checker.check(
        'bivariate constraint is not totally unimodular', int(minor.det()) == -2
    )
