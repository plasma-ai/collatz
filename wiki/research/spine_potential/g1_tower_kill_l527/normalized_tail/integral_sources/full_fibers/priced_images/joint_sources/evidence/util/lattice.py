"""Exact finite checks of lattice.

Uses the shared non-removable Checker. Finite tests do not prove cofinal price escape."""

from __future__ import annotations

from math import gcd, log2

from flint import fmpq_mat, fmpz_mat

from .checks import ck


def v2(n):
    n = abs(int(n))
    return (n & -n).bit_length() - 1 if n else 10**9


def positive_price(r, modulus, weight=1):
    """Minimise weight*x + (r*x mod modulus), x>=1, by the sail."""
    r %= modulus
    if not r:
        return (weight, (weight, 0))
    best = (weight + r, (weight, r))
    p, q = ((1, r), (1, r - modulus))
    while p[1] and q[1]:
        t = -q[1] // p[1]
        q = (q[0] + t * p[0], q[1] + t * p[1])
        if not q[1]:
            point = (weight * q[0], 0)
            best = min(best, (point[0], point))
            break
        s = p[1] // -q[1]
        for j in {0, 1, s}:
            if j <= s:
                x, y = (p[0] + j * q[0], p[1] + j * q[1])
                if y >= 0:
                    best = min(best, (weight * x + y, (weight * x, y)))
        p = (p[0] + s * q[0], p[1] + s * q[1])
        if weight * p[0] > best[0]:
            break
    return best


def basis(matrix, transform=False):
    if transform:
        h, u = matrix.hnf(transform=True)
        ck(u * matrix == h, "u * matrix == h")
    else:
        h = matrix.hnf()
    keep = [i for i in range(h.nrows()) if any((h[i, j] for j in range(h.ncols())))]
    out = fmpz_mat([[h[i, j] for j in range(h.ncols())] for i in keep])
    if transform:
        return (out, fmpz_mat([[u[i, j] for j in range(u.ncols())] for i in keep]))
    return out


def joint_kernel(components, degree, contact):
    equations = []
    for c in components:
        for n in range(degree + 1, contact):
            row = [c[n - j] for j in range(degree + 1)]
            content = gcd(*row)
            if content:
                equations.append([x // content for x in row])
    if not equations:
        return fmpz_mat(
            [[int(i == j) for j in range(degree + 1)] for i in range(degree + 1)]
        )
    m = fmpz_mat(equations).transpose()
    h, u = m.hnf(transform=True)
    ck(u * m == h, "u * m == h")
    keep = [i for i in range(h.nrows()) if not any((h[i, j] for j in range(h.ncols())))]
    if not keep:
        return fmpz_mat(0, degree + 1)
    k = fmpz_mat([[u[i, j] for j in range(degree + 1)] for i in keep])
    ck(
        k * m == fmpz_mat(k.nrows(), m.ncols()),
        "k * m == fmpz_mat(k.nrows(), m.ncols())",
    )
    return k


def thue_components(cutoff, blocks):
    parts = [[0] * cutoff for _ in range(blocks)]
    j, p = (0, 0)
    while p < cutoff:
        m = j // 2
        expected = (
            2 * m * m + 14 * m + m.bit_count() % 2
            if j % 2 == 0
            else 2 * m * m + 16 * m + 8
        )
        ck(p == expected, "p == expected")
        parts[j % blocks][p] = 1 << j
        p += j + 7 + (j + 1).bit_count() % 2
        j += 1
    c = [sum((part[n] for part in parts)) for n in range(cutoff)]
    ck(1 + sum(c) == 1 << j, "1 + sum(c) == 1 << j")
    return (parts, c)


def evaluated_image(parts, c, degree, contact, shift=6):
    k = joint_kernel(parts, degree, contact)
    out = dict(D=degree, L=contact, blocks=len(parts), source_rank=k.nrows())
    if not k.nrows():
        out["value_rank"] = 0
        return out
    evals = fmpz_mat(
        [
            [
                3**shift * 2**t * 3 ** (degree - t),
                2**shift
                * sum(
                    (
                        c[p] * 2 ** (p + t) * 3 ** (degree - p - t)
                        for p in range(degree - t + 1)
                    )
                ),
            ]
            for t in range(degree + 1)
        ]
    )
    raw, tr = basis(k * evals, transform=True)
    out["value_rank"] = raw.nrows()
    if raw.nrows() != 2:
        return out
    bits = len(c)
    mod = 1 << bits
    alpha = (
        sum(
            (
                a * 2 ** (p + shift) * pow(3, -(p + shift), mod)
                for p, a in enumerate(c)
                if a
            )
        )
        % mod
    )
    w = min((v2((int(raw[i, 1]) - alpha * int(raw[i, 0])) % mod) for i in range(2)))
    ck(w < bits, "w < bits")
    index = v2(raw.det())
    sat = basis(
        fmpz_mat(
            [[raw[i, j] for j in range(2)] for i in range(2)]
            + [[1 << index, 0], [0, 1 << index]]
        )
    )
    ck(abs(int(sat.det())) == 1 << index, "abs(int(sat.det())) == 1 << index")
    ck(int(sat[1, 0]) == 0, "int(sat[1, 0]) == 0")
    ck(
        all((int(x.denominator) % 2 for x in fmpq_mat(sat) * fmpq_mat(raw).inv())),
        "all((int(x.denominator) % 2 for x in fmpq_mat(sat) * fmpq_mat(raw).inv()))",
    )
    weight, r, modulus = (int(sat[0, 0]), int(sat[0, 1]), int(sat[1, 1]))
    price, point = positive_price(r, modulus, weight)
    coords = fmpq_mat([list(point)]) * fmpq_mat(raw).inv() * fmpq_mat(tr)
    lift = coords * fmpq_mat(k)
    ck(
        all((int(x.denominator) % 2 for x in lift)),
        "all((int(x.denominator) % 2 for x in lift))",
    )
    ck(
        lift * fmpq_mat(evals) == fmpq_mat([list(point)]),
        "lift * fmpq_mat(evals) == fmpq_mat([list(point)])",
    )
    for part in parts:
        for n in range(degree + 1, contact):
            ck(
                sum((lift[0, t] * part[n - t] for t in range(degree + 1))) == 0,
                "sum((lift[0, t] * part[n - t] for t in range(degree + 1))) == 0",
            )
    ck(
        (point[1] - alpha * point[0]) % (1 << w) == 0,
        "(point[1] - alpha * point[0]) % (1 << w) == 0",
    )
    intrinsic, _ = positive_price(alpha % (1 << w), 1 << w)
    ck(
        intrinsic <= price <= (1 << index - w) * intrinsic,
        "intrinsic <= price <= (1 << index - w) * intrinsic",
    )
    out.update(
        W=w,
        index_bits=index,
        excess=index - w,
        raw_odd_index=str(abs(int(raw.det())) >> index),
        H=[[str(sat[i, j]) for j in range(2)] for i in range(2)],
        point=list(map(str, point)),
        price=str(price),
        intrinsic_price=str(intrinsic),
        saving=w - log2(price),
        intrinsic_saving=w - log2(intrinsic),
        exact_lift=True,
    )
    return out


def scope_checks():
    count = 0
    for w in range(1, 9):
        modulus = 1 << w
        for slope in range(modulus):
            for weight in (1, 2, 8):
                got = positive_price(slope, modulus, weight)[0]
                want = min(
                    (weight * x + slope * x % modulus for x in range(1, modulus + 1))
                )
                ck(got == want, "got == want")
                count += 1
    cases = []
    for w in (8, 16, 32, 64, 128):
        r = sum((1 << (1 << j) for j in range(1, w.bit_length() - 1)))
        price, point = positive_price(r, 1 << 2 * w)
        ck(price <= 1 + r < 1 << w // 2 + 1, "price <= 1 + r < 1 << w // 2 + 1")
        cases.append(
            dict(
                W=w,
                excess=w,
                price=str(price),
                point=list(map(str, point)),
                saving=w - log2(price),
                sufficient_lower_bound_nonpositive=True,
            )
        )
    p, point = positive_price(-3 % 16, 16)
    ck(p == 6 and point == (5, 1), "p == 6 and point == (5, 1)")
    ck(positive_price(10, 16, 2)[0] == 8, "positive_price(10, 16, 2)[0] == 8")
    ck(positive_price(13, 32)[0] == 6, "positive_price(13, 32)[0] == 6")
    p, point = positive_price(-14 % 1024, 1024)
    ck(point == (73, 2) and p == 75, "point == (73, 2) and p == 75")
    a, b = (27 * point[0], 8 * point[0] + 16 * point[1])
    ck(8 * a + b == 16 * 1024, "8 * a + b == 16 * 1024")
    ck(
        1024 > 8 * p and 16 * 1024 <= 8 * (a + b),
        "1024 > 8 * p and 16 * 1024 <= 8 * (a + b)",
    )
    ck(
        gcd(1, 10) == 1 and 8 * 1 + 10 == 2 * 3**2,
        "gcd(1, 10) == 1 and 8 * 1 + 10 == 2 * 3 ** 2",
    )
    ck(positive_price(-28 % 64, 64)[0] == 10, "positive_price(-28 % 64, 64)[0] == 10")
    ck(28 * 16 == 64 * 7 and gcd(16, 0) == 16, "28 * 16 == 64 * 7 and gcd(16, 0) == 16")
    ck(7 * 10 > 16, "7 * 10 > 16")
    return dict(
        weighted_sail_exhaustive_cases=count,
        index_iff_counterexamples=cases,
        integer_margin_counterexample=dict(Y=3, W=4, price=6),
        bank_transport=dict(
            Y0=8,
            Y1=14,
            W=10,
            point=list(point),
            price=p,
            pulled=[a, b],
            pulled_precision=14,
        ),
        same_index_different_price=dict(alpha=-3, W=4, excess=1, prices=[8, 6]),
        odd_value_without_content=dict(Y=8, u=1, v=10, value=18, odd_divisor=9),
        odd_place_beats_dyadic_price=dict(
            Y=28, W=6, u=16, v=0, odd_divisor=7, intrinsic_dyadic_price=10
        ),
    )


def run():
    results = [dict(kind="scope", **scope_checks())]
    for degree, contact in ((32, 56), (64, 112), (187, 264)):
        for blocks in (1, 2, 4, 8):
            parts, c = thue_components(max(1024, 4 * contact), blocks)
            rec = dict(kind="joint", **evaluated_image(parts, c, degree, contact))
            results.append(rec)
    for degree in (32, 64, 187):
        for blocks in (2, 4):
            contact = degree + max(2, degree // (blocks + 1))
            parts, c = thue_components(max(1024, 4 * contact), blocks)
            rec = dict(
                kind="relaxed_joint", **evaluated_image(parts, c, degree, contact)
            )
            results.append(rec)
        contact = 56 if degree == 32 else 112 if degree == 64 else 264
        parts, c = thue_components(max(1024, 4 * contact), 2)
        components = [evaluated_image([part], part, degree, contact) for part in parts]
        if all((q.get("value_rank") == 2 for q in components)):
            u0, v0 = map(int, components[0]["point"])
            u1, v1 = map(int, components[1]["point"])
            u, v = (u0 * u1, v0 * u1 + v1 * u0)
            guaranteed = min(components[0]["W"] + v2(u1), components[1]["W"] + v2(u0))
            mod = 1 << len(c)
            alpha = (
                sum(
                    (
                        a * 2 ** (p + 6) * pow(3, -(p + 6), mod)
                        for p, a in enumerate(c)
                        if a
                    )
                )
                % mod
            )
            w = v2((v - alpha * u) % mod)
            ck(guaranteed <= w < len(c), "guaranteed <= w < len(c)")
            common = gcd(u, v)
            odd = common >> v2(common)
            ck(u % odd == 0 and v % odd == 0, "u % odd == 0 and v % odd == 0")
            price = (u + v) // odd
            rec = dict(
                kind="product_repair",
                D=degree,
                L=contact,
                components=components,
                W=w,
                price=str(price),
                odd_content=str(odd),
                saving=w - log2(price),
                guaranteed_precision=guaranteed,
                combined_degree=2 * degree,
                combined_contact=contact,
            )
            results.append(rec)
    return results
