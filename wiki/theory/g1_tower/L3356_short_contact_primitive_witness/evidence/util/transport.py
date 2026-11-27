"""Replay the guarded full-prefix transport and its complete content."""

from fractions import Fraction as F
from math import gcd, lcm
from flint import fmpq_mat
from checks import check
from kernel import c, snapshot


def trial(word, Y, a, eta, r, u, v, actual):
    f, J, tau = c.source_data(word, r + v + 2, eta)
    cut = tau[r - 1] + 1
    j = J[r - 1]
    tail = word[cut:]
    ft, jt, _ = c.source_data(tail, v + 2, eta)
    check(
        ft == [z // 2**j for z in f[r : r + v + 3]],
        'ft == [z // 2 ** j for z in f[r:r + v + 3]]',
    )
    H = sum((f[i] * 2**i * a ** (r - i) for i in range(r)))
    A, b = (a**r, 2 ** (r + j))
    Z = F(A * Y + H, b)
    if actual:
        check(Z.denominator == 1, 'Z.denominator == 1')
    local = snapshot(ft, jt, u, v, list(range(u + 1)), a, Z)
    if local['image_rank'] != 2:
        return dict(r=r, u=u, v=v, rank=local['image_rank'])
    lift = fmpq_mat([[a, 1]]) * local['lifts']
    D = lcm(*(c.Q.fq(z).denominator for z in lift.entries()))
    check(D % 2, 'D % 2')
    P = [int(D * lift[0, u - i]) for i in range(u + 1)]
    C = [sum((P[i] * ft[k - i] for i in range(min(u, k) + 1))) for k in range(u + 1)]
    evalp = lambda p, n: sum((z * 2**i * a ** (n - i) for i, z in enumerate(p)))
    U, V = (evalp(P, u), evalp(C, u))
    check(
        U % D == V % D == 0 and U // D % a == 0 and V // D % a,
        'U % D == V % D == 0 and U // D % a == 0 and V // D % a',
    )
    odd = lambda h: abs(h) // 2 ** c.Q.val(abs(h), 2)
    check(odd(gcd(U, V)) == D, 'odd(gcd(U, V)) == D')
    n, N = (r + u, r + v)
    CG = [sum((P[i] * f[k - i] for i in range(min(u, k) + 1))) for k in range(n + 1)]
    check(
        all(
            (sum((P[i] * f[k - i] for i in range(u + 1))) == 0 for k in range(n + 1, N))
        ),
        'all((sum((P[i] * f[k - i] for i in range(u + 1))) == 0 for k in range(n + 1, N)))',
    )
    UG, VG = (evalp(P, n), evalp(CG, n))
    check((UG, VG) == (A * U, H * U + b * V), '(UG, VG) == (A * U, H * U + b * V)')
    check(odd(gcd(UG, VG)) == D, 'odd(gcd(UG, VG)) == D')
    check(Y * UG + VG == b * (Z * U + V), 'Y * UG + VG == b * (Z * U + V)')
    lc = sum((abs(z) * 2**i * a ** (u - i) for i, z in enumerate(P)))
    gc = sum((abs(z) * 2**i * a ** (n - i) for i, z in enumerate(P)))
    check(gc == A * lc, 'gc == A * lc')
    lp = abs(Z) + sum((abs(F(ft[i] * 2**i, a**i)) for i in range(u + 1)))
    gp = abs(Y) + sum((abs(F(f[i] * 2**i, a**i)) for i in range(n + 1)))
    check(A * gp >= b * lp, 'A * gp >= b * lp')
    if eta == 1 and Y > 0:
        check(A * gp == b * lp, 'A * gp == b * lp')
    ML = v + jt[v - u - 1]
    MG = r + j + ML
    if actual:
        check(
            (int(Z) * U + V) % (D * 2**ML) == 0, '(int(Z) * U + V) % (D * 2 ** ML) == 0'
        )
        check(
            (int(Y) * UG + VG) % (D * 2**MG) == 0,
            '(int(Y) * UG + VG) % (D * 2 ** MG) == 0',
        )
    return dict(
        r=r,
        u=u,
        v=v,
        a=a,
        eta=eta,
        actual=actual,
        local_bank_bits=Z.numerator.bit_length(),
        odd_content_bits=D.bit_length(),
        prefix_odd_norm_factor=str(A),
        precision_gain=r + j,
        local_M=ML,
        global_M=MG,
        paid_ratio=str(F(gc * gp, lc * lp * b)),
        inherited_precision_excess=MG - (N + J[N - n - 1]),
    )
