"""Exact finite Abel forms with numerator degree strictly below p."""

from fractions import Fraction as F
from math import gcd, lcm

from flint import fmpz_mat

from .checks import require
from .words import affine, evaluate, valuation


def data(blocks, ell, odd, a=3, b=1):
    ts, os, cs, sums = [0], [0], [], [F(0)]
    alpha = F(2)**ell / F(a)**odd
    for j, word in enumerate(blocks):
        require(bool(word) and set(word) <= {0, 1}, 'nonempty binary input block')
        _, deposit, _ = affine(word, a, b)
        cs.append(F(deposit) * F(2)**(ts[-1] - ell*j)
                  * F(a)**(odd*j - os[-1] - sum(word)))
        ts.append(ts[-1] + len(word))
        os.append(os[-1] + sum(word))
        sums.append(sums[-1] + cs[-1]*alpha**j)
    return dict(cs=cs, alpha=alpha, sums=sums, ts=ts, os=os,
                blocks=blocks, ell=ell, odd=odd, a=a, b=b)


def shorten(basis):
    if not basis:
        return []
    before = fmpz_mat(basis)
    after, transform = before.lll(transform=True)
    require(after == transform*before and abs(int(transform.det())) == 1,
            'unimodular finite-kernel shortening')
    return [[int(x) for x in row] for row in after.tolist()]


def row_kernel(rows, columns):
    if not rows:
        return [[int(i == j) for j in range(columns)] for i in range(columns)]
    matrix = fmpz_mat(rows)
    reduced, transform = matrix.transpose().lll(transform=True)
    require(reduced == transform*matrix.transpose(),
            'finite kernel exact transformation')
    require(abs(int(transform.det())) == 1, 'finite kernel unimodularity')
    basis = [[int(transform[i, j]) for j in range(columns)]
             for i in range(columns)
             if all(reduced[i, j] == 0 for j in range(len(rows)))]
    require(len(basis) == columns - matrix.rank(), 'full saturated finite kernel')
    require(all(sum(x*y for x, y in zip(q, row)) == 0
                for q in basis for row in rows), 'all finite kernel equations')
    return basis


def kernel(d, p, r):
    require(0 <= p < r <= len(d['cs']), 'finite cancellation window')
    rows = []
    for m in range(p, r):
        row = [d['cs'][m-i] for i in range(p+1)]
        denominator = lcm(*(x.denominator for x in row))
        integers = [int(x*denominator) for x in row]
        content = gcd(*integers)
        rows.append([x//content for x in integers] if content else integers)
    return shorten(row_kernel(rows, p+1))


def combine(basis, coordinates):
    require(len(basis) == len(coordinates), 'coordinate dimension')
    return [sum(c*b[i] for c, b in zip(coordinates, basis))
            for i in range(len(basis[0]))] if basis else []


def partials(q, alpha):
    total, result = F(0), []
    for i, coefficient in enumerate(q):
        total += coefficient*alpha**i
        result.append(total)
    return result


def integer_partials(q, alpha):
    denominator = alpha.denominator**(len(q)-1)
    return [int(x*denominator) for x in partials(q, alpha)]


def evaluations(q, d, p):
    ps = [sum((F(q[i])*d['cs'][m-i] for i in range(m+1)), F(0))
          for m in range(p)]
    return evaluate(q, d['alpha']), evaluate(ps, d['alpha'])


def record(q, d, p, r, source=None):
    require(len(q) == p+1 and any(q), 'nonzero finite polynomial domain')
    require(all(sum((F(q[i])*d['cs'][m-i] for i in range(p+1)), F(0)) == 0
                for m in range(p, r)), 'finite coefficient cancellation')
    qa, pa = evaluations(q, d, p)
    pp = partials(q, d['alpha'])
    sums, ts, os = d['sums'], d['ts'], d['os']
    error = sum((pp[i]*(sums[r-i]-sums[r-i-1]) for i in range(p)), F(0))
    error_abs = sum((abs(pp[i])*(sums[r-i]-sums[r-i-1])
                     for i in range(p)), F(0))
    require(qa*sums[r-p]+error == pa, 'finite Abel identity at zero source')
    require(qa*(1+sums[r-p])+error == qa+pa, 'finite Abel identity at source one')
    cone = qa > 0 and min(pp) >= 0
    nv = abs(qa)*(1+sums[r-p]) > error_abs
    if d['b'] == 1 and cone:
        require(pa >= 0 and qa+pa > 0, 'positive real-source cone certificate')
    word = [bit for block in d['blocks'][:r] for bit in block]
    aa, bb, modulus = affine(word, d['a'], d['b'])
    local_source = (-bb*pow(aa, -1, modulus)) % modulus if source is None else source
    endpoints = []
    for j in range(r+1):
        endpoint = F(d['a'])**os[j] * (local_source+sums[j]) / 2**ts[j]
        require(endpoint.denominator == 1, 'same-source integral block endpoint')
        endpoints.append(endpoint)
    value = sum((F(q[i])*F(2)**(d['ell']*i+ts[r-i])
                 * F(d['a'])**(-d['odd']*i-os[r-i])*endpoints[r-i]
                 for i in range(p+1)), F(0))
    require(value == local_source*qa+pa, 'exact finite endpoint form')
    denominator = lcm(qa.denominator, pa.denominator)
    A, B = int(qa*denominator), int(pa*denominator)
    content = gcd(A, B)
    if not content:
        return dict(A=0, B=0, precision=None, cone=cone, nv=nv)
    precision = valuation(denominator) + min(
        valuation(q[i])+d['ell']*i+ts[r-i] for i in range(p+1) if q[i])
    A, B = A//content, B//content
    precision -= valuation(content)
    value = A*local_source+B
    require(value == 0 or valuation(value) >= precision,
            'primitive finite form divisibility')
    if source is not None and source >= 1 and d['b'] == 1:
        require(not (cone or nv) or value != 0, 'actual positive-source nonvanishing')
        require(value == 0 or F(2)**precision <= source*(abs(A)+abs(B)),
                'fixed positive-source height cap')
    return dict(A=A, B=B, precision=precision, cone=cone, nv=nv)


def pullback(rec, prefix, a=3, b=1):
    if not prefix:
        return dict(rec)
    A0, B0, modulus = affine(prefix, a, b)
    A = rec['A']*A0
    B = rec['A']*B0+rec['B']*modulus
    content = gcd(A, B)
    require(content > 0, 'nonzero original-source pair')
    return dict(A=A//content, B=B//content,
                precision=rec['precision']+len(prefix)-valuation(content),
                cone=rec['cone'], nv=rec['nv'])


def common_image(basis, d, p, r, prefix=()):
    pairs = [evaluations(q, d, p) for q in basis]
    denominator = lcm(*(x.denominator for pair in pairs for x in pair))
    pairs = [(int(x*denominator), int(y*denominator)) for x, y in pairs]
    precision = valuation(denominator) + min(
        valuation(q[i])+d['ell']*i+d['ts'][r-i]
        for q in basis for i in range(p+1) if q[i])
    A0, B0, modulus = affine(prefix, d['a'], d['b'])
    pairs = [(A*A0, A*B0+B*modulus) for A, B in pairs]
    precision += len(prefix)
    content = gcd(*(x for pair in pairs for x in pair))
    require(content > 0, 'nonzero common original-source image')
    return [(x//content, y//content) for x, y in pairs], precision-valuation(content)
