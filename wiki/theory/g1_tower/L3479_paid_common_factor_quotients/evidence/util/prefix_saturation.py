"""First test of whole-prefix 3-saturation, reconstructed from the source."""

import json
import math
import time
from flint import fmpq_mat, fmpz_mat
from .integral_phases import build
from .projected_layers import lib, short, log2


def rank_mod3(A):
    rows = [[int(A[i, j]) % 3 for j in range(A.ncols())] for i in range(A.nrows())]
    rank = 0
    for j in range(A.ncols()):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][j]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = (rows[pivot], rows[rank])
        inv = pow(rows[rank][j], -1, 3)
        rows[rank] = [v * inv % 3 for v in rows[rank]]
        for i in range(rank + 1, len(rows)):
            c = rows[i][j]
            rows[i] = [(v - c * w) % 3 for v, w in zip(rows[i], rows[rank])]
        rank += 1
        if rank == len(rows):
            break
    return rank


def three_clock(n, tape):
    bits = [
        int(tape == 'prefix' and k >= n // 2)
        or int(tape == 'central' and k >= 3 * n)
        or int(tape == 'alternating' and k % 2)
        for k in range(6 * n + 10)
    ]
    D = [0]
    for bit in bits:
        D.append(D[-1] + bit)
    return lambda k: 29 * k * (k - 1) // 2 + 32 * k + 2 * D[k + 1] + 2


def predicted_index(n, s, tape):
    b = three_clock(n, tape)
    r = n + 1 - 2 * s
    f = b(2 * n + s - 1) - b(2 * n - 1)
    return (
        sum((b(3 * n - 1 - l) for l in range(r)))
        + sum((b(2 * n + 2 * s - 2 - 2 * k) for k in range(s)))
        - sum((b(3 * n - 1 - 2 * k) for k in range(n - s + 1)))
        - r * f
    )


def saturated(n, s, tape, with_basis=False):
    tick = time.monotonic()
    h, E, Q, V = build(n, s, tape)
    W = short.source(n, tape, s)[2]
    dyadic = [w & -w for w in W]
    P = [
        lib.prefix([int(Q[i, j]) for j in range(Q.ncols())], h, 4 * n - s)
        for i in range(Q.nrows())
    ]
    B = fmpz_mat(
        [[int(Q[i, j]) for j in range(Q.ncols())] + P[i] for i in range(Q.nrows())]
    )
    F = fmpz_mat(
        [
            [int(Q[i, j]) // dyadic[j] for j in range(Q.ncols())] + P[i]
            for i in range(Q.nrows())
        ]
    )
    HF = F.transpose().hnf()
    r = F.nrows()
    HF0 = fmpz_mat([[HF[i, j] for j in range(r)] for i in range(r)])
    lib.ck(
        all((HF[i, j] == 0 for i in range(r, HF.nrows()) for j in range(r))),
        'exact certificate: all((HF[i, j] == 0 for i in range(r, HF.nrows()) for j in range(r)))',
    )
    index = abs(int(HF0.det()))
    lo, hi = (0, index.bit_length())
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if index % 3**mid == 0:
            lo = mid
        else:
            hi = mid - 1
    lib.ck(index == 3**lo, 'exact certificate: index == 3 ** lo')
    lib.ck(
        lo == predicted_index(n, s, tape),
        'exact certificate: lo == predicted_index(n, s, tape)',
    )
    Srat = fmpq_mat(HF0.transpose()).inv() * fmpq_mat(F)
    lib.ck(
        all((x.q == 1 for x in Srat)),
        'exact certificate: all((x.q == 1 for x in Srat))',
    )
    S = fmpz_mat([[int(Srat[i, j]) for j in range(Srat.ncols())] for i in range(r)])
    lib.ck(HF0.transpose() * S == F, 'exact certificate: HF0.transpose() * S == F')
    lib.ck(rank_mod3(S) == r, 'exact certificate: rank_mod3(S) == r')
    newU = lib.reduce_paid(
        [[int(S[i, j]) for j in range(Q.ncols())] for i in range(r)], dyadic
    )
    pairs = []
    newrows = []
    newQ = []
    newP = []
    for u in newU:
        q = [u[j] * dyadic[j] for j in range(len(u))]
        p = lib.prefix(q, h, 4 * n - s)
        lib.ck(
            all((lib.coefficient(q, h, k) == 0 for k in range(4 * n - s, 5 * n))),
            'exact certificate: all((lib.coefficient(q, h, k) == 0 for k in range(4 * n - s, 5 * n)))',
        )
        vals = [lib.v2(lib.coefficient(q, h, 5 * n + t)) for t in range(3)]
        lib.ck(
            all((v >= E for v in vals)),
            'exact certificate: all((v >= E for v in vals))',
        )
        pairs.append([sum(q), sum(p)])
        newQ.append(q)
        newP.append(p)
        newrows.append(
            dict(
                full_bits=sum(map(abs, q + p)).bit_length(),
                tail_v2=vals,
                Q_zero=sum(q) == 0,
                P_zero=sum(p) == 0,
                pair_gcd_bits=math.gcd(*q, *p).bit_length(),
            )
        )
    order = sorted(range(r), key=lambda i: newrows[i]['full_bits'])
    first = next((i for i in order if any(pairs[i])))
    second = next(
        (
            i
            for i in order
            if pairs[first][0] * pairs[i][1] != pairs[first][1] * pairs[i][0]
        ),
        None,
    )
    k0 = 3 * n + s - 1
    kappa = n + 2 * s - 1
    three_weight = int(h[kappa].q)
    three_exponent = three_clock(n, tape)(kappa)
    b3 = three_clock(n, tape)
    degree = Q.ncols() - 1
    for j in range(degree + 1):
        exponent = b3(kappa) + sum(
            (
                b3(kappa + 2 * l) - b3(kappa + 2 * l - 1)
                for l in range(1, degree - j + 1)
            )
        )
        lib.ck(
            all((q[j] % 3**exponent == 0 for q in newQ)),
            'full Cramer three-divisibility for each coefficient',
        )
    lib.ck(
        three_weight == 3**three_exponent,
        'exact certificate: three_weight == 3 ** three_exponent',
    )
    lib.ck(
        all((x % 3 == 0 for p in newP for x in p[:k0])),
        'exact certificate: all((x % 3 == 0 for p in newP for x in p[:k0]))',
    )
    Pfree = fmpz_mat([p[k0 : 4 * n - s] for p in newP])
    lib.ck(
        Pfree.ncols() == r and int(Pfree.det()) % 3,
        'exact certificate: Pfree.ncols() == r and int(Pfree.det()) % 3',
    )
    lib.ck(
        all((q[-1] % three_weight == 0 for q in newQ)),
        'exact certificate: all((q[-1] % three_weight == 0 for q in newQ))',
    )
    lib.ck(
        all((x % (3 * three_weight) == 0 for q in newQ for x in q[:-1])),
        'exact certificate: all((x % (3 * three_weight) == 0 for q in newQ for x in q[:-1]))',
    )
    first_index = next((i for i in range(r) if newP[i][k0] % 3))
    unit = newQ[first_index][-1] // three_weight * pow(newP[first_index][k0], -1, 3) % 3
    lib.ck(unit, 'exact certificate: unit')
    lib.ck(
        all(
            (
                (q[-1] // three_weight - unit * p[k0]) % 3 == 0
                for q, p in zip(newQ, newP)
            )
        ),
        'exact certificate: all(((q[-1] // three_weight - unit * p[k0]) % 3 == 0 for q, p in zip(newQ, newP)))',
    )
    EV3 = fmpz_mat([[sum(q) // three_weight, sum(p)] for q, p in zip(newQ, newP)])
    lib.ck(
        rank_mod3(EV3) == min(r, 2), 'exact certificate: rank_mod3(EV3) == min(r, 2)'
    )
    out = dict(
        n=n,
        s=s,
        tape=tape,
        rank=B.nrows(),
        mod3_rank=rank_mod3(B),
        Q_mod3_rank=rank_mod3(Q),
        E=E,
        three_index_exponent=lo,
        new_rows=newrows,
        first=first,
        second=second,
        independent_gain=E
        - max(newrows[first]['full_bits'], newrows[second]['full_bits'])
        if second is not None
        else None,
        three_evaluation_kappa=kappa,
        three_evaluation_exponent=three_exponent,
        three_prefix_minor_unit=True,
        three_evaluation_normalized_rank=rank_mod3(EV3),
        seconds=time.monotonic() - tick,
    )
    if n == 10 and s == 2 and (tape in ('zero', 'central')):
        lib.ck(
            out['independent_gain'] >= (5175 if tape == 'zero' else 4670),
            'finite two-direction full-norm gain',
        )
    return (h, E, fmpz_mat(newQ), fmpz_mat(pairs), out) if with_basis else out
