"""Pay exact specialized cancellations in the retained lower-rank LCG bank."""

from paths import OUTPUT

from pathlib import Path
from fractions import Fraction as F
from math import gcd
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from filtration import fixture, kernel, norm1, hnf_rows
from flint import fmpz_mat, fmpz_poly
from util.joint_images import matrix
from util.nonlinear import ev
from util.boundary import require
from util import boundary


def polynomial(AA, BB):
    return {(i, j): c for j, P in enumerate((AA, BB)) for i, c in enumerate(P) if c}


def multiply(P, Q):
    out = {}
    for (i, j), c in P.items():
        for (h, k), e in Q.items():
            out[i + h, j + k] = out.get((i + h, j + k), 0) + c * e
    return {mon: c for mon, c in out.items() if c}


def substituted_order(P, code, cut, cap):
    # Used below only for a linear factor.
    coeff = [0] * cap
    for (i, j), c in P.items():
        if j == 0:
            if i < cap:
                coeff[i] += c
        else:
            require(j == 1, 'linear factor')
            for n in range(i, cap):
                coeff[n] += c * code[cut + n - i]
    return next((n for n, c in enumerate(coeff) if c), None)


if __name__ == '__main__':
    code, N = fixture('lcg_1', [[2, 3], [3, 2]])
    cuts = [23, 27, 46, 94]
    d, m, K, a, b, M = 19, 32, 3, 243, 128, 115
    W = d + 1
    H = matrix(code, cuts, [m] * 4, d, K)
    rows = kernel(H, (K + 1) * W)
    require(len(rows) == 2, 'retained rank-two coefficient lattice')
    values = [
        [ev(row[j * W : (j + 1) * W], a, b, d) for j in range(K + 1)] for row in rows
    ]
    g = gcd(values[0][-1], values[1][-1])
    weights = [values[1][-1] // g, -values[0][-1] // g]
    escaped = [weights[0] * u + weights[1] * v for u, v in zip(*rows)]
    reduced = [weights[0] * u + weights[1] * v for u, v in zip(*values)]
    require(
        reduced[-1] == 0 and reduced[-2] != 0,
        'exact top-Y cancellation leaves degree two',
    )
    require(
        fmpz_mat([escaped]) * H.transpose() == fmpz_mat(1, H.nrows()),
        'formal orders retained',
    )
    common = fmpz_poly(values[0]).gcd(fmpz_poly(values[1]))
    L1 = polynomial([0, 0, 1], [-1, 1, -1, 1])
    L2 = polynomial([0, 0, 1, 2, 1], [-1, -1, 0, 0, 1])
    G = multiply({(7, 0): 1}, multiply(L1, L2))
    cofactor_coords = [
        ([0, 0, 1, 2, 1, -1], [-1, -1, 0, 1, 0, 1]),
        ([0, 0, -1, -1, 2, 2], [1, 0, -2, 0, -1, 1]),
    ]
    for row, (AA, BB) in zip(rows, cofactor_coords):
        product = multiply(G, polynomial(AA, BB))
        require(
            all(
                row[j * W + i] == product.get((i, j), 0)
                for j in range(4)
                for i in range(W)
            ),
            'exact two-variable factorization of retained rows',
        )
    one = kernel(matrix(code, [27], [10], 5, 1), 12)
    require(
        hnf_rows([AA + BB for AA, BB in cofactor_coords], 12) == hnf_rows(one, 12),
        'cofactors are the entire saturated one-tail degree-five order-ten module',
    )
    factor_orders = []
    for cut in cuts:
        v1 = substituted_order(L1, code, cut, 33)
        v2 = substituted_order(L2, code, cut, 33)
        gorder = 7 + v1 + v2
        mod = b**32
        word = sum(((2, 3) if e else (3, 2) for e in code[:cut]), ())
        S, O, E = boundary.data(word)
        z = boundary.source_mod(N, S, O, E, 36 * mod)
        num = M * z + 136
        require(num % 36 == 0, 'actual normalized source cut')
        A = a * (num // 36) % mod
        U1 = M * a * b * b + A * (a - b) * (a * a + b * b)
        U2 = M * (b**4 + 2 * a * b**3 + a * a * b * b) + A * (a**4 + a**3 * b - b**4)
        JG = b**7 * U1 * U2
        require(
            JG % b**gorder == 0, 'exact forced modulus of the positive common factor'
        )
        for AA, BB in cofactor_coords:
            JC = M * ev(AA, a, b, 5) - A * ev(BB, a, b, 5)
            require(
                JC % b ** (32 - gorder) == 0,
                'residual one-tail price retains its index',
            )
        factor_orders.append(
            dict(
                cut=cut,
                factor_orders=[v1, v2],
                common_order=gorder,
                residual_order=32 - gorder,
                original_A_mod=A,
            )
        )
    recs = []
    for name, row, vec in [
        ('basis0', rows[0], values[0]),
        ('basis1', rows[1], values[1]),
        ('top_cancelled', escaped, reduced),
    ]:
        ell = max(j for j, c in enumerate(vec) if c)
        bound = 1 + 2 * sum(F(abs(vec[j]), abs(vec[ell])) for j in range(ell))
        # |A_i/M| > 3^N > 2^N at every original positive cut. Once above
        # this bound, |homogenized value| >= |leading term|/2.
        integer_bound = (bound.numerator + bound.denominator - 1) // bound.denominator
        require(
            N > integer_bound.bit_length() + 7 * m + 2,
            'original source dominates all cancellation',
        )
        rec = dict(
            name=name,
            row=row,
            evaluated_coefficients=vec,
            Y_degree=ell,
            coefficient_l1=max(norm1(row[j * W : (j + 1) * W]) for j in range(K + 1)),
            root_bound_ceiling=integer_bound,
            actual_value_exceeds_modulus_at_every_original_cut=True,
        )
        recs.append(rec)
        print(
            name,
            'Y degree',
            ell,
            'coefficient l1 bits',
            rec['coefficient_l1'].bit_length(),
            'dominance threshold bits',
            integer_bound.bit_length(),
            flush=True,
        )
    result = dict(
        original_N=N,
        cuts=cuts,
        orders=[m] * 4,
        d=d,
        K=K,
        combination_weights=weights,
        common_specialized_factor=list(map(int, common.coeffs())),
        common_factor_degree=common.degree(),
        rows=recs,
    )
    result.update(
        common_factor_bivariate=[[i, j, c] for (i, j), c in sorted(G.items())],
        cofactor_coords=cofactor_coords,
        factor_orders=factor_orders,
        cofactors_equal_saturated_one_tail=True,
    )
    print(
        'specialized gcd degree',
        common.degree(),
        'top-cancellation weights bits',
        [abs(w).bit_length() for w in weights],
        flush=True,
    )
    (OUTPUT / 'fixed_bank.json').write_text(json.dumps(result, indent=1) + '\n')
    print('ALL SPECIALIZATION CHECKS PASS', flush=True)
