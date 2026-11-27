"""Exact signed-price correction and gap-one functional identities."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm
from common import check

def orbit(seed, a=3, eta=1, steps=4000, stop=True):
    Y = (a-2)*seed+eta
    x, t, O, v = seed, 0, 0, 0
    A, word = [], []
    prior = False
    while t < steps:
        odd = x % 2
        R = (a-2)*x+eta
        if odd and not prior:
            d = (R & -R).bit_length()-1
            A.append(dict(t=t, O=O, R=R, d=d, S=F(v, a**O)))
        prior = odd
        word.append(odd)
        if odd:
            x = (a*x+eta)//2
            v *= a
            O += 1
        else:
            x //= 2
            v += eta*2**t
        t += 1
        check(2**t*((a-2)*x+eta) == a**O*Y+v, 'full prefix identity')
        if stop and a == 3 and eta == 1 and x == 1:
            break
    return Y, A, word


def det3(A):
    return sum((-1)**j*A[0][j]*(A[1][(j+1)%3]*A[2][(j+2)%3]
               - A[1][(j+2)%3]*A[2][(j+1)%3])*(-1)**j for j in range(3))


def solve3(A, rhs):
    D = det3(A)
    if not D:
        return None
    ans = []
    for j in range(3):
        B = [row[:] for row in A]
        for i in range(3):
            B[i][j] = rhs[i]
        ans.append(det3(B)/D)
    check(all(sum(A[i][j]*ans[j] for j in range(3)) == rhs[i]
              for i in range(3)), 'Cramer solution')
    return ans


def triple(seed, cuts, a=3, eta=1):
    Y, anchors, word = orbit(seed, a, eta)
    pts = [next(p for p in anchors if p['t'] == t) for t in cuts]
    h = [F(2)**p['t']/F(a)**p['O'] for p in pts]
    y = [F(Y)+p['S'] for p in pts]
    for j in range(3):
        check(y[j] == h[j]*pts[j]['R'], 'source current')
    pairs = [(abs(y[i]*h[j]-y[j]*h[i])/(h[i]+h[j]), i, j)
             for i, j in combinations(range(3), 2)]
    K, i, j = max(pairs)
    A = [[F(1)]*3, y, h]
    rz = solve3(A, [F(1), F(0), F(0)])
    check(rz is not None, 'rank two triple')
    Nroot = sum(map(abs, rz))
    last = pts[-1]
    E = last['t']+last['d']
    check(len(word) >= E, 'enough independent parity prefix')
    vp, op = 0, 0
    for t, odd in enumerate(word[:E]):
        if odd:
            vp *= a
            op += 1
        else:
            vp += eta*2**t
    M = 2**E
    rho = -vp*pow(a**op, -1, M) % M
    check(rho == Y % M, 'independent exact precision')
    # A real width maximizer of value M, rounded along the original root.
    z = [F(0)]*3
    value = y[i]*h[j]-y[j]*h[i]
    z[i], z[j] = M*h[j]/value, -M*h[i]/value
    check(sum(map(abs, z)) == M/K, 'exact real width lift')
    ureal = sum(z)
    u = (ureal+F(1,2)).numerator//(ureal+F(1,2)).denominator
    zz = [z[k]+(u-ureal)*rz[k] for k in range(3)]
    v = M-Y*u
    check(sum(zz) == u and sum(zz[k]*pts[k]['S'] for k in range(3)) == v,
          'integral rounded image')
    check(sum(zz[k]*h[k] for k in range(3)) == 0, 'mixed hyperplane')
    check((rho*u+v) % M == 0 and Y*u+v == M, 'nonroot congruence')
    D = sum(map(abs, zz))
    check(M/K <= D <= M/K+Nroot/2, 'rounded norm sandwich')
    n = last['O']
    P = [zz[k]/(2**(n-pts[k]['O'])*a**pts[k]['O']) for k in range(3)]
    b = lcm(*(p.denominator for p in P))
    gg = gcd(u, v)
    check(gcd(b*u, b*v) == b*gg, 'complete clearing and content')
    Pi = F(abs(Y))+abs(last['S'])
    ub = Pi/K*(1+K*Nroot/(2*M))
    qual = [p for p in anchors if p['t'] > last['t'] and
            3*p['d']-2*(p['t']-last['t']-last['d']) > 9]
    check(last['d'] >= 3 and bool(qual), 'exact qualifying anchor')
    return dict(seed=seed, cuts=cuts, E=E, qualifier_witness=qual[0],
                gain_excess=str(ub-1), gain_excess_float=float(ub-1),
                precision_term=str(K*Nroot/(2*M)),
                rounding_ratio=str(F(M)/(Pi*D)), image=[u, v],
                complete_gcd=gg, clearing=b)


def signed_counterexample():
    Y, anchors, _ = orbit(17, 3, -1, 20, False)
    pts = anchors[:4]
    h = [F(2)**p['t']/F(3)**p['O'] for p in pts]
    y = [Y+p['S'] for p in pts]
    Pi = abs(Y)+abs(pts[-1]['S'])
    K = max(abs(y[i]*h[j]-y[j]*h[i])/(h[i]+h[j])
            for i, j in combinations(range(len(pts)), 2))
    i, n = 0, len(pts)-1
    G, lam = F(pts[n]['R'], pts[i]['R']), y[n]/y[i]
    raw = (1+lam/G)/(1-1/G)
    corrected = (Pi/y[n])*raw
    check(G > 1 and Pi/K > raw, 'verbatim signed bound is false')
    check(Pi/K <= corrected, 'full-price signed repair')
    return dict(Y=Y, cuts=[p['t'] for p in pts], K=str(K), Pi=str(Pi),
                actual_ratio=str(Pi/K), false_upper=str(raw),
                corrected_upper=str(corrected))


def q_equation():
    q = F(2, 3)
    A = [(2*q*q)**r for r in range(8)]
    def aval(z):
        return sum(A[r]*z**r for r in range(8))
    def term(k):
        return 256**k*q**(4*k*k+13*k+2)*aval(q**k)
    for k in range(1, 20):
        # [A(q^-1 sigma)-256 q^17 x sigma^8 A(q sigma)]F = A(q^-1)T0.
        check(aval(q**(k-1))*term(k) ==
              256*q**17*q**(8*(k-1))*aval(q**k)*term(k-1),
              'full degree-fifteen q-difference equation')
    # Explicit failure of the natural first-order equation obtained by
    # treating the grouped coefficient as a single partial-theta term.
    mismatch = term(1)-256*q**17*term(0)
    check(mismatch != 0, 'grouped F is not that first-order theta equation')
    for r in range(8):
        for k in range(1, 16):
            lhs = 256**k*q**(4*k*k+(13+r)*k)
            rhs = 256*q**(17+r)*q**(8*(k-1))*256**(k-1)*q**(4*(k-1)**2+(13+r)*(k-1))
            check(lhs == rhs, 'first-order eight-component system')
    return dict(scalar_order=15, coefficients_checked=19,
                first_order_mismatch=str(mismatch), component_equations=8)
