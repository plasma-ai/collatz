"""Exact first tests for the unweighted first-C-run image.

Author checks, not a proof of useful DIV+H2 selection. Each pullback uses
one ordinary source for its prefix, anchor and all output coefficients.
"""
from fractions import Fraction as Q
from math import gcd
from pathlib import Path
import json
import sys


def val2(n):
    if not (n):
        raise AssertionError('Failed obligation: n')
    n = abs(n)
    return (n & -n).bit_length() - 1


def pairs(z, n, p=3, beta=1):
    out = [(1, 0, z)]
    a, E = 1, 0
    for j in range(n):
        if z % 2:
            E += beta * 2**j
            z = (z + beta) // 2
        else:
            a *= p
            E *= p
            z = p*z // 2
        out.append((a, E, z))
    return out


def block(y, p=3, beta=1):
    if not (y > 0 and y % 2 == 0):
        raise AssertionError('Failed obligation: y > 0 and y % 2 == 0')
    e = val2(y)
    b, q = p**e, y // 2**e
    K = val2(b*q-beta)
    k = e+K
    w = beta + (b*q-beta)//2**K
    if not (w >= 0 and w % 2 == 0):
        raise AssertionError('Failed obligation: w >= 0 and w % 2 == 0')
    return e, b, q, K, k, w


def form(c, pr, shift=0):
    return tuple(sum(x*pr[j+shift][i] for j, x in enumerate(c))
                 for i in (0, 1))


def long_row(e, K, w, rho, c, beta=1):
    if not (K >= 2 and rho % 2):
        raise AssertionError('Failed obligation: K >= 2 and rho % 2')
    k = e+K
    out = [0]*(k+1)
    for j, v in ((e, 2*rho*(2*beta*w-1)+2*c),
                 (e+1, -rho*(2*beta*w-1)-c),
                 (k-1, -2*rho*(beta*w-1)-2*c), (k, c)):
        out[j] += v
    return out


def balanced(n, length):
    out = []
    for _ in range(length-1):
        d = (n+1) % 3 - 1
        out.append(d)
        n = (n-d)//3
    out.append(n)
    return out


def short_row(e, q, s, r):
    if not (s % 2):
        raise AssertionError('Failed obligation: s % 2')
    b = 3**e
    S = s*(1+b*q)-b*r
    return balanced(S, e)+[r, -s*q]


def primitive_content(A, B, m, u, v, C, D):
    g0 = gcd(u, v)
    if not (g0 > 0):
        raise AssertionError('Failed obligation: g0 > 0')
    got = g0*gcd(m, C*(u//g0)+D*(v//g0))
    if not (got == gcd(A, B) and got % 2):
        raise AssertionError('Failed obligation: got == gcd(A, B) and got % 2')
    return got


def main(path):
    counts = dict(general_identity=0, pullback=0, scalar_lift=0,
                  long_delay=0, short_image=0, price_floor=0)
    examples = []
    controls = []
    # Vary ordinary anchors for the algebra, including both controls.
    for p, beta in ((3, 1), (3, -1), (5, 1)):
        for y in range(2, 350, 2):
            if p == 5 and y % 3 != 1:
                continue
            e, b, q, K, k, w = block(y, p, beta)
            pr = pairs(y, k+2, p, beta)
            if not (pr[k][2] == w):
                raise AssertionError('Failed obligation: pr[k][2] == w')
            if K < 2:
                continue
            for rho in (-3, 1, 3):
                for c in (-3, 0, 1, 2, w-1):
                    base = long_row(e, K, w, rho, c, beta)
                    u = rho+(p-1)*c
                    v = beta*(p-2)*c-2*rho*(w-beta)
                    if not (form(base, pr) == (b * rho, -b * rho * y)):
                        raise AssertionError('Failed obligation: form(base, pr) == (b * rho, -b * rho * y)')
                    if not (form(base, pr, 1) == (b * u, -beta * 2 ** e * u + 2 ** k * v)):
                        raise AssertionError('Failed obligation: form(base, pr, 1) == (b * u, -beta * 2 ** e * u + 2 ** k * v)')
                    if not (sum(map(abs, base)) <= (8 * w + 5) * abs(rho) + 6 * abs(c)):
                        raise AssertionError('Failed obligation: sum(map(abs, base)) <= (8 * w + 5) * abs(rho) + 6 * abs(c)')
                    for t in (0, 1, -2, 2**K):
                        cc = base.copy()
                        # A formal initial E relation, including its boundary.
                        cc[e-1] -= p*t
                        cc[e] += t
                        s, B0 = form(cc, pr)
                        if not (s % 2 and B0 == -s * y):
                            raise AssertionError('Failed obligation: s % 2 and B0 == -s * y')
                        A, B = form(cc, pr, 1)
                        S = sum(cc[j]*p**j for j in range(e))
                        J = beta*(p-2)*b*cc[k]-2*s*(w-beta)
                        if not (b * B == -beta * 2 ** e * A + 2 ** k * J + beta * (p - 2) * 2 ** e * S):
                            raise AssertionError('Failed obligation: b * B == -beta * 2 ** e * A + 2 ** k * J + beta * (p - 2) * 2 ** e * S')
                        f = A*y+B
                        if not (b * f == 2 ** k * ((w - beta) * A + J) + beta * (p - 2) * 2 ** e * S):
                            raise AssertionError('Failed obligation: b * f == 2 ** k * ((w - beta) * A + J) + beta * (p - 2) * 2 ** e * S')
                        Bprice = sum(map(abs, cc))
                        if not (Bprice * (2 ** k - 2 ** e) >= abs(s) * y):
                            raise AssertionError('Failed obligation: Bprice * (2 ** k - 2 ** e) >= abs(s) * y')
                        if S and val2(S) < K:
                            if not (f and val2(f) == e + val2(S)):
                                raise AssertionError('Failed obligation: f and val2(f) == e + val2(S)')
                        if f == 0 or val2(f) >= k:
                            if not (S % 2 ** K == 0):
                                raise AssertionError('Failed obligation: S % 2 ** K == 0')
                            if p**(e-1)*Bprice < 2**K:
                                if not (S == 0):
                                    raise AssertionError('Failed obligation: S == 0')
                        counts['general_identity'] += 1
                        counts['price_floor'] += 1
                    if p == 3 and beta == 1:
                        Bprice = sum(map(abs, base))
                        R = Q(2**K*(w-1)+1, 2**K-1)
                        if not (Bprice >= R * abs(rho)):
                            raise AssertionError('Failed obligation: Bprice >= R * abs(rho)')
                        if not (3 * Bprice >= w * abs(rho) + abs(c)):
                            raise AssertionError('Failed obligation: 3 * Bprice >= w * abs(rho) + abs(c)')
                        if not (Bprice <= 8 * w * abs(rho) + 6 * abs(c)):
                            raise AssertionError('Failed obligation: Bprice <= 8 * w * abs(rho) + 6 * abs(c)')
                        if K % 2 and rho % 3:
                            if not (gcd(*form(base, pr, 1)) % 3 != 0):
                                raise AssertionError('Failed obligation: gcd(*form(base, pr, 1)) % 3 != 0')
            if p == 3 and beta == 1:
                rho, c = 2*w-1, w-1
                cc = long_row(e, K, w, rho, c)
                A, B = form(cc, pr, 1)
                if not (A * y + B == 0):
                    raise AssertionError('Failed obligation: A * y + B == 0')
                if not (sum(map(abs, cc)) >= Q((2 * w - 1) * (2 ** K * (w - 1) + 1), 2 ** K - 1)):
                    raise AssertionError('Failed obligation: sum(map(abs, cc)) >= Q((2 * w - 1) * (2 ** K * (w - 1) + 1), 2 ** K - 1)')
                counts['long_delay'] += 1
            controls.append(dict(p=p, beta=beta, y=y, e=e, K=K, w=w))

    # The complete K=1 image on actual ordinary anchors.
    for y in range(2, 500, 2):
        e, b, q, K, k, w = block(y)
        if K != 1:
            continue
        pr = pairs(y, k+2)
        M = 2*b*q-1
        for s in (-3, -1, 1, 3):
            for r in (-7, 0, 1, 2, 11):
                cc = short_row(e, q, s, r)
                U, V = s-2*3**(e-1)*r, r-3*q*s
                if not (form(cc, pr) == (s, -s * y)):
                    raise AssertionError('Failed obligation: form(cc, pr) == (s, -s * y)')
                if not (form(cc, pr, 1) == (3 * U, 2 ** e * V)):
                    raise AssertionError('Failed obligation: form(cc, pr, 1) == (3 * U, 2 ** e * V)')
                if not (3 * q * U + V == -M * r):
                    raise AssertionError('Failed obligation: 3 * q * U + V == -M * r')
                S = s*(1+b*q)-b*r
                if not (sum(map(abs, cc)) == q * abs(s) + abs(r) + sum(map(abs, balanced(S, e)))):
                    raise AssertionError('Failed obligation: sum(map(abs, cc)) == q * abs(s) + abs(r) + sum(map(abs, balanced(S, e)))')
                if not (sum(map(abs, cc)) >= q * abs(s) + abs(r)):
                    raise AssertionError('Failed obligation: sum(map(abs, cc)) >= q * abs(s) + abs(r)')
                counts['short_image'] += 1

    # Full original-seed pullbacks and scalar direction lifts, with all
    # predecessors supplied by an actual orbit rather than a free phase.
    for z in list(range(2, 85))+[127, 255, 703, 77032]:
        prefix = pairs(z, 65)
        for T, (aT, ET, y) in enumerate(prefix[:-1]):
            if y % 2 or y <= 0:
                continue
            e, b, q, K, k, w = block(y)
            pr = pairs(y, k+2)
            if K == 1:
                m, C, D = 3*aT, 3*ET, 2**(T+e)
                M = 2*b*q-1
                L = T+e
            else:
                m, C, D = b*aT, b*ET-2**(T+e), 2**(T+k)
                M = 4*w-3
                L = T+k
                if not (m * z + C == D * (w - 1)):
                    raise AssertionError('Failed obligation: m * z + C == D * (w - 1)')
            for extra in (0, 7):
                N = L+extra
                A = max(1, (2**N//z)|1)
                B = 2**N-z*A
                if not (gcd(A, B) == 1):
                    raise AssertionError('Failed obligation: gcd(A, B) == 1')
                q0 = (A*z+B)//D
                t0 = m//gcd(m,A)
                uu = t0*A//m
                if K == 1:
                    ell = M//gcd(M,t0*q0)
                    t = t0*ell
                    U = ell*uu
                    h = t*q0
                    r = -h//M
                    s = U+2*3**(e-1)*r
                    cc = short_row(e,q,s,r)
                    V = r-3*q*s
                    actual = (m*U, C*U+D*V)
                    g = primitive_content(*actual,m,U,V,C,D)
                else:
                    R0 = (2*w-1)*uu-2*t0*q0
                    dd = gcd(M,R0)
                    ell, t = M//dd, t0*(M//dd)
                    U, rho = ell*uu, R0//dd
                    c = (U-rho)//2
                    V = t*q0-(w-1)*U
                    if not (U - 2 * V == M * rho):
                        raise AssertionError('Failed obligation: U - 2 * V == M * rho')
                    cc = long_row(e,K,w,rho,c)
                    actual = (m*U,C*U+D*V)
                    g = primitive_content(*actual,m,U,V,C,D)
                aa, bb = form(cc,pr,1)
                if not (actual == (aa * aT, aa * ET + 2 ** T * bb) == (t * A, t * B)):
                    raise AssertionError('Failed obligation: actual == (aa * aT, aa * ET + 2 ** T * bb) == (t * A, t * B)')
                if not (g == t and val2(actual[0] * z + actual[1]) == N):
                    raise AssertionError('Failed obligation: g == t and val2(actual[0] * z + actual[1]) == N')
                s0, b0 = form(cc,pr)
                if not (s0 % 2 and b0 == -s0 * y):
                    raise AssertionError('Failed obligation: s0 % 2 and b0 == -s0 * y')
                if len(examples)<12 or (z==703 and T==8):
                    examples.append(dict(z=z,T=T,y=y,e=e,K=K,w=w,N=N,
                                         target=[A,B],scalar=t,price=sum(map(abs,cc)),
                                         coefficients=cc,raw=list(actual)))
                counts['scalar_lift'] += 1
                counts['pullback'] += 1

    # Two precise boundaries of the ternary K-odd no-three-content claim.
    exceptions=[]
    for y,rho,c in ((14,1,1),(6,3,2),(46,1,1)):
        e,b,q,K,k,w=block(y)
        if not (K >= 2):
            raise AssertionError('Failed obligation: K >= 2')
        cc=long_row(e,K,w,rho,c)
        out=form(cc,pairs(y,k+2),1)
        exceptions.append(dict(y=y,K=K,w=w,rho=rho,c=c,F1=out,
                               gcd=gcd(*out),coefficients=cc))
    if not (exceptions[0]['gcd'] % 3 == 0):
        raise AssertionError("Failed obligation: exceptions[0]['gcd'] % 3 == 0")
    if not (exceptions[1]['K'] % 2 and exceptions[1]['gcd'] % 3 == 0):
        raise AssertionError("Failed obligation: exceptions[1]['K'] % 2 and exceptions[1]['gcd'] % 3 == 0")
    # Signed fixed point: a vanishing form is still not a certificate.
    if not (pairs(0, 4, 3, -1)[-1][2] == 0):
        raise AssertionError('Failed obligation: pairs(0, 4, 3, -1)[-1][2] == 0')
    Path(path).write_text(json.dumps(dict(counts=counts,examples=examples,
                                         control_blocks=controls,
                                         content_exceptions=exceptions),indent=2)+'\n')
    print(json.dumps(counts,sort_keys=True))
    print('PASS: complete source pullbacks, original prices and all scalar lifts.')


if __name__ == '__main__':
    main(sys.argv[1])
