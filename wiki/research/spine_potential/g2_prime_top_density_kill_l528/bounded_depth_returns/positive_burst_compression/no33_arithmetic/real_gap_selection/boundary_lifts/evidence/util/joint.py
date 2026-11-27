"""One exact bound charging quotient equations, modular rank and actual lifts."""

from common import *
from boundary import boundary, determinant, germ_stats


def independent_columns_mod2(A):
    piv = {}
    selected = []
    for j in range(A.ncols()):
        v = sum((int(A[i, j]) % 2 << i for i in range(A.nrows())))
        while v:
            bit = v.bit_length() - 1
            if bit not in piv:
                piv[bit] = v
                selected.append(j)
                break
            v ^= piv[bit]
        if len(selected) == A.nrows():
            return selected
    return selected


def joint_lift():
    obj = load('center_six.json')
    V = fmpz_mat(obj['V'])
    C = fmpz_mat(obj['C'])
    n = 6
    D = 33
    rows = [
        [P([V[i, k * 34 + a] for a in range(34)]) for k in range(13)] for i in range(66)
    ]
    ph = phi_bits(n, center_bits(n))
    beta = [tuple((int(p[0]) for p in boundary(n, ph, row))) for row in rows]
    J = fmpz_mat(
        [[C[i, j] for j in range(66)] for i in range(6)]
        + [[beta[j][a] for j in range(66)] for a in range(2)]
    )
    indices = independent_columns_mod2(J)
    require(len(indices) == 8, 'len(indices) == 8')
    B = fmpz_mat([[J[i, j] for j in indices] for i in range(8)])
    delta = int(B.det())
    require(delta % 2, 'delta % 2')
    inv = fmpq_mat(B).inv()
    weights = [[int(delta * inv[j, 6 + a]) for j in range(8)] for a in range(2)]
    require(
        all(((delta * inv[j, 6 + a]).q == 1 for a in range(2) for j in range(8))),
        'all(((delta * inv[j, 6 + a]).q == 1 for a in range(2) for j in range(8)))',
    )
    lifted = []
    for a in range(2):
        w = fmpz_mat([[x] for x in weights[a]])
        target = fmpz_mat([[delta * int(i == 6 + a)] for i in range(8)])
        require(B * w == target, 'B * w == target')
        row = [
            sum((wgt * rows[j][k] for wgt, j in zip(weights[a], indices)), ZERO)
            for k in range(13)
        ]
        require(poly_kernel_ok(n, ph, row), 'poly_kernel_ok(n, ph, row)')
        require(
            tuple((int(p[0]) for p in boundary(n, ph, row)))
            == (delta * int(a == 0), delta * int(a == 1)),
            'tuple((int(p[0]) for p in boundary(n, ph, row))) == (delta * int(a == 0), delta * int(a == 1))',
        )
        lifted.append(row)
    H = max((abs(int(c)) for j in indices for p in rows[j] for c in p.coeffs()))
    bmax = max((abs(int(c)) for c in B.entries()))
    height_bound = math.factorial(8) * bmax**7 * H
    actualH = [max((abs(int(c)) for p in row for c in p.coeffs())) for row in lifted]
    require(
        all((h <= height_bound for h in actualH)),
        'all((h <= height_bound for h in actualH))',
    )
    vals = [evaluate(row) for row in lifted]
    E, precision = E_V(n)
    H_eval = max((abs(c) for row in vals for c in row))
    strict_floor = math.floor(
        surplus_of(n, max(vals, key=lambda v: max((abs(c) for c in v))))
    )
    require(
        2**strict_floor * 5 * H_eval * 3**E < 2**precision,
        '2 ** strict_floor * 5 * H_eval * 3 ** E < 2 ** precision',
    )
    require(
        2**329 * 5 * 9**D * (D + 1) * height_bound * 3**E < 2**precision,
        '2 ** 329 * 5 * 9 ** D * (D + 1) * height_bound * 3 ** E < 2 ** precision',
    )
    require(
        rank([full_pair(n, v, center_bits(n)) for v in vals]) == 2,
        'rank([full_pair(n, v, center_bits(n)) for v in vals]) == 2',
    )
    stats = germ_stats(determinant(n, ph, *lifted))
    require(stats['actual'] == 0, "stats['actual'] == 0")
    out = dict(
        indices=indices,
        odd_minor=delta,
        matrix_max=bmax,
        input_height=H,
        lift_weights=weights,
        output_heights=actualH,
        height_bound=height_bound,
        surplus=[surplus_of(n, v) for v in vals],
        strict_surplus_floor=strict_floor,
        conservative_surplus=precision
        - E * math.log2(3)
        - math.log2(5)
        - D * math.log2(9)
        - math.log2(D + 1)
        - math.log2(height_bound),
        determinant=stats,
        rows=[[[int(c) for c in p.coeffs()] for p in row] for row in lifted],
    )
    return out


def expensive_control():
    for K in (16, 256, 2**128):
        V = [[2 * K, 1, 0], [K, 0, 1]]
        beta = fmpz_mat([[1, 0], [0, 1]])
        require(beta.det() == 1, 'beta.det() == 1')
        input_height = max((abs(a) for row in V for a in row))
        require(
            input_height == 2 * K and 2 * input_height == 4 * K,
            'input_height == 2 * K and 2 * input_height == 4 * K',
        )
        for u in range(-4, 5):
            for v in (-5, -3, -1, 1, 3, 5):
                require(abs(K * (2 * u + v)) >= K, 'abs(K * (2 * u + v)) >= K')
