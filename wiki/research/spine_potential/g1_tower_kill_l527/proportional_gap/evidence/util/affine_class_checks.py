"""A full-price nonzero-constant lift in a selected actual-source sublattice."""

import math, json, gzip, time, random
from pathlib import Path
from flint import fmpq_poly, fmpq, fmpq_mat, fmpz_mat
from . import scalar_deformation as S
from .asymmetric_windows import expected
from .scalar_common import bank, vp_int

EV = Path(__file__).resolve().parents[1]


def need(x, why):
    if not x:
        raise ValueError(why)


def nint(q):
    return (2 * int(q.p) + int(q.q)) // (2 * int(q.q))


def run(checker):
    start = time.monotonic()
    gap = 36
    shifts = 7
    d = 21
    old = json.loads(
        gzip.decompress(
            (EV / 'assets/real_selection/full_kernel_h6_d14.json.gz').read_bytes()
        )
    )
    rows = [[int(x, 16) for x in row] for row in old['rows']]
    cs, outs = S.columns(6, 3)
    Fs = []
    for row in rows:
        U = [fmpq_poly(row[j * 15 : (j + 1) * 15]) for j in range(80)]
        need(
            all(
                not sum((u * c[e] for u, c in zip(U, cs)), fmpq_poly([]))
                for e in range(5)
            ),
            'complete source constraints',
        )
        Fs.append(sum((u * o[0] for u, o in zip(U, outs)), fmpq_poly([])))
    den = [
        math.lcm(*(int(F[j].q) for F in Fs for j in range(k + 1))) for k in range(gap)
    ]
    pool = [(i, s) for i in range(65) for s in range(shifts + 1)]
    random.Random(19).shuffle(pool)
    desired = 2 * 5 * 3**19
    for n in [60, 80, 100, 120]:
        chosen = pool[:n]
        jets = [
            [int(Fs[i][k - s] * den[k]) if k >= s else 0 for k in range(1, gap)]
            + [int(Fs[i][0]) if s == 0 else 0]
            for i, s in chosen
        ]
        M = fmpz_mat(jets)
        HH = M.hnf()
        axis = [
            i
            for i in range(HH.nrows())
            if HH[i, gap - 1] and all(HH[i, j] == 0 for j in range(gap - 1))
        ]
        C = abs(int(HH[axis[0], gap - 1])) if axis else 0
        print(
            json.dumps(
                dict(
                    stage='subset',
                    n=n,
                    C_bits=C.bit_length(),
                    desired=(C == desired),
                    seconds=time.monotonic() - start,
                )
            ),
            flush=True,
        )
        if C == desired:
            break
    need(C == desired, 'small selected sublattice reaches the known constant class')
    need(M.rank() == gap, 'full rank of the selected jet equations')
    # Direct kernel embedding avoids the enormous intermediate HNF lift.
    eb = max(abs(int(x)).bit_length() for x in M.entries())
    tw = 2**eb
    penalty = 2 ** (4 * eb + 500)
    lattice = fmpz_mat(
        [
            [int(i == j) * (tw if i == n else 1) for j in range(n + 1)]
            + [
                penalty * (int(M[i, j]) if i < n else (-desired if j == gap - 1 else 0))
                for j in range(gap)
            ]
            for i in range(n + 1)
        ]
    )
    print(
        json.dumps(
            dict(
                stage='embedded_affine',
                entry_bits=eb,
                n=n,
                seconds=time.monotonic() - start,
            )
        ),
        flush=True,
    )
    red, TT = lattice.lll(transform=True)
    need(TT * lattice == red and abs(TT.det()) == 1, 'unimodular affine embedding')
    ids = [i for i in range(n + 1) if all(red[i, n + 1 + j] == 0 for j in range(gap))]
    need(len(ids) == n + 1 - gap, 'complete affine kernel')
    zz = fmpz_mat([[TT[i, j] for j in range(n + 1)] for i in ids])
    tc = fmpz_mat([[zz[i, n]] for i in range(zz.nrows())])
    hh, tx = tc.hnf(transform=True)
    need(tx * tc == hh and abs(tx.det()) == 1, 'unimodular affine-coordinate splitting')
    need(abs(hh[0, 0]) == 1, 'exact constant class has an integral lift')
    zz = tx * zz
    z0 = [int(zz[0, j]) for j in range(n)]
    K = fmpz_mat([[zz[i, j] for j in range(n)] for i in range(1, zz.nrows())]).lll()
    need(K * M == fmpz_mat(K.nrows(), gap), 'all homogeneous jet equations')
    image = fmpz_mat([z0]) * M
    need(
        all(image[0, j] == 0 for j in range(gap - 1))
        and abs(image[0, gap - 1]) == desired,
        'exact affine jet image',
    )
    base = fmpz_mat(
        [
            [
                rows[i][j * 15 + k - s] if s <= k < s + 15 else 0
                for j in range(80)
                for k in range(d + 1)
            ]
            for i, s in chosen
        ]
    )
    V = K * base
    weights = [2 ** (j % (d + 1)) for j in range(base.ncols())]
    R = fmpz_mat(
        [
            [int(V[i, j]) * weights[j] for j in range(V.ncols())]
            for i in range(V.nrows())
        ]
    ).lll()
    nonzero = [i for i in range(R.nrows()) if any(R[i, j] for j in range(R.ncols()))]
    R = fmpz_mat([[R[i, j] for j in range(R.ncols())] for i in nonzero])
    target = [
        sum(z0[i] * int(base[i, j]) for i in range(n)) * weights[j]
        for j in range(base.ncols())
    ]
    print(
        json.dumps(
            dict(
                stage='coset',
                null_rank=R.nrows(),
                initial_H_bits=sum(
                    abs(target[j] // weights[j]) for j in range(len(target))
                ).bit_length(),
                seconds=time.monotonic() - start,
            )
        ),
        flush=True,
    )
    G = R * R.transpose()
    nn = R.nrows()
    mu = [[fmpq(0) for _ in range(nn)] for _ in range(nn)]
    B = []
    for i in range(nn):
        for j in range(i):
            mu[i][j] = (
                fmpq(G[i, j]) - sum(mu[i][k] * mu[j][k] * B[k] for k in range(j))
            ) / B[j]
        B.append(fmpq(G[i, i]) - sum(mu[i][k] ** 2 * B[k] for k in range(i)))
        need(B[-1] > 0, 'independent full-price kernel basis')
    for sweep in range(2):
        gp = []
        aa = []
        for i in range(nn):
            gp.append(
                sum(target[j] * int(R[i, j]) for j in range(R.ncols()))
                - sum(mu[i][j] * gp[j] for j in range(i))
            )
            aa.append(gp[-1] / B[i])
        cc = [0] * nn
        for i in range(nn - 1, -1, -1):
            cc[i] = nint(aa[i])
            for j in range(i):
                aa[j] -= cc[i] * mu[i][j]
        target = [
            target[j] - sum(cc[i] * int(R[i, j]) for i in range(nn))
            for j in range(R.ncols())
        ]
    # A dual character gives a lower bound for EVERY lift in this selected
    # integer coset, not only for the representative found by Babai.
    Gi = fmpq_mat(G).inv()
    need(
        Gi * fmpq_mat(G)
        == fmpq_mat([[int(i == j) for j in range(nn)] for i in range(nn)]),
        'exact full-price Gram inverse',
    )
    bt = fmpq_mat(
        [[sum(target[j] * int(R[i, j]) for j in range(R.ncols()))] for i in range(nn)]
    )
    alpha = Gi * bt
    lowers = []
    for i in range(nn):
        dist = abs(alpha[i, 0] - nint(alpha[i, 0]))
        lowers.append(dist**2 / Gi[i, i] / 2 ** (2 * d))
    best = max(range(nn), key=lambda i: lowers[i])
    lower = lowers[best]
    need(lower > 0, 'nontrivial affine character')
    log_lower = (math.log2(int(lower.p)) - math.log2(int(lower.q))) / 2
    lower_power = math.floor(log_lower)
    need(
        lower > 2 ** (2 * lower_power), 'exact integer power in the affine lower bound'
    )
    need(all(x % w == 0 for x, w in zip(target, weights)), 'ordinary integer preimage')
    row = [x // w for x, w in zip(target, weights)]
    U = [fmpq_poly(row[j * (d + 1) : (j + 1) * (d + 1)]) for j in range(80)]
    F = sum((u * o[0] for u, o in zip(U, outs)), fmpq_poly([]))
    Gp = sum((u * o[1] for u, o in zip(U, outs)), fmpq_poly([]))
    need(
        abs(F[0]) == desired and all(F[k] == 0 for k in range(1, gap)),
        'exact nonzero constant and all gap equations',
    )
    need(
        all(
            not sum((u * c[e] for u, c in zip(U, cs)), fmpq_poly([])) for e in range(5)
        ),
        'all exact source equations',
    )
    H = sum(map(abs, row))
    E = max(expected(6, 21, z)[5] for z in range(-1, 3))
    f = F(1) * 2 * 3**E
    g = Gp(1) * 2 * 3**E
    need(f.q == g.q == 1, 'complete original normalization')
    tail = sum(abs(F[k]) for k in range(gap, F.degree() + 1))
    need(
        n == 100 and R.nrows() == 64,
        'specified selected sublattice and full homogeneous rank',
    )
    need(lower > 2**730, 'every selected-class lift has ordinary norm above 2^365')
    need(
        H.bit_length() == 387 and tail > desired,
        'selected representative full price and failed tail guard',
    )
    f, g = int(f), int(g)
    content = math.gcd(f, g)
    f, g = f // content, g // content
    value = vp_int(f * bank(3, 1, 10, 4096) - g, 2)
    need(
        (value, (abs(f) + abs(g)).bit_length(), f * g < 0) == (814, 1165, True),
        'complete primitive selected-class pair',
    )
    checker.check(
        'selected 100-generator minimum-constant class: H>2^365, 387-bit witness', True
    )
