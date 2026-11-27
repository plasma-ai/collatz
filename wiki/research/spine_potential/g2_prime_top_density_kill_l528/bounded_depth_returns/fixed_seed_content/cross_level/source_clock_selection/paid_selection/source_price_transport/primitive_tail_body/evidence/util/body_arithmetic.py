"""Exact prefix arithmetic and complete primitive-body optimization.

All checks raise explicitly, including under Python optimization.
"""
from fractions import Fraction as F
from math import gcd


def need(ok, msg):
    if not ok:
        raise AssertionError(msg)


def v(x, p):
    x = abs(x)
    need(x > 0, "valuation of zero")
    k = 0
    while x % p == 0:
        x //= p
        k += 1
    return k


def orbit(z, p, H):
    ys, aa, ee, ks = [z], [1], [0], [0]
    for t in range(H):
        y = ys[-1]
        even = y % 2 == 0
        ys.append(p*y//2 if even else (y+1)//2)
        aa.append(p*aa[-1] if even else aa[-1])
        ee.append(p*ee[-1] if even else ee[-1]+2**t)
        ks.append(ks[-1]+int(even))
        need(aa[-1]*z+ee[-1] == 2**(t+1)*ys[-1], "prefix identity")
    return ys, aa, ee, ks


def body_price(z, p, q, M0, t, Y, k):
    """Exact B_q(t): two least prices of distinct rays in Gamma_{z,q}."""
    best = []  # at most three (price, A, B), distinct rays, sorted

    def offer(price, A, B):
        for j, (pp, aa_, bb_) in enumerate(best):
            if (aa_, bb_) == (A, B):
                if pp <= price:
                    return
                del best[j]
                break
        best.append((price, A, B))
        best.sort()
        del best[3:]

    def bound2():
        if len(best) < 2:
            return Y
        return min(Y, best[1][0])

    lgY = Y.bit_length()-1
    pk = p**k
    slices = 0
    for d in range(1, q*z+1, 2):
        if d > Y*(Y+1):
            break
        for i in range(0, k+1):          # i = k - r, native order of S
            r = k-i
            if r and d % p == 0:
                continue
            pi = p**i
            if pi*d > bound2()*(Y+1):
                break
            pr = pk//pi
            nu_lo = max(M0, t-lgY)
            for nu in range(nu_lo, 10**9):
                if nu >= t:
                    q2, S = 1, 2**(nu-t)*pi*d
                else:
                    q2, S = 2**(t-nu), pi*d
                b2 = bound2()
                if nu >= t and S > b2*(Y+1):
                    break
                if q2 > b2 or S > b2*(Y+1):
                    continue
                slices += 1
                V = 2**nu*d
                W2 = 2**nu
                low = 1
                if d > q:
                    low = max(1, -(-(W2*(d-q))//((z-1)*pr)))
                high = W2*(d+q)//((z+1)*pr)
                if low > high:
                    continue
                center = S//(q2*(Y+1))
                for start, step in ((min(high, center), -1), (max(low, center+1), 1)):
                    h, got = start, 0
                    while low <= h <= high and got < 2:
                        if h % 2 and gcd(h, d) == 1 and (r == k or h % p):
                            al = q2*h
                            be = S-al*Y
                            A, B = pr*h, V-z*pr*h
                            need(gcd(al, be) == 1 and gcd(A, B) == 1, "primitive")
                            need(F(W2, A+abs(B)) >= F(1, q), "quality")
                            offer(max(al, abs(be)), A, B)
                            got += 1
                        h += step
    rows = best[:2]
    need(len(rows) == 2, "pair exists")
    return rows, slices


def local(z, aa, ee, t, A, B):
    al, be = 2**t*A, aa[t]*B-A*ee[t]
    g = gcd(al, be)
    return al//g, be//g
