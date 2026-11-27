"""Exact integral dual splitting and first tests of the gluing matrix.

Only finite diagnostics. All transformations and squared norms are rational.
The original quotient metric is retained, including all source coordinates.
"""

import sys
import json
import math
import time

from flint import fmpq_mat, fmpz_mat, fmpq
from util.covolume_dual import build, logq, reduce_gram
from util.asymmetric_windows import require


def emit(**kw):
    print(json.dumps(kw), flush=True)


def nint(x):
    return (2 * int(x.p) + int(x.q)) // (2 * int(x.q))


def run(h, a):
    start = time.monotonic()
    d = build(h, a)
    ids = [i for i in range(60) if all(d['EL'][i, j] == 0 for j in range(60, 65))]
    ins = fmpq_mat([[int(j == ids[i]) for i in range(55)] for j in range(60)])
    ext = fmpq_mat(d['ET']).inv() * ins
    phys = d['L'].inv() * ext
    J = fmpq_mat(
        [
            [
                phys[20 * s + (20 - e if e else 0), j] / (40 if e else 20)
                for j in range(55)
            ]
            for s in (1, 2)
            for e in range(20)
        ]
    )
    den = math.lcm(*(int(x.q) for x in J.entries()))
    Dm = fmpz_mat([[int(J[j, i] * den) for j in range(40)] for i in range(55)])
    H, T = Dm.hnf(transform=True)
    require(T * Dm == H and abs(T.det()) == 1, 'full integral splitting')
    S = fmpz_mat([[T[i, j] for j in range(55)] for i in range(40)])
    R = fmpz_mat([[T[i, j] for j in range(55)] for i in range(40, 55)])
    require(R * Dm == fmpz_mat(15, 40), 'pure A kernel')
    R, Upre = R.lll(transform=True)
    Hdual = d['Q'].inv()
    GA = fmpq_mat(R) * Hdual * fmpq_mat(R.transpose())
    UA, GA, llA = reduce_gram(GA, passes=50)
    R = UA * R
    GAI = GA.inv()
    Phi = fmpq_mat(S) * Hdual * fmpq_mat(R.transpose()) * GAI
    G0 = fmpq_mat(S) * Hdual * fmpq_mat(S.transpose()) - Phi * GA * Phi.transpose()
    U0, G0, ll0 = reduce_gram(G0, passes=80)
    S = U0 * S
    Phi = fmpq_mat(U0) * Phi
    nearest = fmpz_mat([[nint(Phi[i, j]) for j in range(15)] for i in range(40)])
    S = S - nearest * R
    Phi = Phi - fmpq_mat(nearest)
    split = fmpz_mat(
        [[S[i, j] for j in range(55)] for i in range(40)]
        + [[R[i, j] for j in range(55)] for i in range(15)]
    )
    require(
        abs(split.det()) == 1, 'reduced integral split is a basis of the exact dual'
    )
    require(
        fmpq_mat(S) * Hdual * fmpq_mat(R.transpose()) == Phi * GA,
        'exact gluing cross block',
    )
    require(
        fmpq_mat(S) * Hdual * fmpq_mat(S.transpose())
        == G0 + Phi * GA * Phi.transpose(),
        'exact gluing diagonal block',
    )
    require(GA.det() * G0.det() * d['Q'].det() == 1, 'exact volume split')
    # Every reduced Q0-dual row is an actual B lattice element. Pay its
    # integral A coset using each coordinate of the inverse Gram matrix.
    row_lower = []
    row_upper = []
    for i in range(40):
        lower = G0[i, i] + max(Phi[i, j] ** 2 / GAI[j, j] for j in range(15))
        prow = fmpq_mat([[Phi[i, j] for j in range(15)]])
        upper = G0[i, i] + (prow * GA * prow.transpose())[0, 0]
        require(0 < lower <= upper, 'certified reduced-row fiber bounds')
        row_lower.append(logq(lower) / 2)
        row_upper.append(logq(upper) / 2)
    # Bounded coefficient combinations are only a first test of resonance;
    # the full ellipsoid has exponentially larger coefficients.
    best = None
    tested = 0
    for i in range(40 if h == 6 else 0):
        for j in range(i + 1, 40):
            for sign in (-1, 1):
                pp = [Phi[i, k] + sign * Phi[j, k] for k in range(15)]
                pp = [x - nint(x) for x in pp]
                rr = G0[i, i] + G0[j, j] + 2 * sign * G0[i, j]
                lower = rr + max(pp[k] ** 2 / GAI[k, k] for k in range(15))
                ll = logq(lower) / 2
                if best is None or ll < best[0]:
                    best = (ll, i, j, sign)
                tested += 1
    out = dict(
        h=h,
        a=a,
        logcovQ=logq(d['Q'].det()) / 2,
        logcovA=logq(GA.det()) / 2,
        logcovQ0=-logq(G0.det()) / 2,
        pure_A_range=[min(llA), max(llA)],
        Q0dual_range=[min(ll0), max(ll0)],
        reduced_row_fiber_lower_range=[min(row_lower), max(row_lower)],
        reduced_row_fiber_upper_range=[min(row_upper), max(row_upper)],
        pair_tests=tested,
        pair_best_lower=best,
        phi_max_denominator_bits=max(int(x.q).bit_length() for x in Phi.entries()),
        seconds=time.monotonic() - start,
    )
    emit(stage='gluing_first_test', **out)


if __name__ == '__main__':
    run(int(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) > 2 else 3)
