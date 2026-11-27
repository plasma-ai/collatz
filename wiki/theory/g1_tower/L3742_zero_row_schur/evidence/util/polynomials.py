from collections import defaultdict
from fractions import Fraction as F
import math
from .checks import check


def clean(p):
    return {k: v for k, v in p.items() if v}


def parse(rows):
    vs = [F(v) for _, _, v in rows]
    den = math.lcm(*(v.denominator for v in vs))
    return ({(t, x): int(v * den) for (t, x, _), v in zip(rows, vs)}, den)


def product(h, xs):
    g = defaultdict(int)
    for (t, x), v in h.items():
        for j, y in enumerate(xs):
            g[t + j, x + y] += v
    return clean(g)


def norm2(p):
    return sum((v * v for v in p.values()))


def gradient(h, g, xs):
    b = defaultdict(int, h)
    for (t, x), v in g.items():
        for j, y in enumerate(xs):
            dt, dx = (t - j, x - y)
            if dt > 0 or (dt == 0 and dx > 0):
                b[dt, dx] += v
    return {k: v for k, v in b.items() if v and (k[0] > 0 or (k[0] == 0 and k[1] > 0))}


def orbit(n, count, a=3, c=1):
    xs = []
    for _ in range(count):
        xs.append(n)
        n = n // 2 if n % 2 == 0 else (a * n + c) // 2
    return xs


def scalar_run(name, n, oldN, newN, h, den):
    xs = orbit(n, newN)
    old = F(norm2(h) + norm2(product(h, xs[:oldN])), den * den)
    g = product(h, xs)
    forced = F(norm2(h) + norm2(g), den * den)
    b = gradient(h, g, xs)
    bg = product(b, xs)
    B = norm2(b)
    C = B + norm2(bg)
    alpha = F(B, C)
    new = defaultdict(int)
    for k, v in h.items():
        new[k] += alpha.denominator * v
    for k, v in b.items():
        new[k] -= alpha.numerator * v
    new = clean(new)
    newden = den * alpha.denominator
    ng = defaultdict(int)
    for k, v in g.items():
        ng[k] += alpha.denominator * v
    for k, v in bg.items():
        ng[k] -= alpha.numerator * v
    ng = clean(ng)
    value = F(norm2(new) + norm2(ng), newden * newden)
    check(
        'value == forced - F(B * B, C * den * den)',
        value == forced - F(B * B, C * den * den),
    )
    check('new[0, 0] == newden', new[0, 0] == newden)
    check(
        'all((t > 0 or (t == 0 and x >= 0) for t, x in new))',
        all((t > 0 or (t == 0 and x >= 0) for t, x in new)),
    )
    row_l1 = F(sum((abs(v) for (t, x), v in new.items() if t == 0 and x > 0)), newden)
    return dict(
        name=name,
        source=n,
        old_cut=oldN,
        new_cut=newN,
        old=str(old),
        forced=str(forced),
        final=str(value),
        unpaid=str(value - old),
        old_decimal=float(old),
        forced_decimal=float(forced),
        final_decimal=float(value),
        unpaid_decimal=float(value - old),
        B=str(B),
        C=str(C),
        alpha=str(alpha),
        denominator=str(den),
        full_gradient_terms=len(b),
        gradient_zero_time_terms=sum((t == 0 for t, x in b)),
        new_terms=len(new),
        new_product_terms=len(ng),
        full_last_time=max((t for t, x in ng)),
        zero_row_l1=str(row_l1),
        zero_row_is_outer_by_l1=bool(row_l1 < 1),
    )


def corr(h, g, k):
    dt, dx = k
    return sum(
        (v * p.get((t + dt, x + dx), 0) for p in (h, g) for (t, x), v in p.items())
    )


def energy(h, den, xs):
    return F(corr(h, product(h, xs), (0, 0)), den * den)


def solve(mat, rhs):
    n = len(rhs)
    rows = [[F(v) for v in r] + [F(b)] for r, b in zip(mat, rhs)]
    for i in range(n):
        pivot = rows[i][i]
        check('pivot > 0', pivot > 0)
        rows[i] = [v / pivot for v in rows[i]]
        for j in range(i + 1, n):
            z = rows[j][i]
            if z:
                rows[j] = [a - z * b for a, b in zip(rows[j], rows[i])]
    ans = [F(0)] * n
    for i in range(n - 1, -1, -1):
        ans[i] = rows[i][-1] - sum((rows[i][j] * ans[j] for j in range(i + 1, n)))
    check(
        'all((sum((F(a) * b for a, b in zip(row, ans))) == b for row, b in zip(mat, rhs)))',
        all(
            (sum((F(a) * b for a, b in zip(row, ans))) == b for row, b in zip(mat, rhs))
        ),
    )
    return ans


def tangent_fit(h, den, xs, directions):
    g = product(h, xs)
    b = [corr(h, g, k) for k in directions]
    G = [
        [corr(h, g, (a[0] - b0[0], a[1] - b0[1])) for b0 in directions]
        for a in directions
    ]
    coeff = solve(G, b)
    saving = F(sum((v * c for v, c in zip(b, coeff))), den * den)
    qden = math.lcm(*(v.denominator for v in coeff)) if coeff else 1
    q = {(0, 0): qden}
    q.update({k: -int(v * qden) for k, v in zip(directions, coeff) if v})
    new = defaultdict(int)
    for (t, x), v in h.items():
        for (j, y), w in q.items():
            new[t + j, x + y] += v * w
    new = clean(new)
    newden = den * qden
    old = F(corr(h, g, (0, 0)), den * den)
    value = energy(new, newden, xs)
    check('value == old - saving', value == old - saving)
    check('new[0, 0] == newden', new[0, 0] == newden)
    check(
        'all((t >= 0 and (t > 0 or x >= 0) for t, x in new))',
        all((t >= 0 and (t > 0 or x >= 0) for t, x in new)),
    )
    row_l1 = sum((abs(v) for k, v in zip(directions, coeff) if k[0] == 0))
    return (
        new,
        newden,
        dict(
            energy=str(value),
            energy_decimal=float(value),
            saving=str(saving),
            saving_decimal=float(saving),
            directions=directions,
            coefficients=[str(v) for v in coeff],
            time_zero_l1=str(row_l1),
            zero_free_sufficient=bool(row_l1 < 1),
            terms=len(new),
            full_last_time=max((t for t, x in product(new, xs))),
        ),
    )


def candidates(h, den, xs, per_kind=6):
    g = product(h, xs)
    times = sorted({(i - j, xs[i] - xs[j]) for i in range(len(xs)) for j in range(i)})
    A = defaultdict(int)
    for p in (h, g):
        rows = defaultdict(list)
        for (t, x), v in p.items():
            rows[t].append((x, v))
        for row in rows.values():
            for i, (x, v) in enumerate(row):
                for y, w in row[i + 1 :]:
                    A[abs(x - y)] += v * w
    spatial = [(0, d) for d, v in A.items() if d > 0 and v]
    times = sorted(times, key=lambda k: (-abs(corr(h, g, k)), k))[:per_kind]
    spatial = sorted(spatial, key=lambda k: (-abs(A[k[1]]), k))[:per_kind]
    return (times, spatial)


def complete_next(xs, N):
    j = N - 1
    check('xs[j] % 2', xs[j] % 2)
    while xs[j] % 2:
        j += 1
    while xs[j] % 2 == 0:
        j += 1
    return j + 1


def run_case(name, source, oldN, newN, h, den, per_kind=6):
    xs = orbit(source, newN)
    old = energy(h, den, xs[:oldN])
    forced = energy(h, den, xs)
    td, zd = candidates(h, den, xs, per_kind)
    _, _, time = tangent_fit(h, den, xs, td)
    _, _, zero = tangent_fit(h, den, xs, zd)
    new, newden, joint = tangent_fit(h, den, xs, td + zd)
    check(
        "F(joint['energy']) <= min(F(time['energy']), F(zero['energy']))",
        F(joint['energy']) <= min(F(time['energy']), F(zero['energy'])),
    )
    e0 = forced - F(time['saving']) - F(zero['saving'])
    return (
        new,
        newden,
        dict(
            name=name,
            source=source,
            old_cut=oldN,
            new_cut=newN,
            states=xs,
            old_energy=str(old),
            forced_energy=str(forced),
            forcing=str(forced - old),
            old_decimal=float(old),
            forced_decimal=float(forced),
            time=time,
            zero=zero,
            joint=joint,
            unpaid=str(F(joint['energy']) - old),
            unpaid_decimal=float(F(joint['energy']) - old),
            independent_sum_energy=str(e0),
            independent_sum_error=str(e0 - F(joint['energy'])),
        ),
    )


def profile(h, g):
    out = defaultdict(int)
    for poly in (h, g):
        bytime = defaultdict(list)
        for (t, x), v in poly.items():
            bytime[t].append((x, v))
        for row in bytime.values():
            for x, v in row:
                for y, w in row:
                    out[x - y] += v * w
    return clean(out)


def multiply(h, k, r):
    out = defaultdict(int)
    for (t, x), v in h.items():
        out[t, x] += r.denominator * v
        out[t, x + k] -= r.numerator * v
    return (clean(out), r.denominator)


def one_step(h, den, xs):
    g = product(h, xs)
    A = profile(h, g)
    old = F(A[0], den * den)
    choices = [k for k in A if k > 0]
    if not choices:
        return (h, den, dict(old=str(old), new=str(old), unchanged=True))
    k = max(choices, key=lambda k: abs(A[k]))
    r = F(A[k], A[0])
    check('abs(r) < 1', abs(r) < 1)
    h2, den2 = multiply(h, k, r)
    den2 *= den
    g2 = product(h2, xs)
    new = F(
        sum((v * v for v in h2.values())) + sum((v * v for v in g2.values())),
        den2 * den2,
    )
    check(
        'new == old - F(A[k] * A[k], A[0] * den * den) < old',
        new == old - F(A[k] * A[k], A[0] * den * den) < old,
    )
    return (
        h2,
        den2,
        dict(
            k=k,
            r=str(r),
            old=str(old),
            new=str(new),
            old_decimal=float(old),
            new_decimal=float(new),
            full_last_time=max((t for t, x in g2)),
            terms=len(h2),
            time_zero_terms=sum((t == 0 for t, x in h2)),
        ),
    )
