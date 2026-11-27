"""Complete odd images and weighted minima on restricted source supports.

The source and two-dimensional reduction use L3353's retained exact core.
This module computes a rational kernel and saturates at two, avoiding a
large integer LLL. All mathematical checks survive python -O.
"""

from fractions import Fraction as F
from math import gcd, log2
from pathlib import Path
import importlib.util
import sys
import time
from flint import fmpq_mat, fmpz_mat
from checks import check

spec = importlib.util.spec_from_file_location(
    'rectangular_source_core',
    Path(__file__).resolve().parents[3]
    / 'L3353_rectangular_odd_filters/evidence/util/core.py',
)
c = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)
sys.set_int_max_str_digits(0)


def stage_supports(word, stages):
    ordinal = [0]
    for b in word:
        ordinal.append(ordinal[-1] + b)
    return [dict(q=s['q'], m=ordinal[s['anchor']], d=s['depth']) for s in stages]


def kernel_at_two(A):
    """Rational nullspace, then saturation only at two.

    A full-rank mod-two row minor certifies that these integer rows
    span ker(A) over Z_(2). Odd basis indices need not be removed.
    """
    rr = []
    for i in range(A.nrows()):
        row = [int(A[i, j]) for j in range(A.ncols())]
        g = gcd(*row)
        if g:
            rr.append([v // g for v in row])
    if not rr:
        return fmpz_mat(
            [[int(i == j) for j in range(A.ncols())] for i in range(A.ncols())]
        )
    B, nullity = fmpz_mat(rr).nullspace()
    if not nullity:
        return fmpz_mat(0, A.ncols())
    K = []
    for j in range(nullity):
        row = [int(B[i, j]) for i in range(B.nrows())]
        g = gcd(*row)
        K.append([v // g for v in row])
    divisions = 0
    while True:
        piv = {}
        relation = 0
        for i, row in enumerate(K):
            bits = sum(((v & 1) << j for j, v in enumerate(row)))
            rel = 1 << i
            while bits:
                p = (bits & -bits).bit_length() - 1
                if p not in piv:
                    piv[p] = (bits, rel)
                    break
                b, r = piv[p]
                bits ^= b
                rel ^= r
            if not bits:
                relation = rel
                break
        if not relation:
            break
        inds = [i for i in range(nullity) if relation >> i & 1]
        row = [sum((K[i][j] for i in inds)) for j in range(A.ncols())]
        check(all((v % 2 == 0 for v in row)), 'all((v % 2 == 0 for v in row))')
        g = gcd(*row)
        check(g % 2 == 0, 'g % 2 == 0')
        K[inds[-1]] = [v // g for v in row]
        divisions += 1
    result = fmpz_mat(K)
    check(
        result * A.transpose() == fmpz_mat(nullity, A.nrows()),
        'result * A.transpose() == fmpz_mat(nullity, A.nrows())',
    )
    return result


def restricted(word, n, N, support, a=3, eta=1, Y=2**89):
    start = time.monotonic()
    f, J, tau = c.source_data(word, N + 1, eta)
    rows = [[f[m + j] for m in support] for j in range(1, N - n)]
    A = fmpz_mat(rows)
    K = kernel_at_two(A)
    out = dict(n=n, N=N, support=len(support), kernel=K.nrows(), a=a, eta=eta)
    if not K.nrows():
        return out
    check(
        K * A.transpose() == fmpz_mat(K.nrows(), A.nrows()),
        'K * A.transpose() == fmpz_mat(K.nrows(), A.nrows())',
    )
    weights = [2 ** (n - m) * a**m for m in support]
    num = [f[0]]
    for m in range(1, n + 1):
        num.append(a * num[-1] + 2**m * f[m])
    T = fmpz_mat([[weights[j], 2 ** (n - m) * num[m]] for j, m in enumerate(support)])
    I = K * T
    out['image_rank'] = I.rank()
    if I.rank() != 2:
        out['seconds'] = time.monotonic() - start
        return out
    IH, IU = I.hnf(transform=True)
    check(IU * I == IH, 'IU * I == IH')
    h1, h12, h2 = map(int, (IH[0, 0], IH[0, 1], IH[1, 1]))
    a2, c2 = (2 ** c.Q.val(h1, 2), 2 ** c.Q.val(h2, 2))
    b2 = h12 * pow(h1 // a2, -1, c2) % c2 if c2 > 1 else 0
    B = fmpz_mat(
        [[K[i, j] * weights[j] for j in range(K.ncols())] for i in range(K.nrows())]
    )
    E = fmpq_mat(B * B.transpose())
    R = E.solve(fmpq_mat(I))
    metric = (fmpq_mat(I.transpose()) * R).inv()
    form = [[c.Q.fq(metric[i, j]) for j in range(2)] for i in range(2)]
    red, steps = c.Q.gauss([[a * a2, a * b2 % c2], [0, c2]], form)
    w = red[0] if red[0][1] % a else red[1]
    check(w[0] % a == 0 and w[1] % a != 0, 'w[0] % a == 0 and w[1] % a != 0')
    image_gcd = gcd(*w)
    check(
        image_gcd > 0 and image_gcd & image_gcd - 1 == 0,
        'image_gcd > 0 and image_gcd & image_gcd - 1 == 0',
    )
    mu2 = c.Q.quadratic(w, w, form)
    lift = fmpq_mat([w]) * metric * R.transpose() * fmpq_mat(K)
    check(lift * fmpq_mat(T) == fmpq_mat([w]), 'lift * fmpq_mat(T) == fmpq_mat([w])')
    l1 = sum((abs(c.Q.fq(lift[0, j])) * weights[j] for j in range(len(support))))
    price = abs(Y) + sum((abs(F(f[m] * 2**m, a**m)) for m in range(n + 1)))
    M = N + J[N - n - 1]
    rho2 = c.Q.quadratic([1, -Y], [1, -Y], form)
    g = gcd(a2 * Y + b2, c2)
    rootmult = a2 * c2 // g
    residue = c.Q.bank_residue(word, M + 8, a, eta)
    check((w[0] * residue + w[1]) % 2**M == 0, '(w[0] * residue + w[1]) % 2 ** M == 0')
    cert = l1 * price < 2**M
    check(
        not cert or (Y - residue) % 2**M != 0, 'not cert or (Y - residue) % 2 ** M != 0'
    )
    out.update(
        M=M,
        guard=True,
        log_mu=c.bitlog(mu2) / 2,
        normalized=c.bitlog(mu2) / 2 - n * log2(a),
        margin=M - c.bitlog(l1) - c.bitlog(price),
        cert=cert,
        log_value_ideal=c.bitlog(g),
        log_root_multiplier=c.bitlog(rootmult),
        log_root_norm=c.bitlog(rho2) / 2 + c.bitlog(rootmult),
        seconds=time.monotonic() - start,
    )
    return out


def mat_list(A):
    return [[c.Q.fq(A[i, j]) for j in range(A.ncols())] for i in range(A.nrows())]


def v2(q):
    q = F(q)
    return None if not q else c.Q.val(q.numerator, 2) - c.Q.val(q.denominator, 2)


def snapshot(f, J, n, N, support, a, Y):
    A = fmpz_mat([[f[m + j] for m in support] for j in range(1, N - n)])
    K = kernel_at_two(A)
    weights = [2 ** (n - m) * a**m for m in support]
    nums = [f[0]]
    for m in range(1, n + 1):
        nums.append(a * nums[-1] + 2**m * f[m])
    T = fmpz_mat([[weights[j], 2 ** (n - m) * nums[m]] for j, m in enumerate(support)])
    I = K * T
    ans = dict(n=n, N=N, kernel=K.nrows(), image_rank=I.rank(), K=K, T=T)
    if I.rank() != 2:
        return ans
    IH, IU = I.hnf(transform=True)
    h1, h12, h2 = map(int, (IH[0, 0], IH[0, 1], IH[1, 1]))
    a2, c2 = (2 ** c.Q.val(h1, 2), 2 ** c.Q.val(h2, 2))
    b2 = h12 * pow(h1 // a2, -1, c2) % c2 if c2 > 1 else 0
    H = fmpq_mat([[a2, b2], [0, c2]])
    Hraw = fmpq_mat([[h1, h12], [0, h2]])
    canonical = IU * K
    first = fmpq_mat([[canonical[i, j] for j in range(K.ncols())] for i in range(2)])
    lifts = H * Hraw.inv() * first
    check(lifts * fmpq_mat(T) == H, 'lifts * fmpq_mat(T) == H')
    check(
        all((c.Q.fq(v).denominator % 2 for v in lifts.entries())),
        'all((c.Q.fq(v).denominator % 2 for v in lifts.entries()))',
    )
    B = fmpz_mat(
        [[K[i, j] * weights[j] for j in range(K.ncols())] for i in range(K.nrows())]
    )
    E = fmpq_mat(B * B.transpose())
    R = E.solve(fmpq_mat(I))
    Q = (fmpq_mat(I.transpose()) * R).inv()
    form = mat_list(Q)
    red, _ = c.Q.gauss([[a * a2, a * b2 % c2], [0, c2]], form)
    w = red[0] if red[0][1] % a else red[1]
    mu2 = c.Q.quadratic(w, w, form)
    lift = fmpq_mat([w]) * Q * R.transpose() * fmpq_mat(K)
    l1 = sum((abs(c.Q.fq(lift[0, j])) * weights[j] for j in range(len(support))))
    price = abs(Y) + sum((abs(F(f[m] * 2**m, a**m)) for m in range(n + 1)))
    M = N + J[N - n - 1]
    ans.update(
        I=I,
        E=E,
        R=R,
        Q=Q,
        canonical=canonical,
        lifts=lifts,
        a2=a2,
        b2=b2,
        c2=c2,
        mu2=mu2,
        w=w,
        l1=l1,
        price=price,
        M=M,
        ideal=gcd(a2 * int(Y) + b2, c2) if F(Y).denominator == 1 else None,
        area_index=a2 * c2,
    )
    return ans
