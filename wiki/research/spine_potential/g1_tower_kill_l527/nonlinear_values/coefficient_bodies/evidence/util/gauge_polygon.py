"""Full quotient unit ball and exact shortest allowed vectors in its lattice."""

from .constrained_gauge import c, b, lin, env, Q, flint, OUT
from itertools import combinations
import math, json, time


def cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


def sub(u, v):
    return (u[0] - v[0], u[1] - v[1])


def hull(points):
    points = sorted(set(points))
    lo = []
    hi = []
    for x in points:
        while len(lo) >= 2 and cross(sub(lo[-1], lo[-2]), sub(x, lo[-1])) <= 0:
            lo.pop()
        lo.append(x)
    for x in reversed(points):
        while len(hi) >= 2 and cross(sub(hi[-1], hi[-2]), sub(x, hi[-1])) <= 0:
            hi.pop()
        hi.append(x)
    return lo[:-1] + hi[:-1]


def body(f, L, M):
    K = lin.kernel(f, L, M, 3)
    r = K.nrows()
    if not 2 <= r <= 4:
        raise AssertionError('Exact obligation failed: 2 <= r <= 4')
    V = []
    Y = []
    for row in K.tolist():
        row = list(map(int, row))
        a1 = c.sparse(row[: L + 1])
        a2 = c.sparse(row[L + 1 :])
        C = lin.quotient(a2, L, 3)
        V.append(row[: L + 1] + [C.get(i, 0) for i in range(L)])
        total = c.add(
            c.multiply(a1, f, M + 1), c.multiply(a2, c.multiply(f, f, M + 1), M + 1)
        )
        Y.append((c.evaluate(a1, L), c.evaluate(total, L)))
    n = len(V[0])
    w = [2**i * 3 ** (L - i) for i in range(L + 1)] + [
        2**i * 3 ** (L - i) for i in range(L)
    ]
    points = set()
    directions = set()
    for zeros in combinations(range(n), r - 1):
        A = [[V[j][i] for j in range(r)] for i in zeros]
        ray = [
            (-1) ** j
            * int(
                flint.fmpz_mat(
                    [[row[k] for k in range(r) if k != j] for row in A]
                ).det()
            )
            for j in range(r)
        ]
        g = math.gcd(*ray)
        if not g:
            continue
        ray = tuple((v // g for v in ray))
        if ray in directions:
            continue
        directions.add(ray)
        z = tuple((sum((ray[k] * Y[k][i] for k in range(r))) for i in range(2)))
        cost = sum(
            (abs(sum((ray[k] * V[k][i] for k in range(r)))) * w[i] for i in range(n))
        )
        if not cost > 0:
            raise AssertionError('Exact obligation failed: cost > 0')
        point = tuple((Q(v, cost) for v in z))
        points.add(point)
        points.add(tuple((-v for v in point)))
    H = hull(points)
    facets = []
    for x, y in zip(H, H[1:] + H[:1]):
        a = y[1] - x[1]
        bb = x[0] - y[0]
        d = a * x[0] + bb * x[1]
        if not d > 0:
            raise AssertionError('Exact obligation failed: d > 0')
        facets.append((a / d, bb / d))

    def norm(z):
        return max((a * z[0] + bb * z[1] for a, bb in facets))

    for v in H:
        if not norm(v) == 1:
            raise AssertionError('Exact obligation failed: norm(v) == 1')
    return (H, facets, norm, len(directions))


def reduce_basis(r, nu, norm):
    u = (1, -r)
    v = (0, 1 << nu)
    steps = 0
    if norm(u) > norm(v):
        u, v = (v, u)
    while True:

        def value(k):
            return norm((v[0] - k * u[0], v[1] - k * u[1]))

        def diff(k):
            return value(k + 1) - value(k)

        lo = -1
        hi = 1
        while diff(lo) > 0:
            lo *= 2
        while diff(hi) < 0:
            hi *= 2
        while lo < hi:
            mid = (lo + hi) // 2
            if diff(mid) >= 0:
                hi = mid
            else:
                lo = mid + 1
        kk = lo
        vv = (v[0] - kk * u[0], v[1] - kk * u[1])
        if norm(vv) >= norm(v) and norm(v) >= norm(u):
            break
        v = vv
        if norm(v) < norm(u):
            u, v = (v, u)
        else:
            break
        steps += 1
        if not steps < 1000:
            raise AssertionError('Exact obligation failed: steps < 1000')
    if not abs(cross(u, v)) == 1 << nu:
        raise AssertionError('Exact obligation failed: abs(cross(u, v)) == 1 << nu')
    return (u, v, steps)


def root_barrier(r, nu, norm):
    best = None
    witness = None
    for k in range(nu + 1):
        modulus = 1 << nu - k
        first = r % modulus or modulus

        def value(j):
            return norm((1, -first - modulus * j))

        def diff(j):
            return value(j + 1) - value(j)

        if diff(0) >= 0:
            j = 0
        else:
            lo = 0
            hi = 1
            while diff(hi) < 0:
                hi *= 2
            while lo < hi:
                mid = (lo + hi) // 2
                if diff(mid) >= 0:
                    hi = mid
                else:
                    lo = mid + 1
            j = lo
        n = first + modulus * j
        val = (1 << k) * value(j)
        if best is None or val < best:
            best = val
            witness = (1 << k, -(1 << k) * n)
    if not (witness is not None and (not env.permitted(*witness))):
        raise AssertionError(
            'Exact obligation failed: witness is not None and (not env.permitted(*witness))'
        )
    if not (witness[0] * r + witness[1]) % (1 << nu) == 0:
        raise AssertionError(
            'Exact obligation failed: (witness[0] * r + witness[1]) % (1 << nu) == 0'
        )
    return (best, witness)


def run(f, L, M, label):
    H, facets, norm, raycount = body(f, L, M)
    K = b.full_kernel(f, L, M)
    basis, _ = b.evaluate_kernel(K, f, L, M)
    sat = c.odd_saturation(basis)
    g = math.gcd(*(v for row in sat for v in row))
    sat = [[v // g for v in row] for row in sat]
    if not (sat[0][0] == 1 and sat[1][0] == 0):
        raise AssertionError(
            'Exact obligation failed: sat[0][0] == 1 and sat[1][0] == 0'
        )
    nu = c.v2(sat[1][1])
    r = -sat[0][1] % (1 << nu)
    precision = 1200
    alpha = c.alpha_mod(f, precision)
    common_order = min((c.v2((aa * alpha + bb) % (1 << precision)) for aa, bb in sat))
    _, pair = env.rootfree_min(r, nu)
    u, v, steps = reduce_basis(r, nu, norm)
    candidates = [pair, u, v, sub(u, v), (u[0] + v[0], u[1] + v[1]), (0, 1 << nu)]
    bestpair = min((z for z in candidates if env.permitted(*z)), key=norm)
    B = norm(bestpair)
    det = 1 << nu
    jb = int(B * max((abs(cross(x, v)) for x in H)) / det)
    kb = int(B * max((abs(cross(u, x)) for x in H)) / det)
    total = (2 * jb + 1) * (2 * kb + 1)
    rec = {
        'label': label,
        'L': L,
        'M': M,
        'lattice_index_v2': nu,
        'common_order': common_order,
        'body_vertices': len(H),
        'coefficient_rays': raycount,
        'basis_reductions': steps,
        'enumeration_box': [jb, kb],
        'candidate_count': total,
    }
    if total > 100000:
        rec['status'] = 'enumeration bound too large'
        return rec
    best = B
    for j in range(-jb, jb + 1):
        for k in range(-kb, kb + 1):
            z = (j * u[0] + k * v[0], j * u[1] + k * v[1])
            if env.permitted(*z):
                val = norm(z)
                if val < best:
                    best = val
                    bestpair = z
    odd = c.odd_part(math.gcd(*bestpair))
    if not odd == 1:
        raise AssertionError('Exact obligation failed: odd == 1')
    gain = Q(1 << common_order) / best
    old = Q(1 << common_order) / norm(pair)
    oldval = (pair[0] * alpha + pair[1]) % (1 << precision)
    newval = (bestpair[0] * alpha + bestpair[1]) % (1 << precision)
    if not (oldval and newval):
        raise AssertionError('Exact obligation failed: oldval and newval')
    oldactual = Q(1 << c.v2(oldval)) / norm(pair)
    newactual = Q(1 << c.v2(newval)) / best
    rec.update(
        {
            'status': 'exact minimum',
            'old_direction': pair,
            'best_direction': bestpair,
            'old_W': str(norm(pair)),
            'best_W': str(best),
            'old_gain_bits': math.log2(old),
            'best_gain_bits': math.log2(gain),
            'old_actual_order': c.v2(oldval),
            'best_actual_order': c.v2(newval),
            'old_actual_gain_bits': math.log2(oldactual),
            'best_actual_gain_bits': math.log2(newactual),
            'improvement': str(gain / old),
            'body': [[str(a), str(bb)] for a, bb in H],
            'facets': [[str(a), str(bb)] for a, bb in facets],
        }
    )
    from . import constrained_gauge as cg

    raw = cg.case(f, L, M, label)
    if not Q(raw['W']) == norm(pair):
        raise AssertionError("Exact obligation failed: Q(raw['W']) == norm(pair)")
    bestlift = cg.case(f, L, M, label + ': norm optimum', direction=bestpair)
    if not Q(bestlift['W']) == best:
        raise AssertionError("Exact obligation failed: Q(bestlift['W']) == best")
    rec['best_lift'] = bestlift['witness']
    rec['best_primitive_pair'] = bestlift['primitive_direction']
    rec['best_primitive_order'] = bestlift['primitive_order']
    area = sum((cross(x, y) for x, y in zip(H, H[1:] + H[:1]))) / 2
    if not area > 0:
        raise AssertionError('Exact obligation failed: area > 0')
    rec['area'] = str(area)
    rec['log2_area_times_order'] = math.log2(area) + common_order
    barrier, rootvec = root_barrier(r, nu, norm)
    bound_squared = Q(4 * (1 << nu), 1) / area
    rec['forbidden_norm'] = str(barrier)
    rec['forbidden_witness'] = rootvec
    rec['root_barrier_pass'] = barrier**2 > bound_squared
    rec['minkowski_lower_gain_bits'] = common_order - math.log2(bound_squared) / 2
    rec['root_barrier_gap_bits'] = math.log2(barrier) - math.log2(bound_squared) / 2
    print({k: v for k, v in rec.items() if k not in ['body', 'facets']}, flush=True)
    return rec


def probe():
    rows = []
    for family in ['tm', 'shallow']:
        f = c.word(1201, family)
        for L, M in [(6, 15), (10, 27), (20, 57)]:
            rows.append(run(f, L, M, family))
    (OUT / 'gauge_polygon.json').write_text(json.dumps(rows, indent=2) + '\n')
