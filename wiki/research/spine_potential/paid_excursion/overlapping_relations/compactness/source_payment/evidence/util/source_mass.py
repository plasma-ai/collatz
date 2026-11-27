"""Cauchy--Binet source reserve and its fully paid primitive-source lower bound."""

from fractions import Fraction as F
from itertools import combinations
from math import gcd, prod
from pathlib import Path
import sys

UTIL = Path(__file__).resolve().parents[3] / 'evidence' / 'util'
sys.path.append(str(UTIL))
from energy_tests import literal_data, states


def need(v, msg):
    if not v:
        raise RuntimeError(msg)


def det(A):
    n = len(A)
    if n == 0:
        return 1
    M = [list(r) for r in A]
    den = 1
    sgn = 1
    for k in range(n - 1):
        pivot = next((i for i in range(k, n) if M[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            M[k], M[pivot] = M[pivot], M[k]
            sgn = -sgn
        a = M[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                val = a * M[i][j] - M[i][k] * M[k][j]
                need(val % den == 0, 'Bareiss exact division')
                M[i][j] = val // den
            M[i][k] = 0
        den = a
    return sgn * M[-1][-1]


def make(m, h, K, a=3):
    X, O, lam, gamma, hs = literal_data(m, a, h + K + 1)
    b = [int(hs[n] * a ** O[n + 1] / 16**n) for n in range(len(hs))]
    A = [
        [b[i + j] * a ** (O[i + K + 1] + O[j] - O[i + j + 1]) for j in range(K + 1)]
        for i in range(h)
    ]
    for i, row in enumerate(A):
        g = gcd(*row)
        if g:
            A[i] = [v // g for v in row]
    z = [1 / (F((j + 1) ** 2) * lam[j] ** 2) for j in range(K + 1)]
    minors = {
        I: det([[row[j] for j in I] for row in A])
        for I in combinations(range(K + 1), h)
    }
    Gcarry = sum((F(d * d) * prod(z[j] for j in I) for I, d in minors.items()), F(0))
    if not Gcarry:
        return dict(m=m, a=a, h=h, K=K, row_rank_deficient=True)
    gcarry = gcd(*minors.values())
    source_rows = []
    Gsource = F(0)
    Gprimitive = F(0)
    gsource = 0
    identity_mass = F(0)
    for J in combinations(range(K + 1), h + 1):
        v = [(-1) ** k * minors[J[:k] + J[k + 1 :]] for k in range(h + 1)]
        content = gcd(*v)
        if not content:
            continue
        Sraw = sum(vv * X[j] for vv, j in zip(v, J))
        dC = det([[X[j] for j in J]] + [[row[j] for j in J] for row in A])
        need(Sraw == dC, 'cofactor source determinant including sign')
        gsource = gcd(gsource, Sraw)
        zz = prod(z[j] for j in J)
        Gsource += Sraw**2 * zz
        local_denom = sum((F(vv * vv) / z[j] for vv, j in zip(v, J)), F(0))
        identity_mass += zz * local_denom
        if Sraw:
            S = Sraw // content
            need(S % 16**h == 0, 'native source binary divisibility')
            Gprimitive += content**2 * zz
            source_rows.append(
                dict(
                    J=list(J),
                    cofactor_content=content,
                    primitive_vector=[vv // content for vv in v],
                    actual_source=S,
                    source_quotient=S // 16**h,
                    local_squared_reserve=str(F(Sraw * Sraw) / local_denom),
                )
            )
    need(
        identity_mass == (K + 1 - h) * Gcarry,
        'complete extension mass, all columns counted',
    )
    summary, old = states(m, a, h, K)
    if not Gsource:
        need(not old[-1]['feasible'], 'zero source image equals infeasibility')
        return dict(
            m=m,
            a=a,
            h=h,
            K=K,
            row_rank_deficient=False,
            source_feasible=False,
            image=0,
            Gcarry=str(Gcarry),
            Gsource='0',
        )
    need(old[-1]['feasible'], 'nonzero source image equals feasibility')
    reserve = Gsource / Gcarry
    need(
        reserve == old[-1]['source_reserve'],
        'Cauchy--Binet equals full source projection',
    )
    need(gsource % gcarry == 0, 'integer saturated source image')
    image = gsource // gcarry
    need(image % 16**h == 0, 'full source image retains binary gain')
    for r in source_rows:
        need(
            r['actual_source'] % image == 0,
            'primitive subset source belongs to full image',
        )
    bound = image**2 * Gprimitive / Gcarry
    need(0 < bound <= reserve, 'primitive-source lower projection bound')
    # The exact q^2 average is what the arithmetic lower bound discards.
    q_mean = Gsource / (image**2 * Gprimitive)
    need(q_mean >= 1, 'nonzero source quotient not replaced by a small value')
    return dict(
        m=m,
        a=a,
        h=h,
        K=K,
        row_rank_deficient=False,
        source_feasible=True,
        image=image,
        image_quotient=image // 16**h,
        source_reserve=str(reserve),
        primitive_reserve_bound=str(bound),
        energy=float(1 / reserve),
        primitive_energy_bound=float(1 / bound),
        discarded_mean_square=float(q_mean),
        nonzero_subsets=len(source_rows),
        max_source_quotient=max(abs(r['source_quotient']) for r in source_rows),
        Gcarry=str(Gcarry),
        Gsource=str(Gsource),
        Gprimitive=str(Gprimitive),
        complete_terminal_step=4 * (h + K),
        endpoint=X[h + K],
        source_rows=source_rows,
    )


def main():
    cases = [
        (31, 5, 6),
        (31, 5, 7),
        (31, 6, 7),
        (27, 5, 8),
        (63728127, 5, 8),
        (63728127, 6, 10),
        (7, 5, 8, 5),
        (1, 1, 3),
        (-5, 3, 4),
        (-17, 3, 5),
        (2**55 - 1, 2, 4),
    ]
    ans = [make(*case) for case in cases]
    return ans
