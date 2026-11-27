"""Test the integral common-factor exact sequence, without saturation."""

from checks import require
from math import gcd, lcm
from flint import fmpq, fmpz_mat
from pade import phi
from pair import raw_pair
from kernel import make_kernel, exact_det
from image import structure


def single(h, n, r, k):
    q = fmpq(3, 2)
    rows = []
    for zs in make_kernel(h, n, r):
        Q = list(map(fmpq, zs))
        P = [
            sum((Q[i] * q ** (-phi(j - i, h)) for i in range(j + 1)))
            for j in range(n + 1)
        ]
        rows.append(raw_pair(P, Q, k, h))
    den = lcm(*(int(x.denominator) for row in rows for x in row))
    zz = [[int(x * den) for x in row] for row in rows]
    content = gcd(*(x for row in zz for x in row))
    zz = [[x // content for x in row] for row in zz]
    mat = fmpz_mat(zz)
    hn, u = mat.hnf(transform=True)
    require(
        u * mat == hn and abs(exact_det(u)) == 1,
        'vertical:26: u * mat == hn and abs(exact_det(u)) == 1',
    )
    basis = [
        [int(hn[i, j]) for j in range(2)]
        for i in range(hn.nrows())
        if any((hn[i, j] for j in range(2)))
    ]
    require(len(basis) == 2, 'vertical:28: len(basis) == 2')
    return (fmpq(den, content), basis)


def check(h, n, r, k):
    actual = structure(h, n, r, k)
    s0, j0 = single(h, n, r, k)
    s1, j1 = single(h, n - 1, r + 1, k + 1)
    lower_pair_factor = -fmpq(2 ** (k + 2), 3)
    norm1 = actual['normalization'][1]
    upper_s1 = fmpq(norm1['den'], norm1['content']) * 2 ** (
        actual['V'] - actual['raw_V'][1]
    )
    gamma = upper_s1 * lower_pair_factor / s1
    zz = [[gamma * x for x in row] for row in j1]
    require(
        all((x.denominator == 1 for row in zz for x in row)),
        'vertical:41: all((x.denominator == 1 for row in zz for x in row))',
    )
    expected = fmpz_mat([[int(x) for x in row] for row in zz]).hnf()
    vertical = fmpz_mat([row[2:] for row in actual['hnf'][2:]])
    require(expected == vertical, 'vertical:44: expected == vertical')
    scale = 2 ** (actual['V'] - actual['raw_V'][0])
    require(
        fmpz_mat([[scale * x for x in row] for row in j0]).hnf()
        == fmpz_mat([row[:2] for row in actual['hnf'][:2]]),
        "vertical:46: fmpz_mat([[scale * x for x in row] for row in j0]).hnf() == fmpz_mat([row[:2] for row in actual['hnf'][:2]])",
    )
    require(
        abs(fmpz_mat(actual['hnf']).det())
        == abs(expected.det() * fmpz_mat(j0).det()) * scale**2,
        "vertical:47: abs(fmpz_mat(actual['hnf']).det()) == abs(expected.det() * fmpz_mat(j0).det()) * scale ** 2",
    )
    return dict(
        h=h,
        n=n,
        r=r,
        k=k,
        vertical_factor=str(gamma),
        projection_determinant=str(abs(fmpz_mat(j0).det())),
        vertical_determinant=str(abs(expected.det())),
        equal=True,
    )
