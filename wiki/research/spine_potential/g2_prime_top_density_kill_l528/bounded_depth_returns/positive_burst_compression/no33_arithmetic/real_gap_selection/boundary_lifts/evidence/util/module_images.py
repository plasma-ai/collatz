"""Retain selected quotient constraints; refute boundary-only Y division."""

import itertools
from common import *
from families import constant, gaussian
from boundary import boundary, determinant, germ_stats


def coefficient_body_images():
    obj = load('center_six.json')
    V = fmpz_mat(obj['V'])
    C = fmpz_mat(obj['C'])
    require(
        V.nrows() == 66 and V.ncols() == 442 and V.rank() == 66,
        'Full coefficient basis dimensions and rank',
    )
    require(
        C.nrows() == 6 and C.ncols() == 66 and C.rank() == 6,
        'All six independent quotient equations',
    )
    _, U = C.transpose().hnf(transform=True)
    Z = fmpz_mat([[U[i, j] for j in range(66)] for i in range(6, 66)])
    require(Z * C.transpose() == fmpz_mat(60, 6), 'Every selected-module constraint')
    W = Z * V
    require(W.rank() == 60, 'Exact selected-body dimension')
    result = []
    for name, mat in [('full66', V), ('selected60', W)]:
        rows = [
            [P([mat[i, 34 * k + a] for a in range(34)]) for k in range(13)]
            for i in range(mat.nrows())
        ]
        ph = phi_bits(6, center_bits(6))
        require(
            all(poly_kernel_ok(6, ph, row) for row in rows),
            'Full coefficient-body identities',
        )
        images = [tuple((int(p[0]) for p in boundary(6, ph, row))) for row in rows]
        g = math.gcd(
            *(a * d - b * c for (a, b), (c, d) in itertools.combinations(images, 2))
        )
        H, U = fmpz_mat(images).hnf(transform=True)
        image_basis = [[int(H[i, j]) for j in range(2)] for i in range(2)]
        lifts = [
            [
                sum((int(U[i, j]) * rows[j][k] for j in range(len(rows))), ZERO)
                for k in range(13)
            ]
            for i in range(2)
        ]
        require(rank(image_basis) == 2, 'rank(image_basis) == 2')
        require(
            all((poly_kernel_ok(6, ph, row) for row in lifts)),
            'all((poly_kernel_ok(6, ph, row) for row in lifts))',
        )
        E, precision = E_V(6)
        vals = [evaluate(row) for row in lifts]
        floor = 350 if name == 'full66' else 349
        require(
            2**floor * 5 * max((abs(c) for row in vals for c in row)) * 3**E
            < 2**precision,
            '2 ** floor * 5 * max((abs(c) for row in vals for c in row)) * 3 ** E < 2 ** precision',
        )
        require(
            rank([full_pair(6, row, center_bits(6)) for row in vals]) == 2,
            'rank([full_pair(6, row, center_bits(6)) for row in vals]) == 2',
        )
        if name == 'selected60':
            _, Uc = C.transpose().hnf(transform=True)
            Z = fmpz_mat([[Uc[i, j] for j in range(66)] for i in range(6, 66)])
            coeff = fmpz_mat([[U[i, j] for j in range(60)] for i in range(2)]) * Z
            require(
                coeff * C.transpose() == fmpz_mat(2, 6),
                'coeff * C.transpose() == fmpz_mat(2, 6)',
            )
            require(
                coeff * V
                == fmpz_mat([[p[a] for p in row for a in range(34)] for row in lifts]),
                'coeff * V == fmpz_mat([[p[a] for p in row for a in range(34)] for row in lifts])',
            )
        data = dict(
            name=name,
            origin_rank=rank([[p[0] for p in row] for row in rows]),
            boundary_index=abs(g),
            boundary_basis=image_basis,
            lift_degree=[degree(row) for row in lifts],
            lift_height=[
                max((abs(int(c)) for p in row for c in p.coeffs())) for row in lifts
            ],
            lift_surplus=[surplus_of(6, evaluate(row)) for row in lifts],
            strict_surplus_floor=floor,
            rows=[[[int(c) for c in p.coeffs()] for p in row] for row in lifts],
            determinant=germ_stats(determinant(6, ph, *lifts)),
        )
        result.append(data)
    return result


def two_row_failure(n):
    bits = [0] * (9 * n + 2)
    ph = phi_bits(n, bits)
    ell = 8 * n + 3
    R = constant(n, 0)
    B = constant(n, 1)
    W = [(-1) ** j * mono(n + 1 - j) * gaussian(n + 1, j) for j in range(n + 2)]
    W += [ZERO] * (2 * n + 1 - len(W))
    require(
        poly_kernel_ok(n, ph, W, range(0, n + 1)) and (not W[-1]),
        'poly_kernel_ok(n, ph, W, range(0, n + 1)) and (not W[-1])',
    )
    SW = [ZERO] + W[:-1]
    require(
        poly_kernel_ok(n, ph, SW) and boundary(n, ph, SW) == (ZERO, ZERO),
        'poly_kernel_ok(n, ph, SW) and boundary(n, ph, SW) == (ZERO, ZERO)',
    )
    U = [mono(ell) * b + w for b, w in zip(B, SW)]
    delta = determinant(n, ph, R, U)
    require(
        delta == mono(ell) * determinant(n, ph, R, B),
        'delta == mono(ell) * determinant(n, ph, R, B)',
    )
    require(
        U[0] == ZERO and R[0] == ONE and (U[n + 2][0] == (-1) ** (n + 1)),
        'U[0] == ZERO and R[0] == ONE and (U[n + 2][0] == (-1) ** (n + 1))',
    )
    require(any((p[0] for p in U)), 'any((p[0] for p in U))')
    recovered = [
        P([p[a] for a in range(ell, p.degree() + 1)])
        for p in [u - w for u, w in zip(U, SW)]
    ]
    require(recovered == B, 'recovered == B')
    data = dict(
        n=n,
        ell=ell,
        degree=degree(U),
        input_surplus=[surplus_of(n, evaluate(row)) for row in (R, U)],
        determinant=germ_stats(delta),
        offending_constant=int(U[n + 2][0]),
        exact_corrected_degree=degree(recovered),
    )
    return data
