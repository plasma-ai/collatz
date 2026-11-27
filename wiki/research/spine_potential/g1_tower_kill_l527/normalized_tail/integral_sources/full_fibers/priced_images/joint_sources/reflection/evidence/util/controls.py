"""Exact complementary collapse, scalar recurrence, and cyclic controls."""

from .checks import ck
import json
from fractions import Fraction as F
from flint import nmod_mat
from .endpoints import exponent, solve, convolve
from .images import source_bank


def eliminate(matrix):
    n = len(matrix)
    ee, oo = (list(range(0, n, 2)), list(range(1, n, 2)))
    dd = [[matrix[i][j] for j in oo] for i in oo]
    rhs = [[matrix[i][j] for j in ee] for i in oo]
    sol = solve(dd, rhs)
    result = [
        [
            matrix[i][j] - sum((matrix[i][oo[k]] * sol[k][l] for k in range(len(oo))))
            for l, j in enumerate(ee)
        ]
        for i in ee
    ]
    return result


def modular_rank(matrix, prime=1000003):
    reduced = [
        [x.numerator % prime * pow(x.denominator, -1, prime) % prime for x in row]
        for row in matrix
    ]
    return nmod_mat(reduced, prime).rank()


def replay():
    q = F(2, 3)
    for cap, anchor in ((256, 8), (512, 16)):
        rho, info = source_bank(cap, anchor)
        S = T = E = reference = 0
        j = 0
        while T < cap:
            d = 6 + j + j.bit_count() % 2
            if j == anchor:
                ck(info == (S, T, E, d), 'info == (S, T, E, d)')
            reference = (reference - (1 << T) * pow(3, -(S + d), 1 << cap)) % (1 << cap)
            E = 3**d * E + (1 << T)
            S += d
            T += 1 + 7 + j + (j + 1).bit_count() % 2
            j += 1
        ck(reference == rho, 'reference == rho')
    ap, bp = ([F(1), F(0), F(-1)], [F(0), F(1, 2), F(1, 2)])
    am, bm = ([F(1), F(-2), F(1)], [F(0), F(1, 2), F(-1, 2)])
    ck(convolve(ap, bm) == convolve(am, bp), 'convolve(ap, bm) == convolve(am, bp)')
    for a, b in ((ap, bp), (am, bm)):
        ck(b[0] == 0 and b[1] == a[0] / 2, 'b[0] == 0 and b[1] == a[0] / 2')
        ck(
            b[2] + a[2] / 2 == 0 and b[1] + a[1] / 2 + a[2] / 2 == 0,
            'b[2] + a[2] / 2 == 0 and b[1] + a[1] / 2 + a[2] / 2 == 0',
        )
    print(
        json.dumps(
            dict(
                test='complement_h2',
                evaluated_rank=1,
                common_core='(1-z)Y+z/2',
                plus_multiplier='1+z',
                minus_multiplier='1-z',
            )
        ),
        flush=True,
    )
    ck(
        F(8, 81) - 2 * q**8 / (1 - q**4) == F(8, 5265) > 0,
        'F(8, 81) - 2 * q ** 8 / (1 - q ** 4) == F(8, 5265) > 0',
    )
    ck(
        all((exponent(k + 1) - exponent(k) >= 4 for k in range(4, 100))),
        'all((exponent(k + 1) - exponent(k) >= 4 for k in range(4, 100)))',
    )
    print(
        json.dumps(dict(test='tau_spectral_bound', lower='8/5265', upper='5')),
        flush=True,
    )
    h = 32
    matrix = [[q ** exponent(abs(i - j)) for j in range(h + 1)] for i in range(h + 1)]
    for level in (1, 2):
        matrix = eliminate(matrix)
        n = len(matrix)
        displacement = [
            [matrix[i + 1][j + 1] - matrix[i][j] for j in range(n - 1)]
            for i in range(n - 1)
        ]
        rank = modular_rank(displacement)
        ck(rank == (2, 6)[level - 1], 'rank == (2, 6)[level - 1]')
        print(
            json.dumps(
                dict(
                    test='binary_displacement',
                    h=h,
                    level=level,
                    size=n,
                    modular_rank_lower_bound=rank,
                    prime=1000003,
                )
            ),
            flush=True,
        )
    for Y in (1, 8, 4):
        for W in (8, 16):
            r = 2**W - Y
            rows = ((1, r), (1, r + 2 ** (W + 1)))
            det = rows[0][0] * rows[1][1] - rows[1][0] * rows[0][1]
            ck(det == 2 ** (W + 1), 'det == 2 ** (W + 1)')
            ck(
                all(((u * Y + v) % 2 ** (W + 1) == 2**W for u, v in rows)),
                'all(((u * Y + v) % 2 ** (W + 1) == 2 ** W for u, v in rows))',
            )
    print(
        json.dumps(
            dict(
                test='positive_bank_index_controls',
                banks=[1, 8, 4],
                index_excess=1,
                consequence='positive price saving is bounded by log2(max(1,Y))',
            )
        ),
        flush=True,
    )
