"""Exact contact arithmetic checks; no asymptotic inference from finite tables."""

import importlib.util
import json
import math
from fractions import Fraction as F
from pathlib import Path
from flint import fmpz_mat

ROOT = next(
    (
        p
        for p in Path(__file__).resolve().parents
        if (p / "pyproject.toml").is_file() and (p / "wiki").is_dir()
    )
)
spec = importlib.util.spec_from_file_location(
    "core",
    ROOT / "wiki/theory/g1_tower/L3350_root_pinned_quotient/evidence/util/core.py",
)
c = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)
CHECKER = c.CHECKER
check = c.check


def log(x):
    x = F(x)
    return round(math.log2(abs(x.numerator)) - math.log2(x.denominator), 6)


def emit(row):
    print(json.dumps(row, default=str), flush=True)


def extended(a, b):
    if b == 0:
        return (abs(a), 1 if a >= 0 else -1, 0)
    g, x, y = extended(b, a % b)
    return (g, y, x - a // b * y)


def inspect(f, clock, n, a, Y, name, realized=False, full=False):
    h = int(c.hankel(f, n))
    if not h:
        return {"name": name, "n": n, "normal": False}
    ker, im, metric, (al, be, ga) = c.lattice(f, n, a)
    p = [[int(ker[i, j]) for j in range(n + 1)] for i in range(2)]
    rows = [[int(im[i, j]) for j in range(2)] for i in range(2)]
    M = fmpz_mat([[f[k - l] for l in range(n + 1)] for k in range(n + 1, 2 * n)])
    smith = M.snf()
    minor_gcd = math.prod((abs(int(smith[i, i])) for i in range(n - 1)))
    r = [c.convolution(x, f, 2 * n + 1)[2 * n] for x in p]
    kappa = int(p[1][0] * r[0] - p[0][0] * r[1])
    check(abs(kappa) * minor_gcd == abs(h), "abs(kappa) * minor_gcd == abs(h)")
    check(
        abs(int(im.det())) == 4**n * abs(kappa),
        "abs(int(im.det())) == 4 ** n * abs(kappa)",
    )
    values = [Y * u + v for u, v in rows]
    G = math.gcd(*values)
    rootu = (values[1] * rows[0][0] - values[0] * rows[1][0]) // G
    K, t, s = (c.odd(kappa), c.odd(rootu), c.odd(G))
    check(K == t * s, "K == t * s")
    sat = [[al, be], [0, ga]]
    satred = c.gauss(sat, metric)
    rawred = c.gauss(rows, metric)
    pick = lambda bs: bs[0] if Y * bs[0][0] + bs[0][1] else bs[1]
    ws, wr = (pick(satred), pick(rawred))
    nu2, rawnu2 = (c.quadratic(ws, ws, metric), c.quadratic(wr, wr, metric))
    g = math.gcd(al * Y + be, ga)
    check(g == 1 << c.v2(G), "g == 1 << c.v2(G)")
    root = [al * ga // g, -Y * al * ga // g]
    rho2 = c.quadratic(root, root, metric)
    projection2 = c.quadratic([Y, 1], [Y, 1], metric.inv())
    d2 = (al * ga) ** 2 * c.fq(metric.det())
    if n <= 8:
        weighted_minor_sum = 0
        for i in range(n + 1):
            for j in range(i + 1, n + 1):
                columns = [l for l in range(n + 1) if l not in (i, j)]
                minor = int(
                    fmpz_mat([[M[k, l] for l in columns] for k in range(n - 1)]).det()
                )
                weight = 2 ** (i + j) * a ** (2 * n - i - j)
                weighted_minor_sum += (weight * minor) ** 2
        gram = [
            [
                sum(
                    p[i][l] * p[j][l] * (2**l * a ** (n - l)) ** 2 for l in range(n + 1)
                )
                for j in range(2)
            ]
            for i in range(2)
        ]
        check(
            int(fmpz_mat(gram).det()) * minor_gcd**2 == weighted_minor_sum,
            "weighted Cauchy--Binet with every complementary minor",
        )
        check(
            d2 == F(weighted_minor_sum, (2 ** c.v2(minor_gcd) * c.odd(h)) ** 2),
            "complete odd-saturated weighted area",
        )
    check(d2 == rho2 * g * g / projection2, "d2 == rho2 * g * g / projection2")
    check(
        F(g * g) / projection2 <= nu2 <= F(g * g) / projection2 + rho2 / 4,
        "F(g * g) / projection2 <= nu2 <= F(g * g) / projection2 + rho2 / 4",
    )
    gg, i, j = extended(al * Y + be, ga)
    check(gg == g, "gg == g")
    z = [i * al, i * be + j * ga]
    theta = c.quadratic(z, root, metric) / rho2
    kbound = math.isqrt(int(nu2 * projection2 / (g * g))) + 1
    exact_min = None
    for k in range(1, min(kbound, 1000) + 1):
        x = k * theta
        nearest = (x + F(1, 2)).numerator // (x + F(1, 2)).denominator
        val = k * k * F(g * g) / projection2 + rho2 * (x - nearest) ** 2
        exact_min = val if exact_min is None else min(exact_min, val)
    if kbound <= 1000:
        check(exact_min == nu2, "exact_min == nu2")
    E = 2 * n + clock[n - 1]
    ys = [
        F(Y) + sum((F(f[k]) * F(2, a) ** k for k in range(j + 1)))
        for j in range(n, -1, -1)
    ]
    ynorm2 = sum((y * y for y in ys))
    check(projection2 <= ynorm2, "projection2 <= ynorm2")
    if realized:
        check(g % (1 << E) == 0, "g % (1 << E) == 0")
        check(nu2 * ynorm2 >= 1 << 2 * E, "nu2 * ynorm2 >= 1 << 2 * E")
    out = dict(
        name=name,
        n=n,
        Y=Y,
        E=E,
        alpha=al,
        beta=be,
        gamma=ga,
        odd_K=K,
        odd_root=t,
        odd_value=s,
        v2G=c.v2(G),
        first_root=not Y * satred[0][0] + satred[0][1],
        log_nu=log(nu2) / 2,
        log_nu_raw=log(rawnu2) / 2,
        nu_norm=log(nu2) / 2 - n * math.log2(a) - clock[n - 1],
        certificate=nu2 * ynorm2 < 1 << 2 * E,
        log_area=log(d2) / 2,
        log_projection=log(projection2) / 2,
        log_theta_den=math.log2(theta.denominator),
        strict_transverse_improvement=nu2 < F(G * G) / projection2,
    )
    if full:
        out.update(
            source=f[: 2 * n + 1],
            clock=clock[: 2 * n + 1],
            kernel=p,
            images=rows,
            metric=[[str(c.fq(metric[i, j])) for j in range(2)] for i in range(2)],
            sat_selected=ws,
            raw_selected=wr,
            nu2=str(nu2),
            rawnu2=str(rawnu2),
            rho2=str(rho2),
            projection2=str(projection2),
            G=G,
            g=g,
            theta=str(theta),
            kbound=kbound,
        )
    return out


def seed(word, a=3, eta=1):
    b, A, B = (0, 1, 0)
    for t, bit in enumerate(word):
        check((A * b + B) % (1 << t) == 0, "(A * b + B) % (1 << t) == 0")
        if A * b + B >> t & 1 != 1 - bit:
            b += 1 << t
        if bit:
            A *= a
            B *= a
        else:
            B += eta * (1 << t)
    T = len(word)
    lower = a - 1 if eta == 1 else max(1, a - 3)
    while b < lower or (b - eta) % (a - 2):
        b += 1 << T
    return (b, T)


def make_blocks(kind, a, count):
    if kind == "loggap1":
        return [(2 + (j + 1).bit_length() - 1, 1) for j in range(count)]
    O = 0
    ts, ds = ([], [])
    for j in range(1, count + 2):
        ts.append((a**O * j - 1).bit_length())
        d = 2 + (j.bit_length() - 1) // 2
        ds.append(d)
        O += d
    return [(ds[j], ts[j + 1] - ts[j] - ds[j]) for j in range(count)]


def audit():
    for x, a, eta, orders in [
        (27, 3, 1, [7, 19, 27]),
        (6171, 3, 1, [8, 17]),
        (7, 5, 1, [11]),
        (17, 3, -1, [7]),
    ]:
        f, clock, _ = c.orbit_source(x, 64, a, eta)
        for n in orders:
            out = inspect(
                f, clock, n, a, (a - 2) * x + eta, f"actual{x}_{a}_{eta}", True, True
            )
            if (x, a, eta, n) == (6171, 3, 1, 8):
                check(
                    out["odd_value"] == 11 and out["strict_transverse_improvement"],
                    "out['odd_value'] == 11 and out['strict_transverse_improvement']",
                )
                check(
                    F(out["rawnu2"]) >= F(out["G"] ** 2) / F(out["projection2"]),
                    "F(out['rawnu2']) >= F(out['G'] ** 2) / F(out['projection2'])",
                )
            if (x, a, eta, n) == (27, 3, 1, 19):
                check(out["odd_value"] == 7, "out['odd_value'] == 7")
            if (x, a, eta, n) == (27, 3, 1, 27):
                check(out["odd_value"] == 3, "out['odd_value'] == 3")
            emit(out)
    f = [0, 4, 1, 4, 0]
    row = inspect(f, [0] * 5, 2, 3, 2, "cyclic_nonunit", full=True)
    check(row["odd_K"] == 15, "row['odd_K'] == 15")
    check(
        math.gcd(*(v for pair in row["images"] for v in pair)) == 1,
        "math.gcd(*(v for pair in row['images'] for v in pair)) == 1",
    )
    check(
        all((pair[0] % 5 == 0 for pair in row["images"])),
        "all((pair[0] % 5 == 0 for pair in row['images']))",
    )
    check(
        any((pair[1] % 5 for pair in row["images"])),
        "any((pair[1] % 5 for pair in row['images']))",
    )
    emit(row)


def formal():
    for kind, a, eta in [
        ("balanced", 3, 1),
        ("balanced", 5, 1),
        ("loggap1", 3, 1),
        ("loggap1", 3, -1),
        ("loggap1", 5, 1),
    ]:
        blocks = make_blocks(kind, a, 160)
        word = [b for d, g in blocks for b in [1] * d + [0] * g]
        f, clock = c.word_source(word, 96, eta)
        prev = None
        for T in (32, 64, 128, 256, 512):
            Y, _ = seed(word[:T], a, eta)
            if prev is not None:
                check(Y >= prev, "Y >= prev")
            emit(dict(name=f"residue_{kind}_{a}_{eta}", T=T, Y=Y, bits=Y.bit_length()))
            prev = Y
        fixed = (2**20 + 4 if a == 3 else 2**20 + 12) if kind == "balanced" else 28
        for n in (8, 12, 16, 24, 32):
            E = 2 * n + clock[n - 1]
            b, T = seed(word[: E + 32], a, eta)
            emit(inspect(f, clock, n, a, fixed, f"fixed_{kind}_{a}_{eta}"))
            emit(inspect(f, clock, n, a, b, f"prefix_{kind}_{a}_{eta}", True))


def hankel_shift(f, n, s):
    if n == 0:
        return 1
    return int(fmpz_mat([[f[s + i + j] for j in range(n)] for i in range(n)]).det())


def dj():
    for x, a, eta in [(27, 3, 1), (6171, 3, 1), (7, 5, 1), (17, 3, -1)]:
        f, clock, _ = c.orbit_source(x, 90, a, eta)
        for n in range(2, 31):
            A = hankel_shift(f, n + 1, 1) * hankel_shift(f, n - 1, 3)
            B = (
                hankel_shift(f, n, 1) * hankel_shift(f, n, 3)
                - hankel_shift(f, n, 2) ** 2
            )
            check(A == B, "A == B")
        emit(
            dict(
                name="desnanot_jacobi",
                seed=x,
                a=a,
                eta=eta,
                orders=[2, 30],
                passed=True,
            )
        )


def prefix():
    for x in (9, 27):
        original, clocks, _ = c.orbit_source(x, 100)
        for r, n in [(3, 12), (8, 16), (12, 24), (16, 32), (24, 48)]:
            A = original[: r + 1]
            B = 1 << clocks[r]
            check(sum(A) == B - 1, "sum(A) == B - 1")
            for ggap in (1, 4):
                z = -2 * ((1 << ggap) - 1)
                f = A + [0] * (2 * n + 1 - len(A))
                f[n], f[n + 1] = (B, -B * z)
                H = B + sum((k * A[k] * z ** (n - k) for k in range(1, r + 1)))
                expected = (-1) ** (n * (n - 1) // 2) * B ** (n - 1) * H
                check(
                    int(c.hankel(f, n)) == expected, "int(c.hankel(f, n)) == expected"
                )
                M = fmpz_mat(
                    [[f[k - l] for l in range(n + 1)] for k in range(n + 1, 2 * n)]
                )
                sn = M.snf()
                gcdmin = math.prod((abs(int(sn[i, i])) for i in range(n - 1)))
                check(c.odd(gcdmin) == 1, "c.odd(gcdmin) == 1")
                V = sum((k * A[k] * z ** (r - k) for k in range(1, r + 1)))
                X = F(2, 3)
                aval = sum((A[k] * X**k for k in range(1, r + 1)))
                D = sum((A[k] * z ** (r - k) for k in range(1, r + 1)))
                U = z**r * aval - D
                R = B * 3**r
                pr = R * U / H
                pn = R + z ** (n - r) * pr / (1 - z * X)
                T = sum(
                    (
                        A[k]
                        * sum(
                            (
                                z ** (l - k) * X**l if l >= k else F(X**l, z ** (k - l))
                                for l in range(1, k)
                            )
                        )
                        for k in range(1, r + 1)
                    )
                )
                p0 = (pn * aval + pr * z ** (n - r) * T) / B
                p = [p0]
                for l in range(1, r + 1):
                    dl = sum((A[k] * z ** (l - k) for k in range(1, l + 1)))
                    tl = sum(
                        (
                            min(l, k - 1) * A[k] * z ** (n + l - k - r)
                            for k in range(2, r + 1)
                        )
                    )
                    p.append(z**l * p0 - (pn * dl + pr * tl) / B)
                check(p[r] == pr, "p[r] == pr")
                p += [pr * z ** (l - r) for l in range(r + 1, n)] + [pn]
                conv = c.convolution(p, f, 2 * n)
                check(
                    all((conv[k] == 0 for k in range(n + 1, 2 * n))),
                    "all((conv[k] == 0 for k in range(n + 1, 2 * n)))",
                )
                u, v = c.image(p, conv[: n + 1], n, 3)
                check(
                    u == (1 << n) * R and v == u * (A[0] + aval),
                    "u == (1 << n) * R and v == u * (A[0] + aval)",
                )
                scale = 1 << max((c.v2(q.denominator) for q in p))
                cost = (
                    sum((abs(q) * 2**l * 3 ** (n - l) for l, q in enumerate(p))) * scale
                )
                emit(
                    dict(
                        name="prefix_reduction",
                        seed=x,
                        r=r,
                        n=n,
                        g=ggap,
                        J=clocks[r],
                        odd_gcd=c.odd(gcdmin),
                        V=V,
                        odd_H=c.odd(H),
                        log_cost_normalized=log(cost) - n * math.log2(3) - clocks[r],
                        even_lift_scale=scale,
                    )
                )


def jets():
    import itertools

    zeros = []
    count = 0
    for r in range(1, 8):
        for gaps in itertools.product(range(3), repeat=r):
            if gaps[-1] == 0:
                continue
            J = 0
            A = []
            for e in gaps:
                A.append((1 << J) * ((1 << e) - 1))
                J += e
            for g in (1, 2, 3):
                z = -2 * ((1 << g) - 1)
                V = sum((k * A[k - 1] * z ** (r - k) for k in range(1, r + 1)))
                count += 1
                if V == 0:
                    zeros.append(dict(r=r, gaps=gaps, g=g, A=A))
    check(count == 6558 and len(zeros) == 27, "complete specified finite jet search")
    emit(
        dict(
            name="prefix_jet_zeros",
            count=count,
            zeros=zeros[:20],
            total_zeros=len(zeros),
        )
    )


def packet_clock(f):
    J = 0
    clock = []
    for val in f:
        check(val % (1 << J) == 0, "val % (1 << J) == 0")
        x = val // (1 << J) + 1
        check(x & x - 1 == 0, "x & x - 1 == 0")
        J += x.bit_length() - 1
        clock.append(J)
    return clock


def zerojet():
    A = [0, 0, 3, 4]
    r = 3
    B = 8
    z = -2
    check(
        sum((k * A[k] * z ** (r - k) for k in range(1, r + 1))) == 0,
        "sum((k * A[k] * z ** (r - k) for k in range(1, r + 1))) == 0",
    )
    for n in (6, 8, 16, 24, 32):
        f = A + [0] * (2 * n + 1 - len(A))
        f[n], f[n + 1] = (B, -B * z)
        clock = packet_clock(f)
        for a, eta, Y in [(3, 1, 8), (3, -1, 8), (5, 1, 7)]:
            fs = [eta * t for t in f]
            row = inspect(fs, clock, n, a, Y, f"zerojet_{a}_{eta}")
            check(row["odd_K"] == 1, "row['odd_K'] == 1")
            if a == 3 and eta == 1 and n >= 16:
                check(
                    row["certificate"],
                    "zero-derivative positive-bank mismatch certificate",
                )
            p = [-1, 2, 8] + [0] * (n - 3) + [-32]
            conv = c.convolution(p, fs, 2 * n)
            check(
                all((conv[k] == 0 for k in range(n + 1, 2 * n))),
                "all((conv[k] == 0 for k in range(n + 1, 2 * n)))",
            )
            u, v = c.image(p, conv[: n + 1], n, a)
            cost = sum((abs(t) * 2**j * a ** (n - j) for j, t in enumerate(p)))
            row.update(
                sparse_image=[u, v],
                sparse_value=u * Y + v,
                sparse_cost=cost,
                sparse_normalized=log(cost) - n * math.log2(a) - clock[n - 1],
            )
            emit(row)


def overlap():
    for seedval in (9, 27):
        original, clocks, _ = c.orbit_source(seedval, 100)
        for n in (16, 24, 32, 48):
            r = 3 * n // 4
            A = original[: r + 1]
            B = 1 << clocks[r]
            z = -2
            f = A + [0] * (2 * n + 1 - len(A))
            f[n], f[n + 1] = (B, -B * z)
            clock = packet_clock(f)
            T = [
                [
                    sum(
                        (
                            A[k] * z ** (n + i - k - j)
                            for k in range(i + 1, r + 1)
                            if n + i - k >= j
                        )
                    )
                    for j in range(r)
                ]
                for i in range(r)
            ]
            schur = fmpz_mat(
                [[T[i][j] + (B if i == j else 0) for j in range(r)] for i in range(r)]
            )
            h = int(c.hankel(f, n))
            check(
                h == (-1) ** (n * (n - 1) // 2) * B ** (n - r) * int(schur.det()),
                "h == (-1) ** (n * (n - 1) // 2) * B ** (n - r) * int(schur.det())",
            )
            rank = fmpz_mat(T).rank()
            check(rank <= max(1, 2 * r - n), "rank <= max(1, 2 * r - n)")
            row = inspect(f, clock, n, 3, seedval + 1, f"overlap{seedval}")
            check(
                row["certificate"],
                "modified overlapping continuation excludes the proposed bank",
            )
            row.update(r=r, schur_rank=rank, schur_size=r)
            emit(row)
