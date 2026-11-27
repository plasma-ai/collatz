"""Coupled failure shifts of one genuine coefficient coset (exact).

For a bank (z0, ts): K = {c: sum c = sum c z_tau = 0}; c_* has initial
multiplier d, K0 = ker(lambda). For shift k, F_k(c) in Z^2 is the
original-source form 2^(N+k) (sum c P_(tau+k), sum c R_(tau+k)), its
evaluation e_k(c) = F_k(c).(z0,1) = 2^(N+k) sum c z_(tau+k).
Outputs: failure shifts, joint image rank/index versus product, the
two-shift / (r+1)-shift eliminant as a polynomial in Z, its exact value
at z0, its precision and height, and the consumer comparison.
"""

import json, sys, itertools
from math import gcd
from fractions import Fraction
from sympy import Matrix, Poly, symbols, ZZ
from sympy.matrices.normalforms import hermite_normal_form

sys.path.insert(0, sys.argv[1])
from util.checks import require
from util.relations import history, v2
from util.cosets import kernel_basis, image, egcd

Z = symbols('Z')


def v3(n):
    n = abs(n)
    k = 0
    while n and n % 3 == 0:
        n //= 3
        k += 1
    return k


def setup(z0, ts, kmax):
    hist = history(z0, steps=max(ts) + kmax + 2)
    vals = [hist[0][t] for t in ts]
    C = kernel_basis(vals)
    idx = next(i for i, c in enumerate(C) if image(hist, ts, c, 0)[0])
    C[0], C[idx] = C[idx], C[0]
    for j in range(1, len(C)):
        a = image(hist, ts, C[0], 0)[0]
        b = image(hist, ts, C[j], 0)[0]
        if b == 0:
            continue
        g, s, t = egcd(a, b)
        o0, oj = C[0], C[j]
        C[0] = [s * x + t * y for x, y in zip(o0, oj)]
        C[j] = [-(b // g) * x + (a // g) * y for x, y in zip(o0, oj)]
    d = image(hist, ts, C[0], 0)[0]
    if d < 0:
        C[0] = [-x for x in C[0]]
        d = -d
    require(
        image(hist, ts, C[0], 0) == [d, -d * z0],
        'coupled_shifts: image(hist, ts, C[0], 0) == [d, -d * z0]',
    )
    require(
        all((image(hist, ts, c, 0) == [0, 0] for c in C[1:])),
        'coupled_shifts: all((image(hist, ts, c, 0) == [0, 0] for c in C[1:]))',
    )
    return hist, C, d


def ev(F, z0):
    return F[0] * z0 + F[1]


def gram_det(cols):
    M = Matrix(cols).T  # rows = coordinates
    return int((M.T * M).det())


def rank(cols):
    return Matrix(cols).T.rank() if cols else 0


def Qform(F, z0):
    """Primitive original-source ratio 2^prec/height for a linear form."""
    e = ev(F, z0)
    if e == 0:
        return None
    g = gcd(F[0], F[1])
    prec = v2(e) - v2(g)
    h = (abs(F[0]) + abs(F[1])) // g
    return Fraction(2**prec, h)


def poly_Q(coeffs, z0):
    """coeffs high->low of integer poly; ratio 2^v2(P(z0)/cont)/(||P||/cont)."""
    val = sum(c * z0**i for i, c in enumerate(reversed(coeffs)))
    if val == 0:
        return None, 0, 0, 0
    g = 0
    for c in coeffs:
        g = gcd(g, c)
    prec = v2(val) - v2(g)
    h = sum(abs(c) for c in coeffs) // g
    return Fraction(2**prec, h), prec, h, val


def run(z0, ts, kmax, nfail):
    hist, C, d = setup(z0, ts, kmax)
    cstar, K0 = C[0], C[1:]
    r = len(K0)
    N = max(ts)
    F = lambda c, k: image(hist, ts, c, k)
    fails = []
    for k in range(1, kmax + 1):
        evs = [ev(F(c, k), z0) for c in C]
        if any(evs):
            fails.append(k)
        if len(fails) >= nfail:
            break
    out = dict(
        z0=z0,
        ts=ts,
        d=d,
        rank_K0=r,
        failure_shifts=fails,
        cstar=cstar,
        K0=K0,
        values=[hist[0][t] for t in ts],
    )
    # separate and joint image lattices of K0 at pairs of failure shifts
    pairs = []
    for k1, k2 in itertools.combinations(fails[:4], 2):
        im1 = [F(c, k1) for c in K0]
        im2 = [F(c, k2) for c in K0]
        joint = [a + b for a, b in zip(im1, im2)]
        r1, r2, rj = rank(im1), rank(im2), rank(joint)
        e1 = [ev(x, z0) for x in im1]
        e2 = [ev(x, z0) for x in im2]
        ej = [[a, b] for a, b in zip(e1, e2)]
        rec = dict(
            k1=k1, k2=k2, rank1=r1, rank2=r2, rank_joint=rj, rank_deficit=r1 + r2 - rj
        )
        # evaluation-level joint lattice in Z^2 versus product of ideals
        g1 = 0
        g2 = 0
        for a in e1:
            g1 = gcd(g1, a)
        for b in e2:
            g2 = gcd(g2, b)
        if rank(ej) == 2:
            H = hermite_normal_form(Matrix(ej).T)
            cov = abs(int(H.det()))
            rec['eval_joint_index_vs_product'] = cov // (g1 * g2) if g1 * g2 else None
            rec['eval_joint_cov'] = cov
        else:
            rec['eval_joint_rank'] = rank(ej)
        rec['eval_ideal_v2'] = [v2(g1) if g1 else None, v2(g2) if g2 else None]
        # two-adic and three-adic roots of the coset evaluations (rank-1 case)
        if r == 1:
            a1, b1 = ev(F(cstar, k1), z0), e1[0]
            a2, b2 = ev(F(cstar, k2), z0), e2[0]
            Delta = b1 * a2 - b2 * a1
            rec['a1b1a2b2_v2'] = [v2(x) if x else None for x in (a1, b1, a2, b2)]
            if b1 and b2:
                rho1, rho2 = Fraction(-a1, b1), Fraction(-a2, b2)
                diff = rho1 - rho2
                rec['root_separation_v2'] = (
                    (v2(diff.numerator) - v2(diff.denominator)) if diff else 'equal'
                )
                rec['root_separation_v3'] = (
                    (v3(diff.numerator) - v3(diff.denominator)) if diff else 'equal'
                )
        pairs.append(rec)
    out['pairs'] = pairs
    # eliminant over r+1 failure shifts with the full K basis (c_*, K0)
    ks = fails[: r + 1]
    rows_poly = []
    for k in ks:
        rows_poly.append([F(c, k)[0] * Z + F(c, k)[1] for c in C])
    M = Matrix(rows_poly)
    P = Poly(M.det(), Z)
    coeffs = [int(x) for x in P.all_coeffs()]
    Qd, prec, h, val = poly_Q(coeffs, z0)
    sep = []
    for k in ks:
        # best separate single-form ratio over the K basis at shift k (sample)
        qs = [Qform(F(c, k), z0) for c in C]
        qs = [q for q in qs if q is not None]
        sep.append(float(max(qs)) if qs else None)
    # Integer part of the eliminant: 2^(sum(N+k)) divides each entry row
    val_direct = int(Matrix([[ev(F(c, k), z0) for c in C] for k in ks]).det())
    require(val_direct == val, 'coupled_shifts: val_direct == val')
    S = Matrix(
        [[sum(ci * hist[0][t + k] for ci, t in zip(c, ts)) for c in C] for k in ks]
    )
    detS = int(S.det())
    out['eliminant'] = dict(
        shifts=ks,
        degree=P.degree(),
        value_v2=v2(val) if val else None,
        prec=prec,
        height_bits=h.bit_length() if h else None,
        Q_bits=(
            float(Qd.numerator.bit_length() - Qd.denominator.bit_length())
            if Qd
            else None
        ),
        consumer_bits=P.degree() * z0.bit_length(),
        detS=detS,
        detS_v2=v2(detS) if detS else None,
        detS_v3=v3(detS) if detS else None,
        power_of_two_rows=sum(N + k for k in ks),
        vanishes_at_z0=(val == 0),
        root_Z_minus_z0=(P.eval(z0) == 0),
        separate_best_Q=sep,
    )
    return out


if __name__ == '__main__':
    res = []
    for z0, ts in [
        (704, [21, 31, 37, 41]),
        (28, [7, 11, 14, 36, 42, 59]),
        (28, [11, 14, 36, 42, 59]),
        (704, [12, 13, 14, 16]),
    ]:
        res.append(run(z0, ts, 400, 6))
    json.dump(res, open(sys.argv[2], 'w'), indent=1, default=str)
    for r in res:
        print(
            r['z0'],
            r['ts'],
            'd',
            r['d'],
            'rankK0',
            r['rank_K0'],
            'fails',
            r['failure_shifts'],
        )
        for p in r['pairs']:
            print('  ', p)
        print('  elim', r['eliminant'])
