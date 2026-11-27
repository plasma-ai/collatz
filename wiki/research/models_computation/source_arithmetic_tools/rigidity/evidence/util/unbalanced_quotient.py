"""Exact unbalanced real quotient, localized fibers and full affine refunds.

Every LP basis and every integer image in a certified quadratic bound is
checked. Infima and their attainment are recorded separately.
"""

from fractions import Fraction as F
from itertools import combinations
import math
from flint import fmpz_mat
from sympy import Matrix, Rational
from .checks import require
from .window_relations import realized


def frac(x):
    return F(int(x.p), int(x.q))


def frac_matrix(mat):
    return [[frac(x) for x in mat.row(i)] for i in range(mat.rows)]


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def lincomb(x, basis):
    return [sum(t * row[j] for t, row in zip(x, basis)) for j in range(len(basis[0]))]


def nearest(x):
    return (2 * x.numerator + x.denominator) // (2 * x.denominator)


def gauss(gram):
    basis = [[1, 0], [0, 1]]

    def inner(x, y):
        return sum(x[i] * y[j] * gram[i][j] for i in range(2) for j in range(2))

    for _ in range(1000):
        a, b = inner(basis[0], basis[0]), inner(basis[0], basis[1])
        mult = nearest(b / a)
        basis[1] = [y - mult * x for x, y in zip(*basis)]
        c = inner(basis[1], basis[1])
        if c < a:
            basis.reverse()
            continue
        require(abs(2 * inner(basis[0], basis[1])) <= a, 'Gauss reduced cross term')
        require(
            abs(basis[0][0] * basis[1][1] - basis[0][1] * basis[1][0]) == 1,
            'unimodular image coordinates',
        )
        return basis, [[inner(x, y) for y in basis] for x in basis]
    raise RuntimeError('Gauss reduction termination budget')


def primary(x, primes):
    out = 1
    for prime in primes:
        while x % prime == 0:
            out *= prime
            x //= prime
    return out


def setup(word, k, first, last, p=243, q=128, chart=(115, 251, 36)):
    ys = realized(p, q, word, chart)
    a, b, h = chart
    N = (h * ys[0] - b) // a
    h2 = h & -h
    ho = h // h2
    rr = list(range(first, last + 1))
    n = len(rr)
    require(last + k <= len(word), 'all endpoints retained')
    H = fmpz_mat([[word[r + i] for i in range(k)] for r in rr])
    E, U = H.hnf(transform=True)
    require(E == U * H and abs(int(U.det())) == 1, 'saturated window kernel')
    B = [
        [int(U[i, j]) for j in range(n)]
        for i in range(n)
        if all(E[i, j] == 0 for j in range(k))
    ]
    require(len(B) == n - k, 'full window rank')
    slope = [a * p**r * q ** (last - r) for r in rr]
    value = [F(ho * ys[r], q**k) for r in rr]
    images = [[dot(row, slope), dot(row, value)] for row in B]
    require(
        all(x.denominator == 1 for row in images for x in map(F, row)),
        'integral image of integral kernel',
    )
    images = [[int(x) for x in row] for row in images]
    J, T = fmpz_mat(images).hnf(transform=True)
    require(
        J == T * fmpz_mat(images) and abs(int(T.det())) == 1, 'image lattice and lifts'
    )
    nonzero = [i for i in range(len(B)) if any(J[i, j] for j in range(2))]
    require(len(nonzero) == 2, 'rank-two original image')
    jb = [[int(J[i, j]) for j in range(2)] for i in nonzero]
    jl = [lincomb([int(T[i, j]) for j in range(len(B))], B) for i in nonzero]
    ji = frac_matrix(Matrix(jb).inv())
    locmod = math.lcm(*(primary(x.denominator, (2, 5)) for row in ji for x in row))
    # A rational quadratic lower norm for the exact weighted l1 quotient.
    gram = Matrix(B) * Matrix.diag(*(ys[r] ** 2 for r in rr)) * Matrix(B).T
    qgram = (Matrix(images).T * gram.inv() * Matrix(images)).inv()
    imagebasis, reduced = gauss(frac_matrix(qgram))
    constraints = Matrix(
        [[word[r + i] for r in rr] for i in range(k)]
        + [slope, [Rational(x.numerator, x.denominator) for x in value]]
    )
    require(constraints.rank() == k + 2, 'full constrained LP rank')
    # Every LP has a basic optimum with at most k+2 nonzero coefficients.
    lifts = []
    for support in combinations(range(n), k + 2):
        square = constraints[:, list(support)]
        if square.det() == 0:
            continue
        inverse = square.inv()[:, -2:]
        rows = [[F(0), F(0)] for _ in rr]
        for i, r in enumerate(support):
            rows[r] = [frac(inverse[i, j]) for j in range(2)]
        lifts.append(rows)
    require(lifts, 'some LP basic lift')

    def lift_price(u, v):
        candidates = []
        for rows in lifts:
            lam = [row[0] * u + row[1] * v for row in rows]
            candidates.append((sum(abs(x) * ys[r] for r, x in zip(rr, lam)), lam))
        return min(candidates)

    def allowed(u, v, guard):
        if not u % 2 or not v % 2 or guard and not v % 5:
            return False
        coeff = [u * ji[0][j] + v * ji[1][j] for j in range(2)]
        primes = (2, 5) if guard else (2,)
        return all(all(x.denominator % ell for ell in primes) for x in coeff)

    def feasible_lift(u, v):
        coeff = [u * ji[0][j] + v * ji[1][j] for j in range(2)]
        lam = lincomb(coeff, jl)
        require(
            dot(lam, slope) == u and dot(lam, value) == v, 'localized HNF lift images'
        )
        return lam

    return locals()


def solve(word, k, first, last, guard=True, rectangle_limit=300000):
    data = setup(word, k, first, last)
    image_index = abs(int(Matrix(data['jb']).det()))
    require(
        image_index % 2, 'the computed image set also covers arbitrary clearing at 2'
    )
    rr, ys = data['rr'], data['ys']
    basis = data['imagebasis']
    allowed = data['allowed']
    lp = data['lift_price']
    modulus = math.lcm(2, data['locmod'], 5 if guard else 1)
    require(modulus <= 1000, 'local congruence budget')

    def image(x, z):
        return lincomb((x, z), basis)

    seeds = []
    for x in range(-modulus // 2, modulus // 2 + 1):
        for z in range(-modulus // 2, modulus // 2 + 1):
            u, v = image(x, z)
            if allowed(u, v, guard):
                seeds.append((lp(u, v)[0], x, z))
    require(seeds, 'nonempty local admissible image')
    best = min(seeds)
    bound = best[0]
    aa, bb = data['reduced'][0]
    cc = data['reduced'][1][1]
    det = aa * cc - bb * bb

    def floor_sqrt(x):
        return math.isqrt(x.numerator // x.denominator)

    xmax = floor_sqrt(bound * bound * cc / det)
    zmax = floor_sqrt(bound * bound * aa / det)
    total = (2 * xmax + 1) * (2 * zmax + 1)
    require(total <= rectangle_limit, 'exact image rectangle budget')
    count = 0
    priced_images = []
    for x in range(-xmax, xmax + 1):
        for z in range(-zmax, zmax + 1):
            if aa * x * x + 2 * bb * x * z + cc * z * z > best[0] ** 2:
                continue
            u, v = image(x, z)
            if not allowed(u, v, guard):
                continue
            cost, _ = lp(u, v)
            priced_images.append((cost, u, v))
            best = min(best, (cost, x, z))
            count += 1
    price, x, z = best
    u, v = image(x, z)
    price, lam = lp(u, v)
    tied_images = [[uu, vv] for cost, uu, vv in priced_images if cost == price]
    only_sign_pair = all((uu, vv) in ((u, v), (-u, -v)) for uu, vv in tied_images)
    optimal_lifts = []
    for rows in data['lifts']:
        candidate = [row[0] * u + row[1] * v for row in rows]
        if (
            sum(abs(x) * ys[r] for x, r in zip(candidate, rr)) == price
            and candidate not in optimal_lifts
        ):
            optimal_lifts.append(candidate)
    unique = len(optimal_lifts) == 1
    require(math.gcd(u, v) == 1, 'primitive minimizing original image')
    D = math.lcm(*(v.denominator for v in lam))
    attained = all(D % ell for ell in ((2, 5) if guard else (2,)))
    vertex = list(lam)
    vertex_denominator = D
    vertex_locally_admissible = attained
    # Every minimum is at least the preserved nonzero original value.
    paid = 36 * 128**last * price
    K = 7 * (last + k) + 2
    require(paid >= 2**K * abs(v), 'exact primitive value floor')
    approximants = []
    zero_row = None
    if not attained and len(data['B']) == 3:
        null = data['constraints'].nullspace()
        require(len(null) == 1, 'one-dimensional zero-image fiber')
        raw = [frac(x) for x in null[0]]
        scale = math.lcm(*(x.denominator for x in raw))
        zero_row = [int(x * scale) for x in raw]
        content = math.gcd(*zero_row)
        zero_row = [x // content for x in zero_row]
        start = data['feasible_lift'](u, v)
        pivot = next(i for i, x in enumerate(zero_row) if x)
        target = (lam[pivot] - start[pivot]) / zero_row[pivot]
        require(
            [s + target * z for s, z in zip(start, zero_row)] == lam,
            'same exact image fiber',
        )
        parameters = [
            (ll[pivot] - start[pivot]) / zero_row[pivot] for ll in optimal_lifts
        ]
        low, high = min(parameters), max(parameters)
        if not unique:
            target = (low + high) / 2
        for exponent in (4, 8, 16, 24, 32):
            denominator = 11**exponent
            parameter = F(nearest(target * denominator), denominator)
            candidate = [s + parameter * z for s, z in zip(start, zero_row)]
            clearing = math.lcm(*(x.denominator for x in candidate))
            require(
                clearing % 2 and (not guard or clearing % 5), 'localized approximation'
            )
            row = [int(clearing * x) for x in candidate]
            ao = dot(row, data['slope'])
            val = 36 * 128**last * sum(x * ys[r] for x, r in zip(row, rr))
            bo = val - ao * data['N']
            require(math.gcd(ao, bo) == clearing, 'approximation full content refund')
            require(
                (ao // clearing, val // clearing) == (u, 2**K * v),
                'unchanged primitive image',
            )
            if guard:
                require(sum(row) % 5 != 0, 'approximation native guard')
            cost = 36 * 128**last * sum(abs(x) * ys[r] for x, r in zip(candidate, rr))
            require(cost >= paid, 'real optimum lower bound')
            if unique:
                require(cost > paid, 'unique excluded real optimum')
            if low < parameter < high:
                require(cost == paid, 'localized point inside optimal face')
                lam = candidate
                D = clearing
                attained = True
            approximants.append(
                {
                    'exponent': exponent,
                    'full_content': str(clearing),
                    'paid_over_infimum': str(cost / paid),
                    'relative_excess_float': float(cost / paid - 1),
                    'integer_row': row,
                }
            )
            if attained:
                break
    if attained:
        integral = [int(D * x) for x in lam]
        ao = dot(integral, data['slope'])
        value = 36 * 128**last * sum(x * ys[r] for x, r in zip(integral, rr))
        bo = value - ao * data['N']
        require(math.gcd(ao, bo) == D, 'full affine content equals minimal clearing')
        require(ao // D == u and value // D == 2**K * v, 'full original images')
        if guard:
            require(sum(integral) % 5 != 0, 'native mod-five useful row')
    else:
        integral = None
    # Full original-content refund permits even clearing: odd denominators
    # were automatic for a balanced normal order, not an extra original-
    # image requirement. Keep the conservative odd-clearing result separate.
    full_candidates = []
    for ll in optimal_lifts + ([lam] if attained else []):
        clear = math.lcm(*(x.denominator for x in ll))
        if not guard or clear % 5:
            full_candidates.append((clear, ll))
    full = None
    if full_candidates:
        clear, ll = min(full_candidates)
        window = [int(clear * x) for x in ll]
        ao = dot(window, data['slope'])
        val = 36 * 128**last * sum(x * ys[r] for x, r in zip(window, rr))
        bo = val - ao * data['N']
        require(math.gcd(ao, bo) == clear, 'entire affine refund including its 2-part')
        require(
            (ao // clear, val // clear) == (u, 2**K * v),
            'exact conductor after every refund',
        )
        if guard:
            require(sum(window) % 5 != 0, 'full-content native guard')
        aa = [0] * (last + 1)
        for r, x in zip(rr, window):
            aa[last - r] = x
        pp = [sum(aa[i] * word[j - i] for i in range(j + 1)) for j in range(last)]
        require(
            all(
                sum(aa[i] * word[j - i] for i in range(last + 1)) == 0
                for j in range(last, last + k)
            ),
            'unbalanced polynomial contact',
        )
        alpha = sum(aa[i] * 243 ** (last - i) * 128**i for i in range(last + 1))
        eta = 115 * sum(pp[i] * 243 ** (last - 1 - i) * 128**i for i in range(last))
        require(
            115 * alpha == ao and 251 * alpha + 36 * eta == bo,
            'full polynomial bank at the same original',
        )
        poly_raw = ys[0] * sum(
            abs(aa[i]) * 243 ** (last - i) * 128**i for i in range(last + 1)
        ) + 115 * sum(abs(pp[i]) * 243 ** (last - 1 - i) * 128**i for i in range(last))
        poly_paid = F(36 * poly_raw, clear)
        require(
            poly_paid <= paid <= F(ys[0] + 1, ys[0]) * poly_paid,
            'unbalanced polynomial/window price comparison',
        )
        full = {
            'clearing_and_affine_gcd': str(clear),
            'clearing_is_odd': bool(clear % 2),
            'integer_window': window,
            'A': aa,
            'P': pp,
            'paid_window': str(paid),
            'paid_polynomial': str(poly_paid),
            'original_A': str(u),
            'original_B': str(2**K * v - data['N'] * u),
            'primitive_value': str(2**K * v),
        }
    return {
        'N': str(data['N']),
        'y0': str(ys[0]),
        'word': ''.join(map(str, word)),
        'k': k,
        'first': first,
        'last': last,
        'K': K,
        'guard': guard,
        'kernel_rank': len(data['B']),
        'image_hnf': data['jb'],
        'image_index': str(image_index),
        'image_local_modulus': data['locmod'],
        'quotient_lp_bases': len(data['lifts']),
        'u': str(u),
        'v': str(v),
        'lambda': [str(x) for x in lam],
        'minimal_clearing': str(D),
        'LP_vertex': [str(x) for x in vertex],
        'LP_vertex_denominator': str(vertex_denominator),
        'LP_optimum_unique': unique,
        'minimizing_images': tied_images,
        'LP_basic_lift_locally_admissible': vertex_locally_admissible,
        'odd_clearing_infimum_attained': True
        if attained
        else False
        if unique and only_sign_pair
        else None,
        'infimum_attained': True
        if full
        else False
        if unique and only_sign_pair
        else None,
        'full_refund_optimum': full,
        'integer_row': integral,
        'paid_infimum': str(paid),
        'paid_ratio': str(paid / 2**K),
        'image_rectangle': [xmax, zmax, total],
        'image_candidates': count,
        'local_feasible_lift': [str(x) for x in data['feasible_lift'](u, v)],
        'zero_image_integer_row': zero_row,
        'admissible_approximants': approximants,
    }
