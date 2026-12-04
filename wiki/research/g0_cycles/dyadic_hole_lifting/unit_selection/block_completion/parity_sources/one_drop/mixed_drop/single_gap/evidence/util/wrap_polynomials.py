from bootstrap import OUTPUT

"""Full polynomial gcd / reset-deflation tests for original wrap forms."""
from collections import Counter
from itertools import permutations
from math import gcd
import gmpy2 as g
from closing_entropy import add, mul, divide as divide_raw, gcdpoly as gcdpoly_raw, evalpoly

def divide(p, q):
    return divide_raw([g.mpq(a) for a in p], [g.mpq(a) for a in q])

def gcdpoly(p, q):
    return gcdpoly_raw([g.mpq(a) for a in p], [g.mpq(a) for a in q])
stats = Counter()
examples = []

def primitive(p):
    den = g.mpz(1)
    for a in p:
        den = g.lcm(den, g.mpq(a).denominator)
    pp = [g.mpz(a * den) for a in p]
    content = g.mpz(0)
    for a in pp:
        content = g.gcd(content, a)
    return [a // content for a in pp] if content else []

def valuation(n, p):
    if not n:
        raise ArithmeticError('exact obligation at source line 35')
    return int(g.remove(abs(g.mpz(n)), p)[1])

def certificate(p, q):
    """Nonzero integer Bezout certificate, including constant cases."""
    if not p:
        if not len(q) == 1:
            raise ArithmeticError('exact obligation at source line 42')
        return abs(q[0])
    if not q:
        if not len(p) == 1:
            raise ArithmeticError('exact obligation at source line 45')
        return abs(p[0])
    m, n = (len(p) - 1, len(q) - 1)
    if m == n == 0:
        return g.gcd(p[0], q[0])
    if not m:
        return p[0] ** n
    if not n:
        return q[0] ** m
    N = m + n
    matrix = []
    for i in range(n):
        matrix.append([0] * i + list(reversed(p)) + [0] * (n - 1 - i))
    for i in range(m):
        matrix.append([0] * i + list(reversed(q)) + [0] * (m - 1 - i))
    det = g.mpz(0)
    for perm in permutations(range(N)):
        term = g.mpz(1)
        for i, j in enumerate(perm):
            term *= matrix[i][j]
        inv = sum((perm[i] > perm[j] for i in range(N) for j in range(i + 1, N)))
        det += -term if inv % 2 else term
    if not det:
        raise ArithmeticError('exact obligation at source line 67')
    return abs(det)

def observe(src, vec, R, C, f, Q, tag):
    if not R and (not C):
        stats['zero_forms'] += 1
        return
    den = g.mpz(1)
    for a in R + C:
        den = g.lcm(den, g.mpq(a).denominator)
    RR, CC = ([g.mpz(a * den) for a in p] for p in (R, C))
    H = primitive(gcdpoly(RR, CC))
    U, rem = divide(RR, H)
    if not not rem:
        raise ArithmeticError('exact obligation at source line 80')
    V, rem = divide(CC, H)
    if not not rem:
        raise ArithmeticError('exact obligation at source line 81')
    if not all((g.mpq(a).denominator == 1 for a in U + V)):
        raise ArithmeticError('exact obligation at source line 82')
    U, V = ([g.mpz(a) for a in p] for p in (U, V))
    h = len(H) - 1
    stats['degree_' + str(h)] += 1
    if not len(gcdpoly(U, V)) == 1:
        raise ArithmeticError('exact obligation at source line 86')
    res = certificate(U, V)
    uq, vq = (evalpoly(U, Q), evalpoly(V, Q))
    for p in (2, 3):
        active = [valuation(z, p) for z in (uq, vq) if z]
        if not (active and min(active) <= valuation(res, p)):
            raise ArithmeticError('exact obligation at source line 91')
    stats['coprime_value_content_checks'] += 1
    D, n = (src['D'], src['n'])
    z = sum((c * n[i] for i, c in vec.items()))
    yz = uq * n[f] + vq * D
    if not evalpoly(H, Q) * yz == Q * den * z:
        raise ArithmeticError('exact obligation at source line 96')
    k = src['w'][-1]
    K = src['K']
    F = sum(src['w'][f:K - 1])
    ss = K - f
    pp = g.mpz(3) ** ss
    aa = g.mpq(-1, 3)
    for i in range(K - 2, f - 1, -1):
        aa = ((g.mpz(1) << src['w'][i]) * aa - 1) / 3
    if not aa.denominator == pp:
        raise ArithmeticError('exact obligation at source line 107')
    beta = (U[0] if U else 0) * aa + (V[0] if V else 0)
    if beta:
        remainder_num = yz * beta.denominator - beta.numerator * D
        if remainder_num:
            bval = valuation(beta.numerator, 2) - valuation(beta.denominator, 2)
            rval = valuation(remainder_num, 2) - valuation(D * beta.denominator, 2)
            if bval < rval:
                if not valuation(yz, 2) == bval:
                    raise ArithmeticError('exact obligation at source line 117')
                stats['nonzero_reset_constant_decided'] += 1
        stats['nonzero_reset_constant'] += 1
    else:
        if not (U and U[0]):
            raise ArithmeticError('exact obligation at source line 121')
        V2 = add([aa.numerator * a for a in U], [pp * a for a in V])
        if not (not V2 or not V2[0]):
            raise ArithmeticError('exact obligation at source line 123')
        V2 = V2[1:]
        U2 = [(g.mpz(1) << F) * a for a in U]
        z2 = evalpoly(U2, Q) * n[0] + evalpoly(V2, Q) * D
        if not pp * yz == Q * z2:
            raise ArithmeticError('exact obligation at source line 127')
        if V2:
            res2 = certificate(U2, V2)
            vals = [valuation(t, 3) for t in (evalpoly(U2, Q), evalpoly(V2, Q)) if t]
            if not min(vals) <= valuation(res2, 3):
                raise ArithmeticError('exact obligation at source line 131')
            stats['deflated_nonconstant_residue'] += 1
        else:
            homogeneous = evalpoly(H, Q) * evalpoly(U2, Q) / (pp * den)
            if not homogeneous * n[0] == z:
                raise ArithmeticError('exact obligation at source line 137')
            dd = g.remove(homogeneous.denominator, 2)[0]
            if not g.remove(dd, 3)[0] == 1:
                raise ArithmeticError('exact obligation at source line 139')
            if not g.remove(g.remove(abs(g.mpz(z)), 2)[0], 3)[0] >= D:
                raise ArithmeticError('exact obligation at source line 140')
            stats['aligned_integer_vector_nonstrict'] += 1
        stats['zero_reset_constant'] += 1
    if h and len(examples) < 10:
        examples.append(dict(tag=tag, degree=h, H=[str(a) for a in H], U=[str(a) for a in U], V=[str(a) for a in V], denominator=str(den), reset_constant=str(beta), resultant=str(res)))
