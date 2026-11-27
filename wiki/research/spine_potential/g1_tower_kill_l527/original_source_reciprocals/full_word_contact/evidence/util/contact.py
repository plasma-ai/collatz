"""Exact two-point contact tests on complete ordinary words.

The two-dimensional image is priced in the original variable.  No finite
fixture is an infinite H1 source.  All image divisions and combinations are
recorded, and an exact determinant identity is checked before reduction.
"""
from fractions import Fraction as Q
from math import gcd, lcm, log2

from sympy import Matrix, Poly, symbols, gcd as poly_gcd
from sympy.matrices.normalforms import hermite_normal_form
from .words import prefix, check, val


def primitive(v):
    den = lcm(*(x.denominator for x in v))
    z = [int(x * den) for x in v]
    g = gcd(*z)
    return [x // g for x in z]


def convolution(a, b):
    z = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            z[i + j] += x * y
    return z


def gauss(rows):
    """Exact Euclidean Gauss reduction, keeping the change of basis."""
    rows = [list(r) for r in rows]
    trans = [[1, 0], [0, 1]]
    for _ in range(100000):
        norm = [sum(x*x for x in r) for r in rows]
        if norm[1] < norm[0]:
            rows.reverse()
            trans.reverse()
            norm.reverse()
        dot = sum(x*y for x, y in zip(*rows))
        mu = (2*dot + norm[0]) // (2*norm[0])
        if not mu:
            return rows, trans
        rows[1] = [x-mu*y for x, y in zip(rows[1], rows[0])]
        trans[1] = [x-mu*y for x, y in zip(trans[1], trans[0])]
    raise RuntimeError('Gauss iteration guard')


def word(name, length):
    tau = lambda j: j.bit_count() % 2
    if name == 'ramp':
        ds = [6+j for j in range(length)]
        gaps = ['E'] * (length-1)
    elif name == 'thue':
        ds = [6+j+tau(j) for j in range(length)]
        gaps = ['E'] * (length-1)
    elif name in ('mixed', 'mixed_thue'):
        ds = [7+5*j+(tau(j) if name == 'mixed_thue' else 0)
              for j in range(length)]
        gaps = ['E'+'OOEOE'*(5+j) for j in range(length-1)]
    elif name == 'irregular':
        ds = [12+j+3*tau(j)+((j*j+3*j) % 7) for j in range(length)]
        gaps = [('E', 'EOOE', 'EOEE', 'EEOEEOOEE')[j % 4]
                for j in range(length-1)]
    elif name.startswith('constant'):
        d = int(name.removeprefix('constant'))
        ds = [d]*length
        gaps = ['E']*(length-1)
    else:
        raise ValueError(name)
    return ds, gaps


def data(ds, gaps):
    f = prefix(ds, gaps, fast=True)
    D, K, C = [], [], []
    for j, gap in enumerate(gaps):
        a, o = 0, 0
        for t, c in enumerate(gap):
            if c == 'O':
                a *= 3
                o += 1
            else:
                a += 2**t
        D.append(ds[j]+o)
        K.append(len(gap)+ds[j+1])
        C.append(a)
    f.update(D=D, K=K, C=C, depths=ds, gaps=gaps)
    return f


def space(f, i, h, p, integral=False):
    q = 2*h-p
    check(p > 0 and q > 0 and i >= q, 'contact bounds')
    d = f['depths'][i]
    fw = [Q(0)]
    for j in range(1, p+1):
        k = f['N'][i+j-1]-f['N'][i]
        s = f['S'][i+j]-f['S'][i]
        fw.append(-Q(2)**(k-d*(j-1))*f['C'][i+j-1]*Q(3)**(d*j-s))
    bw = []
    for k in range(q+1):
        dm = f['S'][i]-f['S'][i-k]
        km = f['N'][i]-f['N'][i-k-1]
        bw.append(f['C'][i-k-1]*Q(3)**(dm-d*k)*Q(2)**(d*(k+1)-km))
    rows = []
    for k in range(p):
        rows.append([fw[k-j] if j <= k else Q(0) for j in range(h+1)] +
                    [Q(j == k) for j in range(h+1)])
    for k in range(h-q+1, h+1):
        rows.append([bw[j-k] if j >= k else Q(0) for j in range(h+1)] +
                    [Q(j == k) for j in range(h+1)])
    integer = [primitive(r) for r in rows]
    ker = Matrix(integer).nullspace()
    rational = [[Q(int(x.p), int(x.q)) for x in v] for v in ker]
    pairs = (integral_kernel(rational) if integral and len(rational) == 2 else
             [primitive(v) for v in rational])
    for v in pairs:
        check(all(sum(x*y for x, y in zip(r, v)) == 0 for r in integer),
              'all complete-word contact equations')
    return pairs, d, fw, bw


def xgcd(a, b):
    oldr, r, olds, s, oldt, t = a, b, 1, 0, 0, 1
    while r:
        q = oldr // r
        oldr, r = r, oldr-q*r
        olds, s = s, olds-q*s
        oldt, t = t, oldt-q*t
    if oldr < 0:
        oldr, olds, oldt = -oldr, -olds, -oldt
    check(olds*a+oldt*b == oldr, 'integer Bezout')
    return oldr, olds, oldt


def integral_kernel(vs):
    """All integral points in a two-dimensional rational nullspace.

    The nullspace has two free coordinates equal to the standard basis.
    Each other coordinate imposes one congruence on those integer parameters.
    The intersection is maintained exactly in column Hermite form.
    """
    basis = Matrix.eye(2)
    for c0, c1 in zip(*vs):
        den = lcm(c0.denominator, c1.denominator)
        if den == 1:
            continue
        raw = Matrix([[int(c0*den), int(c1*den)]])*basis
        a, b = int(raw[0]), int(raw[1])
        g, u, v = xgcd(a, b)
        if not g:
            continue
        multiple = den // gcd(g, den)
        if multiple == 1:
            continue
        change = Matrix([[u*multiple, b//g], [v*multiple, -a//g]])
        basis = hermite_normal_form(basis*change)
    out = []
    for j in range(2):
        row = [sum(vs[t][k]*int(basis[t,j]) for t in range(2))
               for k in range(len(vs[0]))]
        check(all(x.denominator == 1 for x in row), 'full integral contact lattice')
        out.append([int(x) for x in row])
    return out


def evaluate(f, i, h, d, v):
    weights = [2**(j*d)*3**((h-j)*d) for j in range(h+1)]
    aa = 2**d*sum(v[j]*weights[j] for j in range(h+1))
    bb = sum(v[h+1+j]*weights[j] for j in range(h+1))
    a = aa*3**f['S'][i]
    b = aa*f['B'][i]+2**f['N'][i]*bb
    g = gcd(a, b)
    return (a, b), g


def measure(f, a, b):
    value = a*f['M']+b
    v = val(value, 2)
    norm = abs(a)+abs(b)
    determined = bool(value) and (a == 0 or v < f['N'][-1]+1+(val(a, 2) or 0))
    return dict(root=value == 0, source_order=v, norm_bits=norm.bit_length(),
                positive_gain=bool(value) and 2**v > norm,
                gain=None if not value else v-log2(norm), determined=determined,
                a=hex(a), b=hex(b))


def test(name, i, h, p=None, integral=False):
    p = h if p is None else p
    ds, gaps = word(name, i+2*h+6)
    f = data(ds, gaps)
    pairs, d, fw, bw = space(f, i, h, p, integral=integral)
    check(len(pairs) >= 2, 'dimension lower bound')
    images = [evaluate(f, i, h, d, v) for v in pairs]
    kappas = []
    independent = None
    for j in range(len(pairs)):
        for k in range(j+1, len(pairs)):
            a, b = pairs[j][:h+1], pairs[j][h+1:]
            c, e = pairs[k][:h+1], pairs[k][h+1:]
            det = [u-v for u, v in zip(convolution(a, e), convolution(c, b))]
            check(all(not v for t, v in enumerate(det) if t != p),
                  'two-point determinant is one monomial')
            kap = det[p]
            (x, y), _ = images[j]
            (z, t), _ = images[k]
            expected = kap*2**(f['N'][i]+d*(p+1))*3**(f['S'][i]+d*(2*h-p))
            check(x*t-z*y == expected, 'full original determinant price')
            kappas.append(kap)
            if kap and independent is None:
                independent = (j, k)
    out = dict(name=name, i=i, h=h, p=p, q=2*h-p, integral_kernel=integral,
               original_N=f['N'][i], original_S=f['S'][i],
               nullity=len(pairs), image_rank=2 if independent else 1,
               source_bits=f['M'].bit_length(), final_N=f['N'][-1])
    if independent is None:
        # Remove the entire common formal polynomial before specialization.
        w = symbols('w')
        v = pairs[0]
        ap = Poly(sum(v[j]*w**j for j in range(h+1)), w)
        bp = Poly(sum(v[h+1+j]*w**j for j in range(h+1)), w)
        common = poly_gcd(ap, bp)
        ap, bp = ap.exquo(common), bp.exquo(common)
        raw = [Q(ap.nth(j)) for j in range(h+1)]+[Q(bp.nth(j)) for j in range(h+1)]
        v = primitive(raw)
        (a, b), g = evaluate(f, i, h, d, v)
        check(g != 0, 'reduced rational pair specializes nontrivially')
        out['rank_one'] = measure(f, a//g, b//g)
        out['common_degree'] = common.degree()
        return out
    j, k = independent
    basis = []
    removed = []
    for ix in (j, k):
        (a, b), g = images[ix]
        basis.append([a//g, b//g])
        removed.append(g)
    det = basis[0][0]*basis[1][1]-basis[1][0]*basis[0][1]
    check(det != 0, 'independent primitive image')
    reduced, trans = gauss(basis)
    out['basis'] = [measure(f, *r) for r in basis]
    out['det_bits'] = abs(det).bit_length()
    out['det_v2'] = val(det, 2)
    out['removed_2'] = [val(g, 2) for g in removed]
    out['removed_3'] = [val(g, 3) for g in removed]
    out['reduced'] = []
    for r, ts in zip(reduced, trans):
        check(r == [sum(ts[t]*basis[t][v] for t in range(2)) for v in range(2)],
              'integer image change of basis')
        lift = [sum(Q(ts[t], removed[t])*pairs[(j, k)[t]][v] for t in range(2))
                for v in range(2*h+2)]
        lifted = primitive(lift)
        (a, b), g = evaluate(f, i, h, d, lifted)
        check(a*r[1] == b*r[0], 'full rational coefficient lift to original image')
        g = gcd(*r)
        mr = measure(f, r[0]//g, r[1]//g)
        mr['lift_bits'] = max(abs(v) for v in lifted).bit_length()
        mr['combination_bits'] = max(abs(v) for v in ts).bit_length()
        out['reduced'].append(mr)
    return out
