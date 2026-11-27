"""Paid source-zero and constrained weighted contact-lattice first tests.

All reported prices are exact rational upper bounds.  A returned LLL family
is an integer basis, never a claim about exact successive minima.
"""

from util.checks import require
import json
import math
from fractions import Fraction as F
from math import comb, gcd
from flint import fmpz_mat
from util.common import TMP, kernel_lattice, orbit, code_lcg


def matrix_rows(m):
    return [[int(m[i, j]) for j in range(m.ncols())] for i in range(m.nrows())]


def logq(t):
    return math.log2(t.numerator) - math.log2(t.denominator) if t > 0 else None


def multiply(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def price(beta, a, b, M, h, K, xi):
    q = sum((t * a ** (h - i) * b**i for i, t in enumerate(beta)))
    norm = sum(map(abs, beta))
    Q = max(sum((t for t in beta if t > 0)), -sum((t for t in beta if t < 0)))
    value = xi * a * abs(q) / b ** (h + K + 1)
    tail = F(M * Q, (a - b) * a**K)
    return (value + tail, value, tail, norm, q)


def weighted_basis(L, a, b, M, h, K, xi):
    ratio = xi * (a - b) * a ** (K + 1) / (M * b ** (h + K + 1))
    den, num = (ratio.denominator, ratio.numerator)
    lifted = [
        [den * z for z in beta]
        + [num * sum((z * a ** (h - i) * b**i for i, z in enumerate(beta)))]
        for beta in L
    ]
    reduced = matrix_rows(fmpz_mat(lifted).lll())
    out = []
    for row in reduced:
        require(
            "weighted_basis:52: all((z % den == 0 for z in row[:-1]))",
            all((z % den == 0 for z in row[:-1])),
        )
        beta = [z // den for z in row[:-1]]
        require(
            "weighted_basis:54: row[-1] == num * sum((z * a ** (h - i) * b ** i for i, z in enumerate(beta)))",
            row[-1] == num * sum((z * a ** (h - i) * b**i for i, z in enumerate(beta))),
        )
        require("weighted_basis:55: gcd(*beta) == 1", gcd(*beta) == 1)
        out.append(beta)
    require(
        "weighted_basis:57: fmpz_mat(out).rank() == len(L)",
        fmpz_mat(out).rank() == len(L),
    )
    return out


def run_case(name, e, a, b, M, h, K, xi, ys=None, v=0):
    N, d = (h + 1, h - v)
    factor = [(-1) ** i * comb(v, i) for i in range(v + 1)]
    original = [[e[k - i] for i in range(N)] for k in range(h + 1, h + K + 1)]
    C = [
        [sum((factor[j] * row[i + j] for j in range(v + 1))) for i in range(d + 1)]
        for row in original
    ]
    Lc = kernel_lattice(C, d + 1)
    L = [multiply(factor, z) for z in Lc]
    if not L:
        return dict(name=name, h=h, K=K, v=v, rank=0)
    plain = matrix_rows(fmpz_mat(L).lll())
    weighted = weighted_basis(L, a, b, M, h, K, xi)
    rec = dict(name=name, h=h, K=K, v=v, rank=len(L))
    if ys is not None:
        w = [ys[h + 1 - i] for i in range(N)]
        rec["source_image_rank"] = int(
            any((sum((z * wi for z, wi in zip(row, w))) for row in L))
        )
    for label, basis in [("plain", plain), ("weighted", weighted)]:
        records = []
        for beta in basis:
            require(
                "weighted_basis:80: all((sum((z * t for z, t in zip(beta, row))) == 0 for row in original))",
                all((sum((z * t for z, t in zip(beta, row))) == 0 for row in original)),
            )
            total, value, tail, norm, q = price(beta, a, b, M, h, K, xi)
            rr = dict(
                total_log2=logq(total),
                value_log2=logq(value),
                tail_log2=logq(tail),
                norm_log2=math.log2(norm),
                q=q,
                beta=beta,
                paid=total < 1,
            )
            if ys is not None:
                S = sum((z * wi for z, wi in zip(beta, w)))
                require("weighted_basis:87: S % b ** K == 0", S % b**K == 0)
                require(
                    "weighted_basis:88: total >= F(abs(S), b ** K)",
                    total >= F(abs(S), b**K),
                )
                if total < 1:
                    require("weighted_basis:90: S == 0", S == 0)
                rr["source_charge"] = S // b**K
            records.append(rr)
        rec[label] = dict(
            max_price_bits=max((rr["total_log2"] for rr in records)),
            paid=sum((rr["paid"] for rr in records)),
            nonzero_charges=sum((bool(rr.get("source_charge")) for rr in records)),
            records=records,
        )
    return rec


def main():
    allrows = []
    ys, e = orbit(1, 3, 2, 1, 300)
    xi = (
        F(ys[0])
        + F(1, 3) * sum((e[j] * F(2, 3) ** j for j in range(len(e))))
        + F(2, 3) ** len(e)
    )
    for h, K in ((40, 32), (80, 64), (120, 96)):
        allrows.append(run_case("T1_actual", e, 3, 2, 1, h, K, xi, ys))
        save(allrows)
    for v in (0, 2, 4, 8, 12):
        allrows.append(run_case("T1_filter_actual", e, 3, 2, 1, 60, 42, xi, ys, v))
        save(allrows)
    for name, code in [
        ("TM_formal", [j.bit_count() % 2 for j in range(150)]),
        ("LCG_formal", list(code_lcg(1, 150))),
    ]:
        for a, b, M in ((243, 128, 115), (9, 8, 1), (2187, 2048, 1)):
            for v in (0, 4, 12):
                allrows.append(
                    run_case(name + f"_{a}_{b}", code, a, b, M, 60, 42, F(2), None, v)
                )
                save(allrows)
    ge_y, ge_e = orbit(2608289966896035103518189240573311, 243, 128, 115, 30)
    ge_xi = F(ge_y[0] + 1)
    for v in (0, 1, 2):
        allrows.append(
            run_case("GE_actual_root18", ge_e, 243, 128, 115, 8, 4, ge_xi, ge_y, v)
        )
        save(allrows)


def save(rows):
    (TMP / "press_weighted.json").write_text(json.dumps(rows, indent=2))
    rec = rows[-1]
    print(
        {
            k: {kk: vv for kk, vv in v.items() if kk != "records"}
            if isinstance(v, dict)
            else v
            for k, v in rec.items()
        },
        flush=True,
    )


if __name__ == "__main__":
    main()
