"""Relaxed phase: exact finite evidence helpers."""

from pathlib import Path
import sys

BASE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(BASE / 'evidence/util'))
sys.path.insert(0, str(BASE / 'escape_costs/evidence/util'))
from checks import require
from flint import fmpq_mat, fmpz_mat, fmpz_poly
from boundary import BASE, conv, rowlist
from phase_basis import phase_basis
from degree_update import raw_kernel


def case(h, m, J):
    K, c, _ = phase_basis(h, m)
    D = h * m
    t = (h - 1) * m
    require(0 <= J < t, 'relaxed_phase: exact obligation 18')
    L = 2 * D - J
    VB = [int(K[1, j]) for j in range(D + 1)]
    basis = []
    for r in range(J + 1):
        B = [0] * (D + 1)
        B[t - J + r] = 1
        B[t - J + r + m] = -2
        basis.append(B)
    basis.append(VB)
    proposed = fmpz_mat(basis)
    raw = raw_kernel(c, D, L)
    require(raw.nrows() == J + 2, 'relaxed_phase: exact obligation 30')
    for B in rowlist(raw):
        q = -B[0]
        B0 = [x - q * y for x, y in zip(B, VB)]
        A0 = conv(B0, c, D + 1)
        require(
            not any(A0[: t - J]) and (not any(A0[t + 1 :])),
            'relaxed_phase: exact obligation 36',
        )
        P = A0[t - J : t + 1]
        reconstructed = [
            sum((P[r] * basis[r][j] for r in range(J + 1))) + q * VB[j]
            for j in range(D + 1)
        ]
        require(reconstructed == B, 'relaxed_phase: exact obligation 40')
    C = fmpz_mat(
        [[c[k - j] for j in range(D + 1)] for k in range(D + 1, L)]
    ).transpose()
    require(not any(proposed * C), 'relaxed_phase: exact obligation 42')
    values = []
    images = {3: [], 5: []}
    for row, B in enumerate(basis):
        A = conv(B, c, D + 1)
        boundary = sum(A) + sum(B)
        require(
            boundary == (0 if row < J + 1 else -(2 ** (h + 1))),
            'relaxed_phase: exact obligation 48',
        )
        for multiplier in (3, 5):
            weights = [2**i * multiplier ** (D - i) for i in range(D + 1)]
            a = sum((x * y for x, y in zip(A, weights)))
            b = sum((x * y for x, y in zip(B, weights)))
            images[multiplier].append([b, a])
            if row < J + 1:
                require(
                    multiplier**m * (b - a) == -(2 ** (m + 1)) * a,
                    'relaxed_phase: exact obligation 55',
                )
        values.append(boundary)
    for multiplier, rows in images.items():
        HI = fmpz_mat(rows).hnf()
        nz = [i for i in range(HI.nrows()) if any((HI[i, j] for j in range(2)))]
        require(len(nz) == 2, 'relaxed_phase: exact obligation 60')
        small = fmpz_mat([[int(HI[i, j]) for j in range(2)] for i in nz])
        require(
            abs(int(small.det())) == 2 ** (2 * D - J + h + 1),
            'relaxed_phase: exact obligation 62',
        )
    return dict(
        h=h,
        m=m,
        J=J,
        rank=raw.nrows(),
        boundary_values=values,
        exact_boundary_image_rank=1,
        image_index_power=2 * D - J + h + 1,
    )
