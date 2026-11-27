"""Exact balanced native-modular quotient with both original images free."""

from fractions import Fraction as F
import math
from flint import fmpz_mat
from .checks import require
from .window_relations import realized
from .contact_lattice import contact, evaluate, combine, bill
from .paid_quotient import one


def solve(word, s, d, verify_rectangle=False):
    p, q, c = 243, 128, 115
    chart = (115, 251, 36)
    ys = realized(p, q, word, chart)
    N = (36 * ys[0] - 251) // 115
    baseline = one(p, q, c, word, ys, d, s, chart, 'native_mod5_guard_control')
    pairs = contact(word[s : s + 2 * d], d)
    imgs = [evaluate(r, p, q, c, d) for r in pairs]
    quot = [(aa * ys[s] + bb) // q ** (2 * d) for aa, bb in imgs]
    (a0, _b0), (a1, _b1) = imgs
    k0, k1 = quot
    det = a0 * k1 - a1 * k0
    rational = [
        [F(k1 * x - k0 * z, det * 115 * p**s) for x, z in zip(*pairs)],
        [F(-a1 * x + a0 * z, det * 9) for x, z in zip(*pairs)],
    ]
    D = math.lcm(*(x.denominator for r in rational for x in r))
    integers = [[int(D * x) for x in row] for row in rational]
    weights = [p * ys[s] * p ** (d - i) * q**i for i in range(d + 1)] + [
        c * p ** (d - i) * q**i for i in range(d + 1)
    ]
    weighted = fmpz_mat(
        [[r[j] * weights[j] for j in range(2 * d + 2)] for r in integers]
    )
    L, U = weighted.lll(transform=True)
    require(
        L == U * weighted and abs(int(U.det())) == 1, 'unimodular weighted reduction'
    )
    W = [[int(L[i, j]) for j in range(2 * d + 2)] for i in range(2)]
    B = [combine([int(U[i, j]) for j in range(2)], integers) for i in range(2)]
    D5 = 1
    while D % (5 * D5) == 0:
        D5 *= 5
    modulus = 2 * D5

    def images(x, z):
        return x * int(U[0, 0]) + z * int(U[1, 0]), x * int(U[0, 1]) + z * int(U[1, 1])

    def allowed(x, z):
        u, v = images(x, z)
        return (
            u % 2 == v % 2 == 1
            and v % 5 != 0
            and all((x * a + z * b) % D5 == 0 for a, b in zip(*B))
        )

    require(D5 >= 5, 'guard modulus retained')
    allowed_x = {
        z: [x for x in range(modulus) if allowed(x, z)] for z in range(modulus)
    }
    require(any(allowed_x.values()), 'nonempty guarded coset')

    def price(x, z):
        return sum(abs(x * a + z * b) for a, b in zip(*W))

    candidates = []
    for z, xx in allowed_x.items():
        zz = z if z <= modulus // 2 else z - modulus
        for x in xx:
            x = x if x <= modulus // 2 else x - modulus
            candidates.append((price(x, zz), x, zz))
    best = min(candidates)
    bound = best[0]
    gramA = sum(x * x for x in W[0])
    gramB = sum(x * y for x, y in zip(*W))
    gramC = sum(x * x for x in W[1])
    gramDet = gramA * gramC - gramB**2
    require(gramDet > 0, 'positive Gram determinant')
    zmax = math.isqrt(bound * bound * gramA // gramDet)
    require(zmax < 100000, 'finite enumeration budget')
    checked = 0
    for z in range(-zmax, zmax + 1):
        residues = allowed_x[z % modulus]
        if not residues:
            continue
        breakpoints = [F(-z * b, a) for a, b in zip(*W) if a]
        for residue in residues:
            xx = set()
            for point in breakpoints:
                low = (point - residue) // modulus
                xx.add(residue + modulus * low)
                xx.add(residue + modulus * (low + 1))
            for x in xx:
                require(allowed(x, z), 'congruence neighbor')
                item = (price(x, z), x, z)
                best = min(best, item)
                checked += 1
    raw_price, x, z = best
    rectangle = None
    if verify_rectangle:
        xmax = math.isqrt(bound * bound * gramC // gramDet)
        require((2 * xmax + 1) * (2 * zmax + 1) < 2000000, 'direct rectangle budget')
        direct = min(
            (price(xx, zz), xx, zz)
            for xx in range(-xmax, xmax + 1)
            for zz in range(-zmax, zmax + 1)
            if allowed(xx, zz)
        )
        require(direct == best, 'independent exhaustive rectangle optimum')
        rectangle = {
            'xmax': xmax,
            'zmax': zmax,
            'box_points': (2 * xmax + 1) * (2 * zmax + 1),
        }
    u, v = images(x, z)
    require(math.gcd(u, v) == 1, 'primitive minimizing image')
    row_num = combine((x, z), B)
    clearing = math.lcm(*(F(vv, D).denominator for vv in row_num))
    row = [int(F(vv, D) * clearing) for vv in row_num]
    alpha, eta = evaluate(row, p, q, c, d)
    bank = q**s * ys[s] - p**s * ys[0]
    ao = 115 * p**s * alpha
    bo = alpha * (p**s * 251 + 36 * bank) + eta * 36 * q**s
    content = math.gcd(ao, bo)
    K = 7 * (s + 2 * d) + 2
    require(clearing == content and clearing % 5 != 0, 'complete affine refund')
    require(
        (ao // content, bo // content) == (u, 2**K * v - N * u),
        'complete original pair',
    )
    require(sum(row[: d + 1]) % 5 != 0, 'integral native mass guard')
    paid = F(36 * q**s * raw_price, D)
    require(
        paid == F(36 * q**s * bill(row, p, q, c, ys[s], d), content),
        'complete polynomial price',
    )
    baseline_paid = F(baseline['paid_lift_bill'])
    require(paid >= baseline_paid, 'guard restricts full odd coset')
    answer = {
        'N': str(N),
        'y0': str(ys[0]),
        'word': ''.join(map(str, word)),
        's': s,
        'd': d,
        'K': K,
        'baseline': baseline,
        'guarded': {
            'u': str(u),
            'v': str(v),
            'primitive_polynomial': row,
            'affine_content': str(content),
            'paid': str(paid),
            'modulus': modulus,
            'enumeration_bound': zmax,
            'checked': checked,
            'rectangle_check': rectangle,
        },
        'guarded_to_baseline': str(paid / baseline_paid),
        'ratio_float': float(paid / baseline_paid),
    }
    return answer
