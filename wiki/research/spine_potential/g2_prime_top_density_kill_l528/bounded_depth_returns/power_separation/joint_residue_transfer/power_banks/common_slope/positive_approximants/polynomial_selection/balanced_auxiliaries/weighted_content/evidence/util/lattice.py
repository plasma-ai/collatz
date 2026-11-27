"""Saturated source-zero cascade and exact periodic-prefix last minima."""

from util.checks import require
import json
import math
from math import gcd
from flint import fmpz_mat
from util.common import TMP, code_lcg, kernel_lattice, orbit


def rows(m):
    return [[int(m[i, j]) for j in range(m.ncols())] for i in range(m.nrows())]


def n1(v):
    return sum(map(abs, v))


def detgram(v):
    m = fmpz_mat(v)
    return int((m * m.transpose()).det())


def source_cascade():
    ys, e = orbit(1, 3, 2, 1, 280)
    h, N = (120, 121)
    w = [ys[h + 1 - i] for i in range(N)]
    ans = []
    for K in (70, 80, 90, 100, 110, 115, 118):
        C = [[e[k - i] for i in range(N)] for k in range(h + 1, h + K + 1)]
        L = rows(fmpz_mat(kernel_lattice(C, N)).lll())
        R = rows(fmpz_mat(kernel_lattice(C + [w], N)).lll())
        require("lattice:31: len(R) == len(L) - 1", len(R) == len(L) - 1)
        image = [sum((v * z for v, z in zip(row, w))) for row in L]
        require("lattice:33: gcd(*image) % 2 ** K == 0", gcd(*image) % 2**K == 0)
        new = [e[h + K + 1 - i] for i in range(N)]
        evaluations = [sum((v * z for v, z in zip(row, new))) for row in R]
        j = gcd(*evaluations)
        require("lattice:37: j > 0 and j % 2 == 0", j > 0 and j % 2 == 0)
        coeff_kernel = kernel_lattice([evaluations], len(R))
        Rnext = rows(fmpz_mat(coeff_kernel) * fmpz_mat(R))
        gram = fmpz_mat(R) * fmpz_mat(R).transpose()
        g = rows(gram)
        border = [rr + [t] for rr, t in zip(g, evaluations)] + [evaluations + [0]]
        projected_numerator = -int(fmpz_mat(border).det())
        require("lattice:45: projected_numerator > 0", projected_numerator > 0)
        require(
            "lattice:46: detgram(Rnext) * j ** 2 == projected_numerator",
            detgram(Rnext) * j**2 == projected_numerator,
        )
        require(
            "lattice:47: projected_numerator <= N * int(gram.det())",
            projected_numerator <= N * int(gram.det()),
        )
        ans.append(
            dict(
                h=h,
                K=K,
                contact_rank=len(L),
                source_zero_rank=len(R),
                min_returned_norm_bits=math.log2(min(map(n1, R))),
                max_returned_norm_bits=math.log2(max(map(n1, R))),
                next_defect_image_gcd=j,
                normalized_source_image_gcd=gcd(*image) // 2**K,
                determinant_step_bits=0.5
                * (math.log2(detgram(Rnext)) - math.log2(detgram(R))),
                projection_bound_bits=0.5 * math.log2(N) - math.log2(j),
            )
        )
    return ans


def periodic_last_minima(periods=(17, 31, 61, 127, 251, 503)):
    ans = []
    for P in periods:
        word = list(code_lcg(1, P))
        K = P - 1
        h = math.ceil(K / 0.8)
        e = (word * ((h + K + 2) // P + 1))[: h + K + 2]
        circulant = fmpz_mat([[e[1 + i + j] for j in range(P)] for i in range(P)])
        if not circulant.det():
            raise AssertionError(("singular periodic example", P))
        A = fmpz_mat([[e[k - i] for i in range(P)] for k in range(h + 1, h + K + 1)])
        vv, dim = A.nullspace()
        require("lattice:70: dim == 1", dim == 1)
        v = [int(vv[i, 0]) for i in range(P)]
        g = gcd(*v)
        v = [x // g for x in v]
        lam = n1(v)
        require("lattice:75: lam >= 2", lam >= 2)
        if P == 503:
            require(
                "exact literal-rate counterexample",
                lam * 9 ** (h + 1) > 8 ** (K + h + 1),
            )
        lifted = v + [0] * (h + 1 - P)
        C = [[e[k - i] for i in range(h + 1)] for k in range(h + 1, h + K + 1)]
        require(
            "lattice:82: all((sum((x * y for x, y in zip(rr, lifted))) == 0 for rr in C))",
            all((sum((x * y for x, y in zip(rr, lifted))) == 0 for rr in C)),
        )
        family = [lifted]
        for j in range(P, h + 1):
            vj = [0] * (h + 1)
            vj[j] = 1
            vj[j - P] = -1
            require(
                "lattice:88: all((sum((x * y for x, y in zip(rr, vj))) == 0 for rr in C))",
                all((sum((x * y for x, y in zip(rr, vj))) == 0 for rr in C)),
            )
            family.append(vj)
        require(
            "lattice:90: fmpz_mat(family).rank() == h + 1 - K",
            fmpz_mat(family).rank() == h + 1 - K,
        )
        ans.append(
            dict(
                period=P,
                h=h,
                K=K,
                rank=len(family),
                word=word,
                primitive_quotient=v,
                exact_last_l1_minimum=max(2, lam),
                last_bits=math.log2(max(2, lam)),
                short_independent_vectors=len(family) - 1,
                GE_threshold_without_source=7 * K - (h + 1) * math.log2(243 / 128),
            )
        )
    return ans


if __name__ == "__main__":
    out = {}
    for fn in (source_cascade, periodic_last_minima):
        value = fn()
        out[fn.__name__] = value
        (TMP / "lattice_repairs.json").write_text(json.dumps(out, indent=2))
        print(
            fn.__name__,
            json.dumps(
                [
                    {
                        k: v
                        for k, v in rec.items()
                        if k not in ("word", "primitive_quotient")
                    }
                    for rec in value
                ]
            ),
            flush=True,
        )
