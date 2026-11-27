"""Root removal in binary kernels, exact small-value obstruction, and controls."""
from checks import require
from flint import fmpz_mat, fmpz_poly
from fractions import Fraction as F
from math import gcd, log
from pathlib import Path
import json, time
HERE = Path(__file__).resolve().parents[1] / 'output'
ASSETS = Path(__file__).resolve().parents[1] / 'assets'
HERE.mkdir(exist_ok=True)

def value(a, x):
    out = F(0)
    for ai in reversed(a):
        out = out * x + ai
    return out

def annihilates(a, e, b, L):
    return all((sum((ai * e[k - i] for i, ai in enumerate(a))) == 0 for k in range(b, b + L)))

def peel(a, e, p, q, b, L):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    require(a and annihilates(a, e, b, L), 'a and annihilates(a, e, b, L)')
    norms = [sum(map(abs, a))]
    divisor = fmpz_poly([-q, p])
    while value(a, F(q, p)) == 0:
        B, rem = divmod(fmpz_poly(a), divisor)
        require(not rem, 'not rem')
        bvec = [int(x) for x in B]
        require((p - q) * sum(map(abs, bvec)) <= sum(map(abs, a)), '(p - q) * sum(map(abs, bvec)) <= sum(map(abs, a))')
        require(sum(map(abs, bvec)) < q ** L, 'sum(map(abs, bvec)) < q ** L')
        require(annihilates(bvec, e, b - 1, L + 1), 'annihilates(bvec, e, b - 1, L + 1)')
        a = bvec
        norms.append(sum(map(abs, a)))
    return (a, norms)

def kernel_first(e, N):
    L = 3 * N // 4
    T = fmpz_mat([[e[k - i] for i in range(N + 1)] for k in range(N + 1, N + L + 1)])
    H, U = T.transpose().hnf(transform=True)
    rows = [[int(U[j, i]) for i in range(U.ncols())] for j in range(H.nrows()) if all((H[j, k] == 0 for k in range(H.ncols())))]
    K = fmpz_mat(rows).lll()
    return min(([int(K[j, i]) for i in range(K.ncols())] for j in range(K.nrows())), key=lambda a: sum(map(abs, a)))

def orbit_test(N, supplied_row):
    p, q, R = (3, 2, 1)
    L = 3 * N // 4
    b = N + 1
    M = N + L
    ys = [1]
    e = []
    for k in range(M + 1):
        bit = ys[-1] % 2
        e.append(bit)
        ys.append((p * ys[-1] + R * bit) // q)
    a = list(map(int, supplied_row))
    out, norms = peel(a, e, p, q, b, L)
    gamma = value(out, F(q, p))
    phi = sum((ai * ys[b - i] for i, ai in enumerate(out)))
    require(gamma != 0 and phi % q ** L == 0, 'gamma != 0 and phi % q ** L == 0')
    small = norms[-1] * ys[b] < q ** L
    if small:
        require(phi == 0, 'phi == 0')
    C = F(ys[-1], 1) * F(q, p) ** (M + 1)
    tails = [C * F(p, q) ** j - ys[j] for j in range(M + 2)]
    require(all((0 <= t < 1 for t in tails)), 'all((0 <= t < 1 for t in tails))')
    require(phi == C * F(p, q) ** b * gamma - sum((ai * tails[b - i] for i, ai in enumerate(out))), 'phi == C * F(p, q) ** b * gamma - sum((ai * tails[b - i] for i, ai in enumerate(out)))')
    if phi == 0:
        require(abs(gamma) < F(norms[-1], 1) / (C * F(p, q) ** b), 'abs(gamma) < F(norms[-1], 1) / (C * F(p, q) ** b)')
    return dict(N=N, L=L, peeled_factors=len(norms) - 1, norms=norms, original_row=list(map(str, a)), peeled_row=list(map(str, out)), gamma=str(gamma), phi=str(phi), conductor_forces_zero=small, log_inverse_relative_value=log(norms[-1]) - log(abs(gamma.numerator)) + log(gamma.denominator))

def tiny_polynomial(p, q, N):
    a = [0] * (N + 1)
    m = 1
    for i in range(N, 0, -1):
        ai = m * pow(pow(q, i, p), -1, p) % p
        if ai > p // 2:
            ai -= p
        a[i] = ai
        require((m - ai * q ** i) % p == 0, '(m - ai * q ** i) % p == 0')
        m = (m - ai * q ** i) // p
    a[0] = m
    require(value(a, F(q, p)) == F(1, p ** N), 'value(a, F(q, p)) == F(1, p ** N)')
    require(gcd(*a) == 1, 'gcd(*a) == 1')
    require(max(map(abs, a)) <= 1 + F((p - 1) * q, 2 * (p - q)) + p // 2, 'max(map(abs, a)) <= 1 + F((p - 1) * q, 2 * (p - q)) + p // 2')
    return dict(p=p, q=q, N=N, coefficients=a, height=max(map(abs, a)), l1=sum(map(abs, a)), value=str(F(1, p ** N)))

def crafted_peels():
    rows = []
    for p, q in [(3, 2), (9, 8), (243, 128), (2187, 2048), (25, 8), (3125, 128)]:
        v = [1, 0, 0, 1, 1, 0, 1]
        e = v * 30
        base = fmpz_poly([1] + [0] * 6 + [-1])
        a = base * fmpz_poly([-q, p]) ** 3
        out, norms = peel([int(x) for x in a], e, p, q, 30, 50)
        require(fmpz_poly(out) == base and len(norms) == 4, 'fmpz_poly(out) == base and len(norms) == 4')
        rows.append(dict(p=p, q=q, norms=norms, peeled=out))
    ys = [7, 8, 9]
    eps = [1, 0]
    a = [7, -8]
    require(8 * ys[1] == 9 * ys[0] + eps[0], '8 * ys[1] == 9 * ys[0] + eps[0]')
    require(8 * ys[2] == 9 * ys[1] + eps[1], '8 * ys[2] == 9 * ys[1] + eps[1]')
    require(7 * ys[1] - 8 * ys[0] == 0, '7 * ys[1] - 8 * ys[0] == 0')
    require(7 * ys[2] - 8 * ys[1] == -1, '7 * ys[2] - 8 * ys[1] == -1')
    require(7 * eps[1] - 8 * eps[0] == -8, '7 * eps[1] - 8 * eps[0] == -8')
    return rows
