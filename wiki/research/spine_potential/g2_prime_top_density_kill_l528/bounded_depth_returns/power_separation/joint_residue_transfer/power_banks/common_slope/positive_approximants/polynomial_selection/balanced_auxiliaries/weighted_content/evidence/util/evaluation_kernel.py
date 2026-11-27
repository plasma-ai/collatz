"""The contact lattice's real-evaluation kernel, with every tail charge paid."""

from util.checks import require
import json
from fractions import Fraction as F
from math import gcd
from flint import fmpz_mat
from util.common import TMP, orbit, kernel_lattice, code_lcg
from util.weighted_basis import matrix_rows, multiply, price, logq, run_case


def test(name, e, a, b, M, h, K, ys=None):
    T = [[e[h + j - i] for i in range(h)] for j in range(K + 1)]
    rank = fmpz_mat(T).rank()
    D = [[a * T[j][i] - b * T[j + 1][i] for i in range(h)] for j in range(K)]
    C = matrix_rows(fmpz_mat(kernel_lattice(D, h)).lll())
    out = []
    for gamma in C:
        vals = [sum((t * z for t, z in zip(row, gamma))) for row in T]
        require("evaluation_kernel:19: vals[0] % b ** K == 0", vals[0] % b**K == 0)
        t = vals[0] // b**K
        require(
            "evaluation_kernel:21: vals == [a ** j * b ** (K - j) * t for j in range(K + 1)]",
            vals == [a**j * b ** (K - j) * t for j in range(K + 1)],
        )
        beta = multiply([-b, a], gamma)
        total, value, tail, norm, q = price(beta, a, b, M, h, K, F(1))
        require("evaluation_kernel:24: q == 0 and value == 0", q == 0 and value == 0)
        require("evaluation_kernel:25: tail >= M * abs(t)", tail >= M * abs(t))
        Q = max(sum((z for z in beta if z > 0)), -sum((z for z in beta if z < 0)))
        require(
            "evaluation_kernel:27: Q >= (a - b) * a ** K * abs(t)",
            Q >= (a - b) * a**K * abs(t),
        )
        if ys is not None:
            S = sum((z * ys[h + 1 - i] for i, z in enumerate(beta)))
            require("evaluation_kernel:30: S == -M * b ** K * t", S == -M * b**K * t)
        out.append(
            dict(gamma=gamma, beta=beta, t=t, tail_bits=logq(tail), paid=tail < 1)
        )
    if rank == K + 1:
        require(
            "evaluation_kernel:33: len(C) == h - K and any((row['t'] for row in out))",
            len(C) == h - K and any((row["t"] for row in out)),
        )
    return dict(
        name=name,
        h=h,
        K=K,
        window_rank=rank,
        point_kernel_rank=len(C),
        t_image_gcd=gcd(*(row["t"] for row in out)),
        paid=sum((row["paid"] for row in out)),
        max_tail_bits=max((row["tail_bits"] for row in out)),
        records=out,
    )


def main():
    ys, e = orbit(1, 3, 2, 1, 180)
    rows = [test("T1_actual", e, 3, 2, 1, 60, 42, ys)]
    ys, e = orbit(2608289966896035103518189240573311, 243, 128, 115, 30)
    rows.append(test("GE_actual_root18", e, 243, 128, 115, 8, 4, ys))
    for a, b, M in ((243, 128, 115), (9, 8, 1), (2187, 2048, 1)):
        for name, e in [
            ("TM_formal", [i.bit_count() % 2 for i in range(150)]),
            ("LCG_formal", list(code_lcg(1, 150))),
        ]:
            rows.append(test(f"{name}_{a}_{b}", e, a, b, M, 60, 42))
    (TMP / "press_quotient.json").write_text(json.dumps(rows, indent=2))
    for row in rows:
        print({k: v for k, v in row.items() if k != "records"}, flush=True)
    rows = []
    ys, e = orbit(2608289966896035103518189240573311, 243, 128, 115, 30)
    for h, K in ((8, 7), (9, 7), (10, 7), (11, 6), (12, 5)):
        require("evaluation_kernel:57: h + K + 1 <= len(e)", h + K + 1 <= len(e))
        rows.append(
            run_case("GE_actual_long_guard", e, 243, 128, 115, h, K, F(ys[0] + 1), ys)
        )
    (TMP / "press_ge_guard.json").write_text(json.dumps(rows, indent=2))
    for row in rows:
        print(
            {
                k: {kk: vv for kk, vv in v.items() if kk != "records"}
                if isinstance(v, dict)
                else v
                for k, v in row.items()
            },
            flush=True,
        )


if __name__ == "__main__":
    main()
