"""Exact arithmetic-ramp formula and denominator checks."""
# Exact check: the diagonal Pade denominator of T_Q(x)=sum Q^{k(k+1)/2} x^k is
# B_N(x)=sum_i (-1)^i [N,i]_Q Q^{i(N+1)} x^i, and r_{2N+1} = (-1)^N Q^{(3N+2)(N+1)/2} (Q;Q)_N.
from fractions import Fraction as F
def qbin(N, i, Q):
    num = F(1); den = F(1)
    for s in range(1, N+1): num *= (1 - Q**s)
    for s in range(1, i+1): den *= (1 - Q**s)
    for s in range(1, N-i+1): den *= (1 - Q**s)
    return num/den
def solve(Mx, rhs):
    n = len(Mx); A = [row[:] + [rhs[i]] for i, row in enumerate(Mx)]
    for col in range(n):
        piv = next(r for r in range(col, n) if A[r][col] != 0)
        A[col], A[piv] = A[piv], A[col]
        inv = 1/A[col][col]; A[col] = [v*inv for v in A[col]]
        for r in range(n):
            if r != col and A[r][col] != 0:
                fac = A[r][col]; A[r] = [x - fac*y for x, y in zip(A[r], A[col])]
    return [A[i][n] for i in range(n)]

def run():
    ok = True
    for h in (1, 2, 3):
        Q = F(2, 3)**h
        e = lambda k: Q**(k*(k+1)//2)
        for N in range(1, 9):
            b = [F(1)] + solve([[e(k-i) for i in range(1, N+1)] for k in range(N+1, 2*N+1)], [-e(k) for k in range(N+1, 2*N+1)])
            bc = [(-1)**i * qbin(N, i, Q) * Q**(i*(N+1)) for i in range(N+1)]
            r = sum(b[i]*e(2*N+1-i) for i in range(N+1))
            qq = F(1)
            for s in range(1, N+1): qq *= (1 - Q**s)
            rc = (-1)**N * Q**((3*N+2)*(N+1)//2) * qq
            ok &= (b == bc) and (r == rc)
            # vanishing conditions
            ok &= all(sum(bc[i]*e(k-i) for i in range(N+1)) == 0 for k in range(N+1, 2*N+1))
    print("closed form and leading remainder exact for h=1,2,3, N<=8:", ok)
    # Integrality and size of U=Delta*B_N(x_D), V=-Delta*A_N(x_D), Delta=3^{N(h(N+1)+D)}, x_D=2^g q^D.
    q = F(2, 3)
    ok2 = True
    for (h, g, D, N) in [(1, 1, 6, 5), (2, 1, 9, 7), (1, 2, 10, 12), (3, 2, 12, 6), (2, 3, 14, 9)]:
        Q = q**h; x = F(2**g) * q**D
        b = [(-1)**i * qbin(N, i, Q) * Q**(i*(N+1)) for i in range(N+1)]
        e = [Q**(k*(k+1)//2) for k in range(N+1)]
        a = [sum(b[i]*e[k-i] for i in range(k+1)) for k in range(N+1)]
        Bx = sum(bi * x**i for i, bi in enumerate(b)); Ax = sum(ak * x**k for k, ak in enumerate(a))
        Delta = 3**(N*(h*(N+1)+D))
        U, V = Bx*Delta, -Ax*Delta
        ok2 &= U.denominator == 1 and V.denominator == 1 and abs(U)+abs(V) < 128 * Delta
    print("Delta clears and size bound holds on sampled (h,g,D,N):", ok2)

    if not ok or not ok2:
        raise ArithmeticError("arithmetic-ramp certificate failed")
    return 29
