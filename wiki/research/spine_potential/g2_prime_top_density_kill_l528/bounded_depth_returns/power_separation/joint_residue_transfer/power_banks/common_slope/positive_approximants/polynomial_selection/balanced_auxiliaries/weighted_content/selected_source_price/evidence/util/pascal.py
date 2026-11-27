"""Full primitive Pascal quotient, eligibility and complete-basis rounding.

The d=1 columns are an integral section. All higher-order representation
relations have an explicit short complete basis; only the intrinsic
first-difference kernel requires HNF/LLL. No average-minimum heuristic.
"""

from checks import require
import json
import random
import sys
from fractions import Fraction as Q
from math import ceil, comb, gcd, isqrt, log, log2
from flint import fmpz_mat, fmpq_mat, fmpq
from arithmetic import kernel_lattice
from positive_tools import lp
from arithmetic import dot, rows, orbit, Case
from positive_tools import exact_positive_kernel


def qmat(A):
    return fmpq_mat(
        [[fmpq(Q(x).numerator, Q(x).denominator) for x in row] for row in A]
    )


def qlist(A):
    return [Q(int(x.p), int(x.q)) for x in A.entries()]


def price_log(x):
    return log(x.numerator) - log(x.denominator) if x else None


def price_intrinsic(Z, h, K, a, b, M, C):
    """Select a nonzero source row directly; no positive-margin rounding."""
    r = Q(a, b)
    c = Q(M, a - b)
    costs = []
    nz = []
    for z in Z:
        require("gcd(*z) == 1", gcd(*z) == 1)
        ac = list(reversed(z))
        B = ac + [0]
        for j, x in enumerate(ac):
            B[j + 1] -= x
        require("gcd(*B) == 1 and sum(B) == 0", gcd(*B) == 1 and sum(B) == 0)
        unit_value = r ** (h + 1) * abs(sum((B[i] / r**i for i in range(h + 1)))) / b**K
        tail = c * Q(sum(map(abs, B)), 2) / a**K
        size = sum(map(abs, z))
        require(
            "unit_value <= Q(size) * (r - 1) * r ** h / b ** K",
            unit_value <= Q(size) * (r - 1) * r**h / b**K,
        )
        require("tail <= c * size / a ** K", tail <= c * size / a**K)
        costs.append((unit_value, tail, size))
        if C:
            S = dot(B, C.src(h))
            require("S % b ** K == 0", S % b**K == 0)
            price, value, other = C.price(B, h, K)
            require(
                "value == C.xi * unit_value and other == tail and (price >= Q(abs(S), b ** K))",
                value == C.xi * unit_value
                and other == tail
                and (price >= Q(abs(S), b**K)),
            )
            if S:
                nz.append((price, S // b**K, B, unit_value, tail))
    out = dict(
        intrinsic_max_l1=max((x[2] for x in costs), default=0),
        intrinsic_basis_rank=len(Z),
        max_unit_xi_cost_log=price_log(max((x + y for x, y, _ in costs), default=Q(0))),
    )
    if C:
        out["intrinsic_nonzero_source_rows"] = len(nz)
        if nz:
            price, u, B, value, tail = min(nz, key=lambda x: x[0])
            out.update(
                intrinsic_selected_charge=str(u),
                intrinsic_selected_beta=B,
                intrinsic_selected_price=str(price),
                intrinsic_selected_excess=str(price - abs(u)),
                intrinsic_selected_price_log=price_log(price),
                intrinsic_selected_value_log=price_log(C.xi * value),
                intrinsic_selected_tail_log=price_log(tail),
            )
    return out


def run(name, e, h, K, D, a, b, M, C=None):
    require("len(e) >= h + K + 1", len(e) >= h + K + 1)
    r = Q(a, b)
    c = Q(M, a - b)
    tags = [(m, 1) for m in range(1, h + 1)]
    projection = []
    for d in range(2, D + 1):
        for m in range(1, h + 2 - d):
            if C:
                eligible = (
                    sum(
                        ((-1) ** i * comb(d, i) * C.ys[m + d - i] for i in range(d + 1))
                    )
                    > 0
                )
            else:
                eligible = r**m * (r - 1) ** d > c * 2 ** (d - 1)
            if not eligible:
                continue
            tags.append((m, d))
            p = [0] * h
            for i in range(d):
                p[m + d - 2 - i] = (-1) ** i * comb(d - 1, i)
            projection.append(p)
    H = [[e[m + 1 + k] - e[m + k] for m in range(1, h + 1)] for k in range(K)]
    intrinsic = rows(fmpz_mat(kernel_lattice(H, h)).lll())
    priced = price_intrinsic(intrinsic, h, K, a, b, M, C)
    A = [row + [dot(row, p) for p in projection] for row in H]
    n = len(tags)
    require("n == h + len(projection)", n == h + len(projection))
    require(
        "all((A[k][j] == sum(((-1) ** i * comb(d, i) * e[m + d + k - i] for i in range(d + 1))) for j, (m, d) in enumerate(tags) for k in range(K)))",
        all(
            (
                A[k][j]
                == sum(
                    ((-1) ** i * comb(d, i) * e[m + d + k - i] for i in range(d + 1))
                )
                for j, (m, d) in enumerate(tags)
                for k in range(K)
            )
        ),
    )
    ans = lp(
        [0] * n + [-1],
        [row + [0] for row in A] + [[1] * n + [0]],
        [0] * K + [1],
        [[-int(i == j) for j in range(n)] + [1] for i in range(n)],
        [0] * n,
    )
    out = dict(
        name=name,
        a=a,
        b=b,
        M=M,
        h=h,
        K=K,
        D=D,
        columns=n,
        eligible_orders=sorted(set((d for m, d in tags))),
        **priced,
    )
    if not ans.success or ans.x[-1] <= 1e-10:
        co, sep = exact_positive_kernel(A)
        if co is not None and C:
            require(
                "priced['intrinsic_nonzero_source_rows'] > 0",
                priced["intrinsic_nonzero_source_rows"] > 0,
            )
        out.update(
            status="proper_face" if co is not None else "separator",
            min_separator=min(
                (dot(sep, [row[j] for row in A]) for j in range(n)), default=0
            )
            if sep
            else None,
            separator=sep,
            vertex_mass=sum(co) if co else None,
        )
        return out
    v = [Q(str(float(x))) for x in ans.x[:n]]
    Hr, rank = qmat(H).rref()
    pivots = [next((j for j in range(h) if Hr[i, j])) for i in range(rank)]
    Zc = qmat([[row[j] for j in pivots] for row in H])
    resid = qmat([[dot(row, v)] for row in A])
    correction = (Zc.transpose() * Zc).solve(-Zc.transpose() * resid)
    for j, x in zip(pivots, qlist(correction)):
        v[j] += x
    require(
        "min(v) > 0 and all((dot(row, v) == 0 for row in A))",
        min(v) > 0 and all((dot(row, v) == 0 for row in A)),
    )
    total = sum(v)
    v = [x / total for x in v]
    delta = min(v)
    require("len(intrinsic) == h - rank", len(intrinsic) == h - rank)
    if C:
        require(
            "priced['intrinsic_nonzero_source_rows'] > 0",
            priced["intrinsic_nonzero_source_rows"] > 0,
        )
    require(
        "all((dot(row, z) == 0 for row in H for z in intrinsic))",
        all((dot(row, z) == 0 for row in H for z in intrinsic)),
    )
    av = [
        v[i] + sum((v[h + j] * p[i] for j, p in enumerate(projection)))
        for i in range(h)
    ]
    Z = qmat(intrinsic)
    avm = qmat([[x] for x in av])
    alpha = (Z * Z.transpose()).solve(Z * avm)
    require("Z.transpose() * alpha == avm", Z.transpose() * alpha == avm)
    E = [
        Q(sum((abs(z[i]) for z in intrinsic)) + sum((abs(p[i]) for p in projection)), 2)
        for i in range(h)
    ] + [Q(1, 2)] * len(projection)
    scale = int(max((x / y for x, y in zip(E, v)))) + 1
    alpha_rounded = [round(scale * x) for x in qlist(alpha)]
    high = [round(scale * x) for x in v[h:]]
    low = [
        sum((z[i] * t for z, t in zip(intrinsic, alpha_rounded)))
        - sum((t * p[i] for t, p in zip(high, projection)))
        for i in range(h)
    ]
    coeff = low + high
    require(
        "min(coeff) > 0 and all((dot(row, coeff) == 0 for row in A))",
        min(coeff) > 0 and all((dot(row, coeff) == 0 for row in A)),
    )
    intrinsic_mass = sum((sum(map(abs, z)) for z in intrinsic))
    representation_mass = sum((1 + sum(map(abs, p)) for p in projection))
    mass = intrinsic_mass + representation_mass
    bound = 1 + Q(mass, 2) * (1 + 1 / delta)
    require("sum(coeff) <= bound", sum(coeff) <= bound)
    ac = [
        low[i] + sum((high[j] * p[i] for j, p in enumerate(projection)))
        for i in range(h)
    ]
    ac = list(reversed(ac))
    B = ac + [0]
    for j, x in enumerate(ac):
        B[j + 1] -= x
    bg = gcd(*B)
    require("bg == gcd(*ac) and bg > 0", bg == gcd(*ac) and bg > 0)
    B = [x // bg for x in B]
    require(
        "all((sum((B[i] * e[nn - i] for i in range(h + 1))) == 0 for nn in range(h + 1, h + K + 1)))",
        all(
            (
                sum((B[i] * e[nn - i] for i in range(h + 1))) == 0
                for nn in range(h + 1, h + K + 1)
            )
        ),
    )
    val = r ** (h + 1) * sum((B[i] / r**i for i in range(h + 1)))
    require("val > 0", val > 0)
    norm = sum(map(abs, B)) // 2
    out.update(
        status="full_positive_face",
        intrinsic_rank=len(intrinsic),
        representation_rank=len(projection),
        intrinsic_mass=intrinsic_mass,
        representation_mass=representation_mass,
        full_basis_mass=mass,
        log_delta=price_log(delta),
        raw_H=sum(coeff),
        logH=log(sum(coeff)),
        primitive_polynomial_gcd=bg,
        primitive_Q=norm,
        word_value_margin=(K * log(b) - price_log(val)) / K,
        first_difference_coefficient_l1=sum(map(abs, ac)) // bg,
    )
    if C:
        S = dot(B, C.src(h))
        require("S > 0 and S % b ** K == 0", S > 0 and S % b**K == 0)
        price, value, tail = C.price(B, h, K)
        charge = Q(S, b**K)
        require("price >= charge", price >= charge)
        out.update(
            charge=str(charge),
            log_price=price_log(price),
            value_log=price_log(value),
            tail_log=price_log(tail),
        )
    return out


if __name__ == "__main__":
    N = 600
    rng = random.Random(11078)
    words = dict(
        squares=[isqrt(n + 2) - isqrt(n + 1) for n in range(N)],
        random=[rng.randrange(2) for _ in range(N)],
    )
    if len(sys.argv) == 1 or sys.argv[1] == "formal":
        for name, e in words.items():
            for K in (20, 40, 80):
                for a, b, M in ((243, 128, 115), (9, 8, 1), (2187, 2048, 1)):
                    print(
                        json.dumps(run(name, e, 2 * K, K, ceil(log2(K + 1)), a, b, M)),
                        flush=True,
                    )
    else:
        y0 = 2608289966896035103518189240573311
        ys, e = orbit(y0, 243, 128, 115, 30)
        require("len(e) == 18", len(e) == 18)
        C = Case("GE_original", e, ys, 243, 128, 115, Q(y0 + 1))
        for h, K in ((8, 4), (8, 7), (9, 7), (10, 7), (11, 6), (12, 5)):
            print(
                json.dumps(run(C.name, e, h, K, ceil(log2(K + 1)), 243, 128, 115, C)),
                flush=True,
            )
        ys, e = orbit(1, 3, 2, 1, 250)
        xi = (
            1
            + Q(1, 3) * sum((v * Q(2, 3) ** j for j, v in enumerate(e)))
            + Q(2, 3) ** len(e)
        )
        C = Case("T1_original", e, ys, 3, 2, 1, xi)
        for K in (70, 80, 90, 100, 110, 115, 118):
            print(
                json.dumps(run(C.name, e, 120, K, ceil(log2(K + 1)), 3, 2, 1, C)),
                flush=True,
            )
