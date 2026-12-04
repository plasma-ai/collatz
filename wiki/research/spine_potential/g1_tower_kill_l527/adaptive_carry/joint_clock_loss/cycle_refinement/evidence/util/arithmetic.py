"""Exact generalized-cycle constructions and conditional minimization.

These routines use integers throughout. Validation raises explicitly, including
under python -O. No search over words is claimed complete by these helpers.
"""

from fractions import Fraction
from functools import cache
from math import gcd, prod

from tools import log2_enclosure


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_cycle(edges, q=3, sign=1, h=1):
    require(bool(edges), 'empty cycle')
    A = B = S = 0
    for i, edge in enumerate(edges):
        m, n, D, K, C = (int(edge[key]) for key in ('m', 'n', 'D', 'K', 'C'))
        require(min(m, n, C) > 0 and min(D, K) >= h, 'positive data and floor')
        require(all(gcd(v, 2*q) == 1 for v in (m, n, C)), 'natural units')
        require(n << K == q**D*m + sign*C, 'edge equation')
        require(n == int(edges[(i+1) % len(edges)]['m']), 'cycle return')
        S = q**D*S + (1 << B)*C
        A += D
        B += K
    require(S == sign*((1 << B)-q**A)*int(edges[0]['m']), 'composite closure')
    return B, A, prod(int(e['C']) for e in edges)


def mean_interval(N, P, t):
    if P & (P-1) == 0:
        lo = hi = Fraction(P.bit_length()-1)
    else:
        lo, hi = log2_enclosure(P, 64)
    return (Fraction(99*N, 100)-hi)/t, (Fraction(99*N, 100)-lo)/t


def mean_exceeds(N, P, t, bound):
    a, b = bound.numerator, bound.denominator
    exponent = 99*N*b-100*t*a
    return exponent >= 0 and (1 << exponent) > P**(100*b)


def unit_ends(lo, hi, q):
    found = set()
    for residue in range(2*q):
        if gcd(residue, 2*q) != 1:
            continue
        first = lo+(residue-lo) % (2*q)
        last = hi-(hi-residue) % (2*q)
        if first <= last:
            found.update((first, last))
    return sorted(found)


def three_edge_minima(Ds, Ks, q=3, sign=1):
    """Full two-bank census and all endpoint-only trees, at fixed exponents."""
    d0, d1, d2 = Ds
    k0, k1, k2 = Ks
    a, b, c = q**d0, q**d1, q**d2
    if sign == 1:
        ml, mh = a//(1 << k0)+1, ((1 << (k1+k2))-1)//(b*c)
        nl, nh = a*b//(1 << (k0+k1))+1, ((1 << k2)-1)//c
    else:
        ml, mh = (1 << (k1+k2))//(b*c)+1, (a-1)//(1 << k0)
        nl, nh = (1 << k2)//c+1, (a*b-1)//(1 << (k0+k1))

    def nrange(m):
        return ((b*m//(1 << k1)+1, nh) if sign == 1 else
                (nl, (b*m-1)//(1 << k1)))

    def mrange(n):
        return ((ml, ((n << k1)-1)//b) if sign == 1 else
                ((n << k1)//b+1, mh))

    def product(m, n):
        cs = (sign*((m << k0)-a), sign*((n << k1)-b*m),
              sign*((1 << k2)-c*n))
        require(min(cs) > 0, 'positive census tolls')
        return prod(cs)

    full = None
    for m in range(ml, mh+1):
        if gcd(m, 2*q) != 1:
            continue
        lo, hi = nrange(m)
        for n in range(lo, hi+1):
            if gcd(n, 2*q) == 1:
                P = product(m, n)
                full = P if full is None else min(full, P)
    tree_products = []
    for m in unit_ends(ml, mh, q):
        for n in unit_ends(*nrange(m), q):
            tree_products.append(product(m, n))
    for n in unit_ends(nl, nh, q):
        for m in unit_ends(*mrange(n), q):
            tree_products.append(product(m, n))
    return full, min(tree_products, default=None)


def embed(word, d0, k0, d1, k1, q=3, sign=1, base=1):
    """Minimize the product over every bank shift for this fixed word."""
    A = B = S = 0
    require(bool(word), 'nonempty interior word')
    for e in word:
        require(min(e['D'], e['K'], e['C']) >= 1, 'positive word data')
        require(gcd(e['C'], 2*q) == 1, 'interior toll unit')
        S = q**e['D']*S + (1 << B)*e['C']
        A += e['D']
        B += e['K']
    b, a = 1 << B, q**A
    r = (-sign*S*pow(a, -1, b)) % b
    u = (a*r+sign*S)//b
    alpha, beta = sign*((r << k0)-q**d0*base), sign*(b << k0)
    gamma, delta = sign*((base << k1)-q**d1*u), sign*q**d1*a
    if sign == 1:
        low, high = (-alpha)//beta+1, (gamma-1)//delta
    else:
        low, high = gamma//delta+1, (alpha-1)//(-beta)
    low = max(low, (-r)//b+1, (-u)//a+1)
    if low > high:
        return None
    best = None
    for residue in range(2*q):
        for z in {low+(residue-low) % (2*q), high-(high-residue) % (2*q)}:
            if not low <= z <= high:
                continue
            m, n = r+b*z, u+a*z
            x, y = alpha+beta*z, gamma-delta*z
            if gcd(m*n*x*y, 2*q) != 1:
                continue
            require(min(m, n, x, y) > 0, 'positive boundary segment')
            if best is not None and x*y >= best['boundary_product']:
                continue
            es = [dict(m=base, n=m, D=d0, K=k0, C=x)]
            cur = m
            for e in word:
                numerator = q**e['D']*cur+sign*e['C']
                require(numerator % (1 << e['K']) == 0, 'prefix integrality')
                nxt = numerator >> e['K']
                es.append(dict(m=cur, n=nxt, **e))
                cur = nxt
            require(cur == n, 'composed endpoint')
            es.append(dict(m=n, n=base, D=d1, K=k1, C=y))
            check_cycle(es, q, sign)
            best = dict(boundary_product=x*y, product=prod(e['C'] for e in es),
                        z=z, interval=(low, high), edges=es)
    return best


def odd_residue(n, a):
    c = n % a
    if c % 2 == 0:
        c += a
    require(0 < c < 2*a, 'odd residue range')
    return c


def strip(n, q, h, a):
    require(n > 0 and n % a == 0, 'valuation floor')
    n //= a
    d = h
    while n % q == 0:
        n //= q
        d += 1
    return n, d


def construct(K, h, q=3, sign=1):
    """Terminating bounded-toll cycle for the declared native/control domain."""
    require((q, sign) in ((3, 1), (3, -1), (5, 1)), 'supported domain')
    a, b = q**h, 1 << h
    require(h >= 1 and K >= h and (1 << K) > 2*a, 'terminal exponent range')
    C = odd_residue(sign*(1 << K), a)
    n, d = strip((1 << K)-sign*C, q, h, a)
    final = dict(m=n, n=1, D=d, K=K, C=C)
    backwards = []
    threshold = (2*a)//b if sign == 1 else (2*a+a-b-1)//(a-b)
    while n > threshold:
        C = odd_residue(sign*b*n, a)
        m, d = strip(b*n-sign*C, q, h, a)
        require(0 < m < n, 'strict descent')
        backwards.append(dict(m=m, n=n, D=d, K=h, C=C))
        n = m
    if sign == 1:
        d = h
        k = max(h, (a//n).bit_length())
        C = (n << k)-a
        require(0 < C < a and k <= a.bit_length(), 'bounded entry')
    else:
        k, d, power = h, h, a
        while power <= b*n:
            d += 1
            power *= q
        C = power-b*n
        require(0 < C < q*b*threshold+2*a, 'bounded minus entry')
    es = [dict(m=1, n=n, D=d, K=k, C=C)] + list(reversed(backwards)) + [final]
    check_cycle(es, q, sign, h)
    if sign == 1:
        require(all(e['C'] < 2*a for e in es), 'uniform toll bound')
    return es


def log_two(target, q, M):
    modulus = q
    k = next(i for i in range(q-1) if pow(2, i, modulus) == target % modulus)
    order = q-1
    for _ in range(1, M):
        modulus *= q
        choices = [k+j*order for j in range(q)
                   if pow(2, k+j*order, modulus) == target % modulus]
        require(len(choices) == 1, 'unique discrete logarithm lift')
        k = choices[0]
        order *= q
    require(pow(2, k, q**M) == target % (q**M), 'lifted congruence')
    return k, order


def refinement_minima(D, K, h, q=3):
    """Complete finite recursion for positive source-one refinements."""
    powers = [q**d for d in range(D+1)]

    @cache
    def best(d, k, m, t):
        if min(d, k) < h*t or (1 << k) <= powers[d]*m:
            return None
        if t == 1:
            C = (1 << k)-powers[d]*m
            return C if C > 0 and gcd(C*m, 2*q) == 1 else None
        answer = None
        for d0 in range(h, d-h*(t-1)+1):
            for k0 in range(h, k-h*(t-1)+1):
                lo = powers[d0]*m//(1 << k0)+1
                hi = ((1 << (k-k0))-1)//powers[d-d0]
                for n in range(lo, hi+1):
                    if gcd(n, 2*q) != 1:
                        continue
                    suffix = best(d-d0, k-k0, n, t-1)
                    if suffix is not None:
                        P = ((n << k0)-powers[d0]*m)*suffix
                        answer = P if answer is None else min(answer, P)
        return answer

    return {t: P for t in range(1, min(D, K)//h+1)
            if (P := best(D, K, 1, t)) is not None}


def paid_path(q, C, K):
    """A source-one positive edge with exact binary valuation K."""
    d = 1
    require((q**d+C) % 8 == 0, 'initial lifted residue')
    for k in range(3, K):
        if (pow(q, d, 1 << (k+1))+C) % (1 << (k+1)):
            d += 1 << (k-2)
    if (pow(q, d, 1 << (K+1))+C) % (1 << (K+1)) == 0:
        d += 1 << (K-2)
    value = q**d+C
    require(value % (1 << K) == 0 and value % (1 << (K+1)) != 0,
            'exact binary valuation')
    n = value >> K
    require(n > 0 and gcd(n*C, 2*q) == 1, 'paid path natural units')
    return d, n
