"""Full-conductor native contact quotients and certified odd-coset prices.

Exact first tests at unchanged ordinary originals. No asymptotic inference.
All arithmetic checks remain active under python -O.
"""
from fractions import Fraction as F
import math

from util.checks import require

from flint import fmpq, fmpq_mat, fmpz_mat

from util.modules import native
from util.lattices import normalize, saturated_kernel



def check(condition, message):
    require(message, condition)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def unit_hankel(states, d):
    rows = [sum((states[i+j+1] % 2) << j for j in range(d)) for i in range(d)]
    for j in range(d):
        pivot = next((i for i in range(j, d) if rows[i] >> j & 1), None)
        if pivot is None:
            return False
        rows[j], rows[pivot] = rows[pivot], rows[j]
        for i in range(d):
            if i != j and rows[i] >> j & 1:
                rows[i] ^= rows[j]
    return True


def poly_product(x, y):
    out = [F(0)] * (len(x)+len(y)-1)
    for i, a in enumerate(x):
        for j, b in enumerate(y):
            out[i+j] += a*b
    return out


def price(v, weights):
    return sum(abs(x)*w for x, w in zip(v, weights))


def exact_odd_minimum(Q0, Q1, weights):
    """LLL changes coordinates only; Gram bounds and breakpoints certify min."""
    D = math.lcm(*(x.denominator for row in [Q0, Q1] for x in row))
    B = fmpz_mat([[int(D*x)*w for x, w in zip(row, weights)] for row in [Q0, Q1]])
    L, U = B.lll(transform=True)
    check(U*B == L and abs(int(U.det())) == 1, 'unimodular LLL transform')
    R, S = [[int(L[i, j]) for j in range(L.ncols())] for i in range(2)]
    Ui = fmpq_mat(U).inv()
    parity = [int(Ui[0, j]+Ui[1, j]) % 2 for j in range(2)]
    candidates = [[0, -2, 2] if p == 0 else [-1, 1] for p in parity]
    objective = lambda s, t: sum(abs(s*r+t*z) for r, z in zip(R, S))
    best = min((objective(s, t), s, t) for s in candidates[0] for t in candidates[1])
    check(best[0] > 0, 'nonzero odd coset')
    rr, ss, rs = dot(R, R), dot(S, S), dot(R, S)
    gram = rr*ss-rs*rs
    check(gram > 0, 'independent norm rows')
    initial = best[0]
    tb = math.isqrt(initial**2*rr//gram)
    sb = math.isqrt(initial**2*ss//gram)
    trials = 0
    for t in range(-tb, tb+1):
        if t % 2 != parity[1]:
            continue
        near = set()
        for r, z in zip(R, S):
            if r:
                root = F(-t*z, r)
                s = 2*((root-parity[0])//2)+parity[0]
                near.update([s, s+2])
        for s in near:
            trials += 1
            best = min(best, (objective(s, t), s, t))
    # Independent finite rectangle: the two Gram projections exclude all
    # points outside this rectangle with objective <= initial.
    brute_checked = (2*sb+1)*(2*tb+1) <= 20000
    if brute_checked:
        brute = min((objective(s, t), s, t)
                    for s in range(-sb, sb+1) if s % 2 == parity[0]
                    for t in range(-tb, tb+1) if t % 2 == parity[1])
        check(best == brute, 'independent exhaustive Gram rectangle')
    N, s, t = best
    u = s*int(U[0, 0])+t*int(U[1, 0])
    v = s*int(U[0, 1])+t*int(U[1, 1])
    if v < 0:
        u, v = -u, -v
    check(u % 2 == 1 and v % 2 == 1 and math.gcd(u, v) == 1, 'primitive odd images')
    row = [u*x+v*y for x, y in zip(Q0, Q1)]
    check(price(row, weights) == F(N, D), 'norm transported exactly')
    return dict(u=u, v=v, norm=F(N, D), row=row, trials=trials,
                gram_bounds=[sb, tb], brute_checked=brute_checked,
                coordinates=[[int(U[i,j]) for j in range(2)] for i in range(2)])


def quotient(source, a, b, d, normalized):
    m = 2*d
    states, full, _ = native(source, a, b, m)
    yy, ff, _ = normalize(source, a, b, m)
    check(unit_hankel(states, d), 'declared unit parity order')
    z = yy if normalized else list(map(F, states))
    f = ff if normalized else list(map(F, full))
    matrix = [[f[k-j] for j in range(d+1)] for k in range(d+1, m)]
    matrix += [[F(2**j) for j in range(d+1)], [z[m-j] for j in range(d+1)]]
    C = fmpq_mat([[fmpq(x.numerator, x.denominator) for x in r] for r in matrix])
    inverse = C.inv()
    quotient_rows = []
    for image_column in [d-1, d]:
        A = [F(str(inverse[j, image_column])) for j in range(d+1)]
        product = poly_product(A, f)
        check(all(product[k] == 0 for k in range(d+1, m)), 'balanced contact')
        P = product[:d+1]
        row = A+P
        check(all(x.denominator % 2 for x in row), 'odd quotient denominator')
        alpha = sum(x*2**j for j, x in enumerate(A))
        actual = source*alpha+sum(x*2**j for j, x in enumerate(P))
        check((alpha, actual/F(2**m)) == ((1, 0) if image_column == d-1 else (0, 1)), 'quotient images')
        check(actual/F(2**m) == sum(A[j]*z[m-j] for j in range(d+1)), 'complete endpoint identity')
        quotient_rows.append(row)
    Q0, Q1 = quotient_rows
    weights = [source*2**j for j in range(d+1)]+[2**j for j in range(d+1)]
    result = exact_odd_minimum(Q0, Q1, weights)
    row, u, v, mu = result.pop('row'), result['u'], result['v'], result.pop('norm')
    clearing = math.lcm(*(x.denominator for x in row))
    integral = [int(clearing*x) for x in row]
    check(clearing % 2 and math.gcd(*integral) == 1, 'least odd clearing and primitive polynomial coefficients')
    alpha = sum(x*2**j for j, x in enumerate(integral[:d+1]))
    beta = sum(x*2**j for j, x in enumerate(integral[d+1:]))
    check(math.gcd(alpha, beta) == clearing, 'complete original affine content')
    check((alpha//clearing, beta//clearing) == (u, 2**m*v-source*u), 'unchanged original pair')
    check(source*alpha+beta == clearing*2**m*v, 'actual original value')
    check(mu >= source*abs(u)+abs(2**m*v-source*u) >= 2**m, 'paid original floor')
    # Full integer saturation cross-check, independent of rational interpolation.
    saturation = None
    if d <= 8:
        contact = []
        for k in range(m):
            r = [f[k-j] if k >= j else F(0) for j in range(d+1)]
            r += [F(-int(k == j)) for j in range(d+1)]
            D = math.lcm(*(x.denominator for x in r))
            contact.append([int(D*x) for x in r])
        K = saturated_kernel(contact, 2*d+2)
        check(len(K) == 2, 'saturated contact rank two')
        images = []
        for r in K:
            al = sum(r[j]*2**j for j in range(d+1))
            val = source*al+sum(r[d+1+j]*2**j for j in range(d+1))
            check(val % (2**m) == 0, 'integral saturated image')
            images.append([al, val//(2**m)])
        determinant = int(fmpz_mat(images).det())
        check(determinant % 2, 'odd image determinant')
        pp = poly_product(K[0][:d+1], K[1][d+1:])
        qq = poly_product(K[1][:d+1], K[0][d+1:])
        check([x-y for x,y in zip(pp,qq)] == [F(0)]*m+[F(determinant)], 'full contact determinant')
        saturation = dict(basis=K, images=images, determinant=str(determinant))
    return dict(source=source, map=[a,b], d=d, m=m, normalized=normalized,
                **result, mu=str(mu), excess=math.log2(mu.numerator)-math.log2(mu.denominator)-m,
                clearing=str(clearing), original_pair=[str(u),str(2**m*v-source*u)],
                original_content=str(clearing), primitive_precision=m,
                quotient_basis=[[str(x) for x in r] for r in quotient_rows],
                primitive_polynomials=[integral[:d+1],integral[d+1:]], saturation=saturation)
