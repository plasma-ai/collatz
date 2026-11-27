"""Complete quotient ledgers, deterministic positive rounding and price gaps."""

import json
from fractions import Fraction as F
from math import gcd
from pathlib import Path

from flint import fmpq, fmpq_mat, fmpz_mat

from checks import require
from positive_witnesses import cases
from lattice import Case, dot, kernel_lattice, ledger_row, orbit, rows

ASSETS = Path(__file__).resolve().parents[1] / "assets"


def fixed_ledgers():
    data = cases()
    cuts = [("T1_actual", 120, k) for k in (70, 80, 90, 100, 110, 115, 118)]
    cuts += [
        ("GE_actual", h, k)
        for h, k in ((8, 4), (8, 7), (9, 7), (10, 7), (11, 6), (12, 5))
    ]
    cuts += [("nested_GE", h, k) for h, k in ((126, 100), (126, 120), (127, 125))]
    for name, h, k in cuts:
        record = ledger_row(data[name], h, k)
        require("complete rank-two quotient index", record["D2_equals_M_t0_gq"])
        require("complete source altitude", record["covol_identity"])
        print(json.dumps(record))
    require("fixed-source ledger coverage", len(cuts) == 16)


def rounding():
    # An exact positive witness supplies v. This independently tests rounding;
    # it does not replay a numerical search for the widest positive margin.
    data = cases()
    records = []
    for filename in (
        "positive_rounding.jsonl",
        "higher_rounding.jsonl",
        "positive_faces.jsonl",
    ):
        records.extend(
            json.loads(line) for line in (ASSETS / filename).read_text().splitlines()
        )
    count = 0
    for row in records:
        if "beta" not in row:
            continue
        C = data[row["case"]]
        h, K = row["h"], row["K"]
        factor = row.get("factor", [1, -1])
        degree = len(factor) - 1
        B = row["beta"]
        coef = []
        for j in range(h - degree + 1):
            coef.append(
                B[j]
                - sum(factor[k] * coef[j - k] for k in range(1, min(degree, j) + 1))
            )
        support = [i for i, z in enumerate(coef) if z > 0]
        require("positive support nonempty", support)
        D = [
            [sum(f * C.e[n - j - k] for k, f in enumerate(factor)) for j in support]
            for n in range(h + 1, h + K + 1)
        ]
        L = rows(fmpz_mat(kernel_lattice(D, len(support))).lll())
        require(
            "full primitive kernel content", gcd(*(abs(x) for z in L for x in z)) == 1
        )
        mass = sum(coef)
        v = [F(coef[i], mass) for i in support]
        A = fmpq_mat(L)
        vf = fmpq_mat(len(v), 1, [fmpq(x.numerator, x.denominator) for x in v])
        alpha = (A * A.transpose()).solve(A * vf)
        require("exact positive point in kernel", A.transpose() * alpha == vf)
        E = [F(sum(abs(z[i]) for z in L), 2) for i in range(len(support))]
        scale = int(max(e / x for e, x in zip(E, v))) + 1
        aa = [F(int(alpha[i, 0].p), int(alpha[i, 0].q)) for i in range(len(L))]
        rounded = [round(scale * x) for x in aa]
        out = [sum(z[i] * m for z, m in zip(L, rounded)) for i in range(len(support))]
        require("rounding stays strictly positive", min(out) > 0)
        require("rounding preserves all contacts", all(dot(z, out) == 0 for z in D))
        Bmass = sum(sum(map(abs, z)) for z in L)
        bound = 1 + F(Bmass, 2) * (1 + 1 / min(v))
        require(
            "full primitive basis and margin cost", sum(out) <= scale + sum(E) <= bound
        )
        refund = gcd(*out)
        primitive = [z // refund for z in out]
        require("complete positive content division", gcd(*primitive) == 1)
        product = [0] * (h + 1)
        for j, z in zip(support, primitive):
            for k, f in enumerate(factor):
                product[j + k] += z * f
        require("unit-constant factor preserves primitive content", gcd(*product) == 1)
        u = F(dot(product, C.src(h)), C.b**K)
        require(
            "rounded source remains a positive integer", u.denominator == 1 and u > 0
        )
        require("rounded full price is paid honestly", C.price(product, h, K)[0] >= u)
        count += 1
    require("rounding covers lower and higher differences and faces", count == 18)
    print(json.dumps({"exact_rounding_checks": count}))


def gap_identity():
    count = 0
    for filename in (
        "quotient_lifts.jsonl",
        "positive_difference.jsonl",
        "positive_rounding.jsonl",
    ):
        for line in (ASSETS / filename).read_text().splitlines():
            row = json.loads(line)
            if "beta" not in row:
                continue
            if row["case"] == "T1_actual":
                a, b, M, y0, L = 3, 2, 1, 1, 250
            elif row["case"] == "GE_actual":
                a, b, M, y0, L = 243, 128, 115, 2608289966896035103518189240573311, 30
            elif row["case"] == "five_complete":
                a, b, M, y0, L = 5, 2, 1, 1, 80
            else:
                continue
            ys, e = orbit(y0, a, b, M, L)
            x = F(b, a)
            c = F(M, a - b)
            # Formal zero continuation checks the real identity only.
            xi = F(y0) + F(M, a) * sum(z * x**j for j, z in enumerate(e))
            C = Case(row["case"], e, ys, a, b, M, xi)
            h, K = row["h"], row["K"]
            ell = h + K + 1
            beta = row["beta"]
            u = F(dot(beta, C.src(h)), b**K)
            require("gap witness nonzero", u != 0)
            sign = 1 if u > 0 else -1
            z = [sign * v for v in beta]
            q = C.q(beta, h)
            Q = max(sum(v for v in beta if v > 0), -sum(v for v in beta if v < 0))
            tau = [
                F(M, a)
                * sum(e[j] * x ** (j - (ell - i)) for j in range(ell - i, len(e)))
                for i in range(h + 1)
            ]
            require(
                "all formal tails have the stated range", all(0 <= v <= c for v in tau)
            )
            negative = -sum(v for v in z if v < 0)
            tailgap = (
                c * (Q - negative)
                + sum(v * t for v, t in zip(z, tau) if v > 0)
                + sum(-v * (c - t) for v, t in zip(z, tau) if v < 0)
            )
            opposite = xi * a * (abs(q) - sign * q) / F(b) ** ell
            gap = opposite + tailgap / F(a) ** K
            require(
                "exact nonnegative full-price gap",
                gap == C.price(beta, h, K)[0] - abs(u) and gap >= 0,
            )
            count += 1
    require("full price-gap witness coverage", count == 41)
    print(json.dumps({"price_gap_checks": count}))


def main():
    fixed_ledgers()
    rounding()
    gap_identity()
