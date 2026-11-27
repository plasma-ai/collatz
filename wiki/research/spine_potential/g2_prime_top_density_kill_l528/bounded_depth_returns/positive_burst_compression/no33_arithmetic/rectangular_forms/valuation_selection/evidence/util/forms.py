"""Exact finite forms, saturated quotients and binary-lattice certificates."""

from fractions import Fraction as F
from math import gcd

from flint import fmpq_mat, fmpz_mat

from checks import require
from rectangular import cumulative, kernel_basis, matrix, vp

q, z = F(8, 9), F(128, 243)


def frac(x):
    return F(int(x.numerator), int(x.denominator))


def rows(a):
    return [[int(a[i, j]) for j in range(a.ncols())] for i in range(a.nrows())]


def val(x, p=3):
    return None if not x else vp(x.numerator, p) - vp(x.denominator, p)


def setup(bits, n):
    require(n >= 1 and len(bits) >= 9 * n, 'Complete original prefix')
    require(all(b in (0, 1) for b in bits), 'Binary input')
    m, d = 8 * n, 2 * n
    c = cumulative(bits)
    partial, total = [], F(0)
    for j in range(m + 1):
        total += q ** (j * (j - 1) // 2 + c[j]) * z**j
        partial.append(total)
    t = q**m * z
    return dict(n=n, M=m, d=d, C=c, S=partial, t=t, bits=bits,
                E=68*n*n+46*n, V=120*n*n+75*n+7,
                rho=(d+1)*q**(40*n*n+4*n-1)*z**(9*n+1)/(1-t))


def pair(st, r):
    require(len(r) == st['d'] + 1, 'Full coefficient vector')
    p = sum((r[k]*st['t']**k*st['S'][st['M']-k] for k in range(len(r))), F(0))
    b = sum((r[k]*st['t']**k for k in range(len(r))), F(0))
    require((p*3**st['E']).denominator == (b*3**st['E']).denominator == 1,
            'Unreduced original denominator')
    return p, b


def verify_vector(st, r):
    m, d, c, n = st['M'], st['d'], st['C'], st['n']
    require(any(r), 'Nonzero coefficient vector')
    for i in range(1, n+1):
        value = sum((r[k]*q**(-i*k+k*(k+1)//2+c[m+i-k]-c[m+i])
                     for k in range(d+1)), F(0))
        require(value == 0, 'Original rational kernel equation')


def analysis(st, r):
    p, b = pair(st, r)
    a, bb = int(p*3**st['E']), int(b*3**st['E'])
    norm = max(map(abs, r))
    va, vb = val(F(a)), val(F(bb))
    tg = bool(a and (not bb or va < vb))
    rg = 126*abs(b) > norm*st['rho']
    m, d, c = st['M'], st['d'], st['C']
    delta = [d*d+d+2*c[m-d]-k*k-k-2*c[m-k] for k in range(d+1)]
    profile = [(val(F(r[k]))+delta[k], k) for k in range(d+1) if r[k]]
    minimum = min(x[0] for x in profile)
    unique = sum(x[0] == minimum for x in profile) == 1
    if unique:
        estar = m*m+4*m+d*d+d+2*c[m-d]
        require(va == st['E']-estar+minimum, 'Unique finite minimum formula')
        el = (m-d)**2+4*(m-d)+2*c[m-d]
        require(vb is None or vb >= va+el, 'Unique minimum valuation gap')
    require(abs(a) <= 5*norm*3**st['E'] and abs(bb) <= 5*norm*3**st['E'],
            'Full original height')
    return dict(P=p, Q=b, A=a, B=bb, TG=tg, RG=rg, norm=norm, unique=unique)


def bn_power(n):
    numerator = 7*n**3+3*n*n+2*n
    require(numerator % 3 == 0, 'Integral exponent in counting bound')
    return (2*n+1)**n*3**(numerator//3)


def enough(st, a):
    return (a/(st['d']+1))**(st['n']+1) > bn_power(st['n'])**2


def gauss(g):
    """Reduce a positive binary Gram form, retaining its unimodular change."""
    a, b, c = map(frac, (g[0, 0], g[0, 1], g[1, 1]))
    require(a > 0 and a*c-b*b > 0, 'Positive projected Gram form')
    u, v = [1, 0], [0, 1]
    while True:
        if c < a:
            a, c, u, v = c, a, v, u
        mu = (2*b.numerator*a.denominator+b.denominator*a.numerator)//(
            2*b.denominator*a.numerator)
        if mu == 0:
            require(a <= c and 2*abs(b) <= a, 'Exact Gauss reduction')
            transform = fmpq_mat([u, v])
            require(abs(transform.det()) == 1, 'Unimodular Gauss change')
            reduced = transform*g*transform.transpose()
            require([frac(reduced[0, 0]), frac(reduced[0, 1]), frac(reduced[1, 1])]
                    == [a, b, c], 'Reconstructed reduced Gram form')
            return a, b, c, u, v
        c, b = c-2*mu*b+mu*mu*a, b-mu*a
        v = [v[i]-mu*u[i] for i in range(2)]


def quotient_data(bits, n):
    st = setup(bits, n)
    am = matrix(bits, st['M'], st['d'], range(1, n+1))
    k, rank = kernel_basis(am)
    require(rank == n, 'Local row rank')
    h, change = am.transpose().hnf(transform=True)
    require(change*am.transpose() == h and abs(int(change.det())) == 1,
            'Saturated kernel Hermite certificate')
    raw = fmpz_mat(rows(change)[n:])
    require(raw.hnf() == k.hnf(), 'Complete integral kernel lattice')
    pairs = fmpz_mat([[int(x*3**st['E']) for x in pair(st, r)] for r in rows(k)])
    h, change = pairs.hnf(transform=True)
    require(change*pairs == h and abs(int(change.det())) == 1,
            'Full image and zero-fibre Hermite certificate')
    require(sum(any(row) for row in rows(h)) == 2, 'Evaluation rank two')
    basis = rows(change*k)
    zi = fmpz_mat(basis[2:]).lll()
    require(zi.hnf() == fmpz_mat(basis[2:]).hnf(), 'Unchanged zero fibre')
    require(all(pair(st, r) == (0, 0) for r in rows(zi)), 'Exact common zero fibre')
    zz, tt = fmpq_mat(zi), fmpq_mat(basis[:2])
    inverse = (zz*zz.transpose()).inv()

    def project_gram(t):
        return t*t.transpose()-t*zz.transpose()*inverse*zz*t.transpose()

    a, b, c, u, v = gauss(project_gram(tt))
    tt = fmpq_mat([u, v])*tt
    coordinates = tt*zz.transpose()*inverse
    nearest = fmpq_mat([[(frac(coordinates[i, j])+F(1, 2)).__floor__()
                        for j in range(n-1)] for i in range(2)])
    tt -= nearest*zz
    require(all(tt[i, j].denominator == 1 for i in range(2)
                for j in range(st['d']+1)), 'Integral quotient representatives')
    basis = rows(tt)+rows(zi)
    require(fmpz_mat(basis).hnf() == k.hnf(), 'No image-index loss')
    g = project_gram(tt)
    require([frac(g[0, 0]), frac(g[0, 1]), frac(g[1, 1])] == [a, b, c],
            'Representative shortening preserves projected metric')
    return st, k, basis, g


def congruence(g, c1, c2, modulus):
    first = gcd(c1, modulus)
    content = gcd(first, c2)
    m, y = modulus//first, first//content
    x = (-c2//content*pow(c1//first, -1, m)) % m if m > 1 else 0
    r = fmpz_mat([[m, 0], [x, y]])
    require(c1*m % modulus == (c1*x+c2*y) % modulus == 0,
            'Congruence generators')
    index = modulus//content
    require(int(r.det()) == index, 'Complete nonunit congruence index')
    rr = fmpq_mat(r)
    a, b, c, u, v = gauss(rr*g*rr.transpose())
    require(a*c-b*b == frac(g.det())*index**2, 'Exact quotient covolume')
    coords = [sum(u[k]*int(r[k, i]) for k in range(2)) for i in range(2)]
    divisor = gcd(*coords)
    line = [x//divisor for x in coords]
    if next(x for x in line if x) < 0:
        line = [-x for x in line]
    return dict(a=a, b=b, c=c, chi=(a*c-b*b)/a**2,
                index=index, line=line, coords=coords, R=r)


def cut_coefficients(st, basis, j):
    answer = []
    for r in basis[:2]:
        p, b = pair(st, r)
        a = 3**st['E']*(p-st['S'][j]*b)/q**st['C'][j]
        require(a.denominator == 1, 'Integral prefix-cut form')
        answer.append(int(a))
    return answer


def cut(st, basis, g, j):
    beta = st['E']-st['d']*(2*st['M']+5)
    exponent = beta-j*j-4*j
    require(0 <= j <= 6*st['n'] and exponent > 0, 'Prefix-cut range')
    return congruence(g, *cut_coefficients(st, basis, j), 3**exponent)


def area_check(st, j, rec):
    n, d = st['n'], st['d']
    s = d*(2*st['M']+5)
    ej = j*j+4*j+2*st['C'][j]
    area2 = F(2**(2*st['V']), 3**(4*s+2*ej))*(1-st['t']**2)/st['rho']**2
    closed = F(64, (d+1)**2)*F(3)**(2*(16*n*n+33*n+3-ej))*(
        1-st['t'])**2*(1-st['t']**2)
    require(area2 == closed, 'Closed area identity with all prices')
    require(rec['a']*rec['c']-rec['b']**2 >= area2, 'Charged area lower bound')
    if j == 3*n:
        require(rec['chi'] <= 3**(4*n*n), 'Finite local shape test')
        require((area2/F((d+1)**2*3**(4*n*n)))**(n+1) > bn_power(n)**4,
                'Shape cap suffices for the counting bound')


def decode(r, length):
    g, reverse = -r, []
    for j in range(length, 1, -1):
        difference = g-q**(j*(j-1)//2)*z**j
        value = val(difference)
        h = (j-1)**2+4*(j-1)
        if value not in (-h, -h+2):
            return [], j
        bit = (value+h)//2
        reverse.append(bit)
        g = q**bit*difference
    suffix = list(reversed(reverse))
    result = []
    for bit in (0, 1):
        final = q**bit*(g-z)-1
        if not final or val(final) >= 0:
            result.append([bit]+suffix)
    return result, 1 if not result else None


def coefficient_profile(st, r):
    m, n, c = st['M'], st['n'], st['C']
    return [val(sum((F(r[k])*q**(k*m+(i-k)*(i-k-1)//2+c[i-k])*z**i
                    for k in range(min(i, len(r)-1)+1)), F(0)))
            for i in range(m, m-3*n-1, -1)]
