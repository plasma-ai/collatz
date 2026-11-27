"""A complete-image lower bound from exact Gram--Schmidt and a nonroot upper witness.

Exact integer/rational checks; guards remain active under Python -O.
"""

from fractions import Fraction as Q
from math import gcd, lcm
from flint import fmpz_mat
from .exact import kernel, basis, coordinates, v2
from .growing import make, image
from .boundary import growing, bezout, sat


def odd_sat_any(B):
    m = len(B[0])
    r = len(B)
    perp = kernel(B)
    span = (
        basis(kernel(perp))
        if perp
        else [[int(i == j) for j in range(m)] for i in range(m)]
    )
    if not len(span) == r:
        raise ArithmeticError('Failed exact obligation: len(span) == r')
    Z = []
    for b in B:
        z = coordinates(b, span)
        if not all((z[0, i].denominator == 1 for i in range(r))):
            raise ArithmeticError(
                'Failed exact obligation: all((z[0, i].denominator == 1 for i in range(r)))'
            )
        Z.append([int(z[0, i]) for i in range(r)])
    e = v2(int(fmpz_mat(Z).det()))
    SZ = basis(Z + [[2**e * int(i == j) for j in range(r)] for i in range(r)])
    return basis(
        [[sum((a * span[i][j] for i, a in enumerate(z))) for j in range(m)] for z in SZ]
    )


def gs(rows):
    orth = []
    norms = []
    for row in rows:
        v = [Q(a) for a in row]
        for b, n in zip(orth, norms):
            mu = sum((Q(a) * q for a, q in zip(row, b))) / n
            v = [a - mu * q for a, q in zip(v, b)]
        norm = sum((a * a for a in v))
        if not norm > 0:
            raise ArithmeticError('Failed exact obligation: norm > 0')
        orth.append(v)
        norms.append(norm)
    return norms


def run(N):
    C = 63
    d = s = 6
    B, L, Z, cols, M, K = make(62, d, s, N)
    S = odd_sat_any(B)
    value = lambda a: sum((x * C**j for j, x in enumerate(a)))
    g = gcd(*(value(a) for a in S))
    nu = v2(g)
    if not g == 2**nu:
        raise ArithmeticError('Failed exact obligation: g == 2 ** nu')
    w = [C**j for j in range(d + 1)]
    A = fmpz_mat([[a * b for a, b in zip(row, w)] for row in S])
    R, U = A.lll(transform=True)
    if not (U * A == R and abs(int(U.det())) == 1):
        raise ArithmeticError(
            'Failed exact obligation: U * A == R and abs(int(U.det())) == 1'
        )
    raw = [[int(R[i, j]) for j in range(d + 1)] for i in range(len(S))]
    J = [[a // b for a, b in zip(row, w)] for row in raw]
    if not all((x % y == 0 for row in raw for x, y in zip(row, w))):
        raise ArithmeticError(
            'Failed exact obligation: all((x % y == 0 for row in raw for x, y in zip(row, w)))'
        )
    gn = gs(raw)
    lower = min(gn)
    allw = []
    for row in J:
        norm = sum((abs(a) * C**j for j, a in enumerate(row)))
        g0 = gcd(*row)
        if not g0 // (g0 & -g0) == 1:
            raise ArithmeticError('Failed exact obligation: g0 // (g0 & -g0) == 1')
        allw.append(
            dict(
                coefficients=row,
                value=value(row),
                norm=norm,
                content=g0,
                primitive_V=nu - v2(g0),
            )
        )
    escaped = [r for r in allw if r['value']]
    best = min(escaped, key=lambda a: a['norm'])
    z = coordinates(best['coefficients'], B)
    den = lcm(*(int(z[0, i].denominator) for i in range(len(B))))
    if not den % 2:
        raise ArithmeticError('Failed exact obligation: den % 2')
    zz = [int(z[0, i] * den) for i in range(len(B))]
    lift = [sum((zz[i] * L[i][j] for i in range(len(B)))) for j in range(len(cols))]
    if not image(lift, cols, d, s) == [den * a for a in best['coefficients']]:
        raise ArithmeticError(
            "Failed exact obligation: image(lift, cols, d, s) == [den * a for a in best['coefficients']]"
        )
    if not all((sum((a * b for a, b in zip(lift, row))) == 0 for row in M[:N])):
        raise ArithmeticError(
            'Failed exact obligation: all((sum((a * b for a, b in zip(lift, row))) == 0 for row in M[:N]))'
        )
    loss = 0
    while lower > 2 ** (2 * (nu + loss + 1)):
        loss += 1
    before = growing(62, 63)
    old = before['carried_original_polynomial']
    if not (value(old) == 2**nu and before['norm'] == 2**nu):
        raise ArithmeticError(
            "Failed exact obligation: value(old) == 2 ** nu and before['norm'] == 2 ** nu"
        )
    annihilator = kernel(B)
    if not any((sum((x * y for x, y in zip(row, old))) for row in annihilator)):
        raise ArithmeticError(
            'Failed exact obligation: any((sum((x * y for x, y in zip(row, old))) for row in annihilator))'
        )
    oldB, *_ = make(62, d, s, 63)
    oldS = sat(oldB)
    for row in S:
        c = coordinates(row, oldS)
        if not all((c[0, i].denominator == 1 for i in range(len(oldS)))):
            raise ArithmeticError(
                'Failed exact obligation: all((c[0, i].denominator == 1 for i in range(len(oldS))))'
            )
    if not len(annihilator) == 1:
        raise ArithmeticError('Failed exact obligation: len(annihilator) == 1')
    residual = [sum((x * y for x, y in zip(row, annihilator[0]))) for row in oldS]
    relation = kernel([residual])
    recovered = basis(
        [
            [sum((t[i] * oldS[i][j] for i in range(len(oldS)))) for j in range(d + 1)]
            for t in relation
        ]
    )
    if not recovered == S:
        raise ArithmeticError('Failed exact obligation: recovered == S')
    first_value, mix = bezout([value(row) for row in J])
    if not first_value == 2**nu:
        raise ArithmeticError('Failed exact obligation: first_value == 2 ** nu')
    first = [sum((t * row[j] for t, row in zip(mix, J))) for j in range(d + 1)]
    correction = [a - b for a, b in zip(first, old)]
    if not (value(first) == 2**nu and value(correction) == 0):
        raise ArithmeticError(
            'Failed exact obligation: value(first) == 2 ** nu and value(correction) == 0'
        )
    root_coordinates = coordinates(correction, oldS)
    if not all((root_coordinates[0, i].denominator == 1 for i in range(len(oldS)))):
        raise ArithmeticError(
            'Failed exact obligation: all((root_coordinates[0, i].denominator == 1 for i in range(len(oldS))))'
        )
    correction_norm = sum((abs(a) * C**j for j, a in enumerate(correction)))
    if lower > 2 ** (2 * nu):
        if not correction_norm > 2 ** (nu + loss) - 2**nu:
            raise ArithmeticError(
                'Failed exact obligation: correction_norm > 2 ** (nu + loss) - 2 ** nu'
            )
    return dict(
        N=N,
        C=C,
        rank=len(B),
        nu=nu,
        primitive_rational_annihilator=annihilator,
        equals_previous_image_intersect_annihilator=True,
        gs_squared_norms=[str(a) for a in gn],
        exact_squared_lower_bound=str(lower),
        excludes_consumer_ball=lower > 2 ** (2 * nu),
        certified_integral_loss_bits=loss if lower > 2 ** (2 * nu) else None,
        reduced_basis=allw,
        best_nonroot_basis_row=best,
        odd_lift_denominator=den,
        full_integral_contact=lift,
        odd_saturated_image=S,
        previous_boundary_polynomial=old,
        new_exact_value_polynomial=first,
        new_exact_value_norm=sum((abs(a) * C**j for j, a in enumerate(first))),
        actual_root_correction=correction,
        actual_root_correction_norm=correction_norm,
        exact_value_correction_lower_bound=2 ** (nu + loss) - 2**nu,
    )
