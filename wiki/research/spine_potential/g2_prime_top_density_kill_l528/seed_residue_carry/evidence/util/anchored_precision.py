"""Paid varying-value lifts and anchored binary tests on original banks.

Exploratory exact arithmetic. No global price optimality is asserted.
"""

from .checks import require as need
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, floor, ceil, isqrt, lcm
from flint import fmpz_mat
from .selected_pairs import setup, dot, egcd
from .return_structure import orbit, complete_phi, v2
from .paid_support import affine, kernel
from .words import stage, orbit_tape
from .selected_norm import selected_norm


def image(Phi, q):
    return [dot(r, q) for r in Phi]


def price(rho, q):
    return dot(rho, list(map(abs, q)))


def integer_rows(rows):
    result = []
    for row in rows:
        den = lcm(*(F(x).denominator for x in row))
        result.append([int(F(x) * den) for x in row])
    return result


def record(n, context, q):
    R, E, rho, Phi, K, pT, beta = context
    need(all((dot(r, q) == 0 for r in R)), 'all((dot(r, q) == 0 for r in R))')
    A, B = image(Phi, q)
    value = A * n + B
    need(value, 'value')
    g = gcd(A, B)
    a, b = (A // g, B // g)
    precision = v2(a * n + b)
    Q = F(2**precision, abs(a) + abs(b))
    need(Q <= max(1, abs(n)), 'Q <= max(1, abs(n))')
    need(
        price(rho, q) >= abs(dot(E, q)) / beta, 'price(rho, q) >= abs(dot(E, q)) / beta'
    )
    selected = F(dot(E, q))
    return dict(
        q=q,
        price=price(rho, q),
        content=g,
        primitive=[a, b],
        precision=precision,
        quality=str(Q),
        selected=int(selected) if selected.denominator == 1 else str(selected),
        coefficient_gcd=gcd(*q),
    )


def universal(n, T, S, a=3, b=1):
    context = setup(n, T, S, a, b)
    if context is None:
        return dict(status='no bank')
    R, E, rho, Phi, K, pT, beta = context
    pairs = []
    for u, v in combinations(K, 2):
        au, bu = image(Phi, u)
        av, bv = image(Phi, v)
        det = au * bv - av * bu
        if det:
            size = price(rho, [bv * x - bu * y for x, y in zip(u, v)])
            pairs.append((F(size, abs(det)), u, v, (au, bu, av, bv, det)))
    if not pairs:
        return dict(status='image rank below two')
    _, u, v, (au, bu, av, bv, det) = min(pairs, key=lambda p: p[0])
    N = abs(n)
    need(N, 'N')
    L = T + S + 2
    need(det % (2**L * pT) == 0, 'det % (2 ** L * pT) == 0')
    rows = []
    for m in (0, 4, 8, 16, 32, 64):
        A = (1 if n > 0 else -1) * ((2**m - 1) // N)
        B = 2**m - n * A
        need(1 <= B <= N and n * A + B == 2**m, '1 <= B <= N and n * A + B == 2 ** m')
        q = [(bv * A - av * B) * x + (-bu * A + au * B) * y for x, y in zip(u, v)]
        need(image(Phi, q) == [det * A, det * B], 'image(Phi, q) == [det * A, det * B]')
        coefficient_content = gcd(*q)
        q = [x // coefficient_content for x in q]
        w = record(n, context, q)
        expected = F(N * 2**m, 2**m + (N - 1) * B)
        need(F(w['quality']) == expected, "F(w['quality']) == expected")
        need(w['coefficient_gcd'] == 1, "w['coefficient_gcd'] == 1")
        rows.append(
            dict(
                m=m,
                unscaled_target=[A, B],
                removed_coefficient_content=coefficient_content,
                **w,
            )
        )
    return dict(
        status='constructed', n=n, T=T, S=S, a=a, b=b, determinant=det, rows=rows
    )


def bezout_list(values):
    coeff = [0] * len(values)
    d = 0
    for i, v in enumerate(values):
        nd, s, t = egcd(d, v)
        coeff = [s * c for c in coeff]
        coeff[i] += t
        d = nd
    need(
        sum((c * v for c, v in zip(coeff, values))) == d,
        'sum((c * v for c, v in zip(coeff, values))) == d',
    )
    return (d, coeff)


def image_reducer(R, Phi, rho):
    """A complete fixed-image, fixed-anchor kernel, with exact lattice reduction.

    Babai and coordinate descent supply witnesses only, not global minima.
    """
    N = len(rho)
    K = kernel(integer_rows(R + [[1] + [0] * (N - 1)] + Phi))
    if not K:
        return lambda q: list(q)
    W = fmpz_mat([[w * x for w, x in zip(rho, k)] for k in K])
    red, U = W.lll(transform=True)
    need(
        red == U * W and abs(int(U.det())) == 1,
        'red == U * W and abs(int(U.det())) == 1',
    )
    K = [
        [sum((int(U[i, j]) * K[j][k] for j in range(len(K)))) for k in range(N)]
        for i in range(len(K))
    ]
    stars = []
    norms = []
    for k in K:
        v = [F(w * x) for w, x in zip(rho, k)]
        for st, no in zip(stars, norms):
            t = dot(v, st) / no
            v = [x - t * y for x, y in zip(v, st)]
        stars.append(v)
        norms.append(dot(v, v))

    def reduce(q):
        original = list(q)
        for k, st, no in reversed(list(zip(K, stars, norms))):
            t = round(dot([w * x for w, x in zip(rho, q)], st) / no)
            q = [x - t * y for x, y in zip(q, k)]
        for unused in range(30):
            changed = False
            for k in K:
                cand = {0}
                for x, y in zip(q, k):
                    if y:
                        cand.update((floor(F(-x, y)), ceil(F(-x, y))))
                qq = min(
                    ([x + t * y for x, y in zip(q, k)] for t in cand),
                    key=lambda v: price(rho, v),
                )
                if price(rho, qq) < price(rho, q):
                    q = qq
                    changed = True
            if not changed:
                break
        need(
            q[0] == original[0] and image(Phi, q) == image(Phi, original),
            'q[0] == original[0] and image(Phi, q) == image(Phi, original)',
        )
        need(
            all((dot(r, q) == dot(r, original) for r in R)),
            'all((dot(r, q) == dot(r, original) for r in R))',
        )
        return q if price(rho, q) <= price(rho, original) else original

    return reduce


def solve_rational(matrix, rhs):
    N = len(rhs)
    rows = [[F(x) for x in r] + [F(y)] for r, y in zip(matrix, rhs)]
    for j in range(N):
        k = next((k for k in range(j, N) if rows[k][j]), None)
        if k is None:
            return None
        rows[j], rows[k] = (rows[k], rows[j])
        pivot = rows[j][j]
        rows[j] = [x / pivot for x in rows[j]]
        for k in range(N):
            if k == j:
                continue
            v = rows[k][j]
            if v:
                rows[k] = [x - v * y for x, y in zip(rows[k], rows[j])]
    return [r[-1] for r in rows]


def tangent_norm(n, T, S, context):
    """Exact primal/dual norm with leading anchor coefficient zero."""
    R, E, rho, Phi, K, pT, beta = context
    C = R + [[F(x, pT) for x in row] for row in Phi]
    target = [0, 0, F(2 ** (T + S + 2), n), 0]
    for cols in combinations(range(1, S + 1), 4):
        mat = [[r[j] for j in cols] for r in C]
        q = solve_rational(mat, target)
        if q is None:
            continue
        signs = [(-1, 1) if x == 0 else (1,) if x > 0 else (-1,) for x in q]
        for sig in product(*signs):
            dual = solve_rational(
                list(zip(*mat)), [rho[j] * s for j, s in zip(cols, sig)]
            )
            if not all(
                (
                    abs(sum((dual[i] * C[i][j] for i in range(4)))) <= rho[j]
                    for j in range(1, S + 1)
                )
            ):
                continue
            primal = [F(0)] * (S + 1)
            for j, x in zip(cols, q):
                primal[j] = x
            norm = price(rho, primal)
            need(
                dot(dual, target) == norm
                and all((dot(row, primal) == v for row, v in zip(C, target))),
                'dot(dual, target) == norm and all((dot(row, primal) == v for row, v in zip(C, target)))',
            )
            need(
                primal[0] == 0 and norm >= pT / beta,
                'primal[0] == 0 and norm >= pT / beta',
            )
            return (norm, primal, dual, C)
    raise ValueError('No matching tangent norm certificate')


def local_deposit_bound(n, T, S, a, b, context, tape):
    R, E, rho, Phi, K, pT, beta = context
    p = 1
    deposit = 0
    for t, bit in enumerate(tape[:T]):
        p *= a**bit
        deposit = a**bit * deposit + b * (1 - bit) * 2**t
    need(p == pT, 'p == pT')
    U = b * pT + deposit
    lp = 1
    ld = 0
    deposits = []
    for j, bit in enumerate(tape[T : T + S + 2]):
        lp *= a**bit
        ld = a**bit * ld + b * (1 - bit) * 2**j
        if j >= 1:
            col = j - 1
            need(
                Phi[0][col] == rho[col] * (a - 2) * pT * lp,
                'Phi[0][col] == rho[col] * (a - 2) * pT * lp',
            )
            need(
                Phi[1][col] == rho[col] * (U * lp + 2**T * ld),
                'Phi[1][col] == rho[col] * (U * lp + 2 ** T * ld)',
            )
            deposits.append(abs(ld))
    Dmax = max(deposits)
    need(Dmax, 'Dmax')
    lower = F(abs(U) * 2 ** (S + 2), abs(n * (a - 2)) * Dmax)
    return dict(prefix_intercept=U, maximum_local_deposit=Dmax, lower=str(lower))


def anchored(n, T, S, a=3, b=1, context=None, tape=None, r_values=None):
    context = setup(n, T, S, a, b) if context is None else context
    if context is None:
        return dict(status='no bank')
    R, E, rho, Phi, K, pT, beta = context
    reduce = image_reducer(R, Phi, rho)
    reduce_selected = image_reducer(R, [E], rho)
    matrix = [r + [0] for r in R] + [[1] + [0] * S + [0], E + [-pT]]
    equations = integer_rows([row + [rhs] for row, rhs in zip(matrix, [0, 0, 1, 0])])
    ans = affine([row[:-1] for row in equations], [row[-1] for row in equations])
    base = dict(n=n, T=T, S=S, a=a, b=b, prefix_power=pT)
    if ans is None:
        return dict(**base, status='native-content anchor infeasible')
    part, ker = ans
    d, coeff = bezout_list([k[-1] for k in ker])
    e0 = part[-1]
    base.update(selected_residue=e0 % d if d else e0, selected_modulus=d)
    if not d:
        return dict(**base, status='selected value fixed', fixed=e0)
    s = v2(d)
    if e0 % 2**s:
        return dict(
            **base,
            status='bounded raw binary precision',
            raw_precision_bound=T + S + 2 + v2(e0),
        )
    step = [sum((c * k[j] for c, k in zip(coeff, ker))) for j in range(S + 2)]
    need(step[-1] == d, 'step[-1] == d')
    Z = kernel(integer_rows(R + [[1] + [0] * S, E]))
    az = [image(Phi, z)[0] for z in Z]
    h, cz = bezout_list(az)
    if not h:
        return dict(
            **base, status='unbounded raw valuation but no independent zero direction'
        )
    direction = [sum((c * z[j] for c, z in zip(cz, Z))) for j in range(S + 1)]
    direction = reduce(direction)
    need(
        direction[0] == 0 and image(Phi, direction) == [h, -n * h],
        'direction[0] == 0 and image(Phi, direction) == [h, -n * h]',
    )
    norm, primal, dual, C = tangent_norm(n, T, S, context)
    base['tangent_norm'] = str(norm)
    base['tangent_primal'] = list(map(str, primal))
    base['tangent_dual'] = list(map(str, dual))
    if tape is None:
        tape, _ = orbit_tape(n, T + S + 2, a, b)
    bound = local_deposit_bound(n, T, S, a, b, context, tape)
    need(norm >= F(bound['lower']), "norm >= F(bound['lower'])")
    base['local_deposit_bound'] = bound
    odd = d // 2**s
    rows = []
    for r in (
        r_values if r_values is not None else (s, s + 4, s + 8, s + 16, s + 32, s + 64)
    ):
        need(r >= s, 'r >= s')
        u = e0 // 2**s * pow(2 ** (r - s), -1, odd) % odd if odd > 1 else 0
        if u % 2 == 0:
            u += odd
        need(1 <= u <= 2 * odd and u % 2, '1 <= u <= 2 * odd and u % 2')
        y = 2**r * u
        need((y - e0) % d == 0, '(y - e0) % d == 0')
        t = (y - e0) // d
        q = reduce_selected([part[j] + t * step[j] for j in range(S + 1)])
        need(q[0] == 1 and dot(E, q) == pT * y, 'q[0] == 1 and dot(E, q) == pT * y')
        A, B = image(Phi, q)
        cost_candidates = {0}
        for x, z in zip(q, direction):
            if z:
                cost_candidates.update((floor(F(-x, z)), ceil(F(-x, z))))
        near_candidates = {
            floor(F(B, n * h)) - 1,
            floor(F(B, n * h)),
            ceil(F(B, n * h)) + 1,
        }

        def w(k):
            qq = [x + k * z for x, z in zip(q, direction)]
            rec = record(n, context, qq)
            need(
                qq[0] == 1 and rec['coefficient_gcd'] == 1,
                "qq[0] == 1 and rec['coefficient_gcd'] == 1",
            )
            need(rec['content'] % pT == 0, "rec['content'] % pT == 0")
            rec['parameter'] = k
            return rec

        cheap = min(
            (w(k) for k in cost_candidates),
            key=lambda x: (x['price'], -F(x['quality'])),
        )
        near = max((w(k) for k in near_candidates), key=lambda x: F(x['quality']))
        cheap_reduced = record(n, context, reduce(cheap['q']))
        near_reduced = record(n, context, reduce(near['q']))
        need(h % pT == 0 and A % pT == 0, 'h % pT == 0 and A % pT == 0')
        hb, ab = (h // pT, A // pT)
        divisors = set()
        for f in range(1, isqrt(u) + 1):
            if u % f == 0:
                divisors.update((f, u // f))
        attainable = max((g for g in divisors if ab % gcd(hb, g) == 0))
        dg = gcd(hb, attainable)
        modulus = attainable // dg
        residue = -ab // dg * pow(hb // dg, -1, modulus) % modulus if modulus > 1 else 0
        target_k = F(B, n * h)
        kk = F(target_k - residue, modulus)
        ks = {
            residue + modulus * (floor(kk) - 1),
            residue + modulus * floor(kk),
            residue + modulus * (ceil(kk) + 1),
        }
        joint_candidates = [
            reduce([x + k * z for x, z in zip(q, direction)]) for k in ks
        ]
        joint = max(
            (record(n, context, qq) for qq in joint_candidates if image(Phi, qq)[1]),
            key=lambda w: F(w['quality']),
        )
        remainder = reduce([x - y * z for x, z in zip(joint['q'], primal)])
        optimal = [F(y) * z + r for z, r in zip(primal, remainder)]
        need(
            all((x.denominator == 1 for x in optimal)),
            'all((x.denominator == 1 for x in optimal))',
        )
        optimal = record(n, context, [int(x) for x in optimal])
        ar, br = image(Phi, optimal['q'])
        rhs = [0, 0, F(ar, pT), F(br, pT)]
        lower = rho[0] + dot(dual, [x - r[0] for x, r in zip(rhs, C)])
        need(optimal['price'] >= lower, "optimal['price'] >= lower")
        optimal['dual_price_lower'] = str(lower)
        optimal['price_minus_leading_term'] = str(optimal['price'] - y * norm)
        optimal['remainder_price'] = str(price(rho, remainder))
        for rec in (cheap, near, cheap_reduced, near_reduced, joint, optimal):
            ar, br = image(Phi, rec['q'])
            need(ar % pT == 0, 'ar % pT == 0')
            odd_content = gcd(ar // pT, u)
            defect = u // odd_content
            need(
                F(rec['quality']) <= F(max(1, abs(n)), defect),
                "F(rec['quality']) <= F(max(1, abs(n)), defect)",
            )
            need(
                F(rec['quality'])
                == F(2 ** (T + S + 2 + r) * odd_content, abs(ar // pT) + abs(br // pT)),
                "F(rec['quality']) == F(2 ** (T + S + 2 + r) * odd_content, abs(ar // pT) + abs(br // pT))",
            )
            rec['odd_defect'] = defect
        need(
            joint['odd_defect'] == u // attainable,
            "joint['odd_defect'] == u // attainable",
        )
        rows.append(
            dict(
                r=r,
                odd_selected_unit=u,
                minimum_on_line=cheap,
                near_axis=near,
                reduced_line_witness=cheap_reduced,
                reduced_near_axis=near_reduced,
                maximum_odd_content=attainable,
                odd_content_k_class=[residue, modulus],
                joint_content_direction=joint,
                asymptotic_price_witness=optimal,
            )
        )
    return dict(
        **base,
        status='unbounded binary precision constructed',
        zero_direction_A=h,
        rows=rows,
    )


def formal_context(family, T, S):
    tape = []
    for j in range(3):
        tape.extend(stage(j, family))
    x = F(3)
    zs = [x + 1]
    p = 1
    dep = 0
    prefix = [(1, 1)]
    powers = [p]
    for t, bit in enumerate(tape[: T + S + 2]):
        x = (3 * x + 1) / 2 if bit else x / 2
        zs.append(x + 1)
        p *= 3**bit
        dep = 3**bit * dep + (1 - bit) * 2**t
        prefix.append((p, p + dep))
        powers.append(p)
    R = integer_rows([zs[T : T + S + 1], zs[T + 1 : T + S + 2]])
    E = zs[T + 2 : T + S + 3]
    rho = [2 ** (S - j) for j in range(S + 1)]
    Phi = [[rho[j] * prefix[T + j + 2][k] for j in range(S + 1)] for k in (0, 1)]
    need(
        all(
            (Phi[0][j] * 3 + Phi[1][j] == 2 ** (T + S + 2) * E[j] for j in range(S + 1))
        ),
        'all((Phi[0][j] * 3 + Phi[1][j] == 2 ** (T + S + 2) * E[j] for j in range(S + 1)))',
    )
    K = kernel(R)
    beta, q, dual = selected_norm(R, E, rho)
    return ((R, E, rho, Phi, K, powers[T], beta), tape)


def run():
    xs, cy = orbit(27)
    phi = complete_phi(xs, cy)
    anchors = [
        t for t, x in enumerate(xs) if phi[t] == 3 * v2(x + 1) and v2(x + 1) <= 2
    ]
    cases = [(27, T, 6, 3, 1) for T in anchors]
    cases += [(27, T, 12, 3, 1) for T in (6, 7, 9, 11, 15, 20, 37, 54, 66)]
    cases += [
        (n, T, 12, a, b)
        for n, T, a, b in [
            (1, 0, 3, 1),
            (3, 0, 3, 1),
            (21845, 0, 3, 1),
            (2**30, 0, 3, 1),
            (-5, 0, 3, 1),
            (-17, 0, 3, 1),
            (5, 0, 3, -1),
            (17, 0, 3, -1),
            (7, 0, 5, 1),
        ]
    ]
    cases += [((2 ** (k + 1) - 1) // 3, 0, k + 3, 3, 1) for k in (5, 9, 15, 23)]
    out = []
    for c in cases:
        out.append(dict(case=c, universal=universal(*c), anchored=anchored(*c)))
    formal = []
    for family, T in [('L4901_k1', 9), ('L4901_k2', 18), ('L4902', 42)]:
        for S in (6, 12):
            context, tape = formal_context(family, T, S)
            formal.append(
                dict(
                    family=family,
                    formal_real_start=3,
                    individual_selected_denominators=[
                        x.denominator for x in context[1]
                    ],
                    anchored=anchored(3, T, S, context=context, tape=tape),
                )
            )
    periodic = anchored(27, 9, 6, r_values=(16, 190, 364))
    need(pow(2, 174, 413 * 9) == 1, 'pow(2, 174, 413 * 9) == 1')
    need(
        all(
            (
                r['odd_selected_unit'] == 585
                and r['maximum_odd_content'] == 195
                and (r['asymptotic_price_witness']['odd_defect'] == 3)
                for r in periodic['rows']
            )
        ),
        "all((r['odd_selected_unit'] == 585 and r['maximum_odd_content'] == 195 and (r['asymptotic_price_witness']['odd_defect'] == 3) for r in periodic['rows']))",
    )
    need(len(out) == 51 and len(formal) == 6, 'complete actual and formal bank domains')
    need(
        sum(
            (
                'rows' in a
                for a in [x['anchored'] for x in out] + [x['anchored'] for x in formal]
            )
        )
        == 48,
        'complete exact tangent norm domain',
    )
    return dict(banks=len(cases), rows=out, formal=formal, periodic_odd_defect=periodic)
