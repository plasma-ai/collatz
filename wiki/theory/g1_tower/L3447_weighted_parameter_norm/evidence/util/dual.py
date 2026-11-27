"""Exact dual-lattice first test, with rigorous Gram-Schmidt lower bounds."""

import json, math, sys
from flint import fmpz_mat, fmpq_mat, fmpq
from .kernel import coeffs, carry, kernel


def logq(q):
    return (
        math.log2(abs(int(q.numerator))) - math.log2(int(q.denominator)) if q else None
    )


def run(D, control):
    L = 9 * D // 5 + 1
    cs = (carry if control else coeffs)(L + 5)
    B = fmpz_mat(kernel(cs, D, L)).lll()
    R = fmpq_mat(B)
    G = R * R.transpose()
    Y = G.inv() * R
    den = math.lcm(
        *(int(Y[i, j].denominator) for i in range(Y.nrows()) for j in range(Y.ncols()))
    )
    Yi = fmpz_mat(
        [[int(Y[i, j] * den) for j in range(Y.ncols())] for i in range(Y.nrows())]
    )
    H = Yi.lll()
    HH = fmpq_mat(H) * fmpq_mat(H).transpose()
    E = HH.tolist()
    gs = []
    for k in range(H.nrows()):
        a = E[k][k]
        check('a > 0', a > 0)
        gs.append(a)
        for i in range(k + 1, H.nrows()):
            for j in range(k + 1, H.nrows()):
                E[i][j] -= E[i][k] * E[k][j] / a
    n2 = [HH[i, i] for i in range(H.nrows())]
    j = min(range(len(n2)), key=lambda i: n2[i])
    result = dict(
        D=D,
        L=L,
        control=control,
        r=H.nrows(),
        dual_lambda1_log_lower=round(
            min((logq(q) for q in gs)) / 2 - math.log2(den), 3
        ),
        dual_lambda1_log_upper=round(logq(n2[j]) / 2 - math.log2(den), 3),
        dual_basis_norm_logs=sorted(
            (round(logq(q) / 2 - math.log2(den), 2) for q in n2)
        ),
        dual_geomean_log=round(-logq(G.det()) / (2 * H.nrows()), 3),
    )
    if control:
        check("'control minimum not certified by the exact bounds'", min(gs) == n2[j])
        z = [256**i * 6561 ** (D - i) for i in range(D + 1)]
        z = fmpq_mat([[a] for a in z + [2187 * a for a in z]])
        bz = R * z
        check(
            'all((int(bz[i, 0]) % (1 << 8 * L) == 0 for i in range(B.nrows())))',
            all((int(bz[i, 0]) % (1 << 8 * L) == 0 for i in range(B.nrows()))),
        )
        proj = R.transpose() * G.inv() * bz
        u = fmpq_mat([[H[j, i] / fmpq(den)] for i in range(H.ncols())])
        dot = (proj.transpose() * u)[0, 0]
        normp = (proj.transpose() * proj)[0, 0]
        normu = (u.transpose() * u)[0, 0]
        result['shortest_is_projected_value_functional'] = dot * dot == normp * normu
        result['value_functional_projection_log_norm'] = round(
            logq(normp) / 2 - 8 * L, 3
        )
        result['unprojected_value_functional_log_norm'] = round(
            logq((z.transpose() * z)[0, 0]) / 2 - 8 * L, 3
        )
        result['scale_to_projected_functional'] = str(dot / normp * (1 << 8 * L))
    return result


CHECKER = None


def check(label, condition):
    if CHECKER is None:
        raise RuntimeError('evidence checker not initialized')
    if not CHECKER.check(label, bool(condition)):
        raise ArithmeticError(label)
