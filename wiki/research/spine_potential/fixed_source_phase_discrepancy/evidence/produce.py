"""Optional discovery of a joint-budget four-step corrector.

Run from the repository root with --source M --horizon H. Dependencies:
NumPy, SciPy and SymPy from the project environment. HiGHS uses one thread.
The output is a proposed witness in ignored output/ or the explicit --output
path, never an evidence receipt. The retained assets are checked separately
by main.py using integer and rational arithmetic alone. Runtime grows with
source bit length and horizon; small examples take seconds.

Joint Jensen price for an ordered block corrector.

Choose one certified root |alpha_P|<=rho_P<R for each distinct factor P.
Rational w_P satisfies w_P*log(2)<=log(R/rho_P), hence for every binary B,
 sum_P w_P*v_P(B)*log(2) <= log(1/(1-R)).
Negative coefficients c_P >= -M*w_P are therefore paid jointly, independently
of how many factors the horizon introduces. R is fixed throughout each test.
"""

import argparse
import json
import math
from functools import lru_cache
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

from util import block_search as phase

base = phase.base
Q = base.Q
LOG2 = math.log(2)


@lru_cache(None)
def weight(p, R):
    data = base.bound_factor(p)
    if data["cyclotomic"]:
        return Q(0)
    rho = Q(data["rho"])
    if rho >= R:
        return Q(0)
    ratio = R / rho
    den = 1024
    num = math.floor(den * math.log2(float(ratio)))
    power = ratio**den
    while Q(2) ** num > power:
        num -= 1
    while Q(2) ** (num + 1) <= power:
        num += 1
    base.require(Q(2) ** num <= power, "joint Jensen dyadic weight")
    return Q(num, den)


def solve(m, H, R, stride=4, mult=3, constant=1):
    xs = base.states(m, H, mult, constant)
    names, kinds, info, exact, vec = phase.feature_data(xs)
    ws = []
    for j, p in enumerate(names):
        w = weight(p, R)
        ws.append(w)
        if kinds[j] == "bounded" and w == 0:
            kinds[j] = "positive"
    neg = [j for j, k in enumerate(kinds) if k != "positive"]
    starts = list(range(0, len(xs) - stride, stride))
    delta = vec[np.array(starts) + stride] - vec[np.array(starts)]
    clock = np.array([math.log((u + stride + 1) / (u + 1)) for u in starts])
    # a,b, positive feature costs, negative costs, gamma+,gamma-,M.
    matrix = np.column_stack(
        [
            delta,
            -delta[:, np.array(neg, dtype=int) + 2],
            clock,
            clock,
            np.zeros(len(starts)),
        ]
    )
    rhs = np.array(
        [
            clock[j]
            - (
                sum(xx & 1 for xx in xs[u : u + stride]) * math.log(mult)
                - stride * LOG2
            )
            for j, u in enumerate(starts)
        ]
    )
    size = matrix.shape[1]
    caps = []
    # Uniform bound on positive costs, a,b, and the two logarithmic prices.
    for j in list(range(2 + len(names))) + [size - 3, size - 2]:
        row = np.zeros(size)
        row[j] = 1
        row[-1] = -1
        caps.append(row)
    for j, i in enumerate(neg):
        row = np.zeros(size)
        row[2 + len(names) + j] = 1
        if kinds[i] == "bounded":
            row[-1] = -float(ws[i])
        else:
            row[-3 if kinds[i] == "plus" else -2] = -1
        caps.append(row)
    objective = np.zeros(size)
    objective[-1] = 1
    lp = linprog(
        objective,
        A_ub=np.vstack([matrix, *caps]),
        b_ub=np.concatenate([rhs - 0.002, np.zeros(len(caps))]),
        bounds=[(0, None)] * size,
        method="highs",
        options={"threads": 1},
    )
    row = {
        "source": m,
        "horizon": H,
        "live_edges": len(xs) - 1,
        "stride": stride,
        "radius": str(R),
        "multiplier": mult,
        "constant": constant,
        "factors": len(names),
        "eligible_root_factors": sum(w > 0 for w in ws),
        "status": lp.message,
    }
    if lp.success:
        co = lp.x[: 2 + len(names)].copy()
        for i, c in zip(neg, lp.x[2 + len(names) : -3]):
            co[i + 2] -= c
        row["M"] = float(lp.x[-1])
        row["gamma_plus_minus"] = lp.x[-3:-1].tolist()
        row["factor_polynomials"] = [list(p) for p in names]
        row["factor_info"] = info
        row["joint_weights"] = [str(w) for w in ws]
        row["a_b_factor_coefficients"] = co.tolist()
        row["raw_max_residual"] = float(np.max(matrix @ lp.x - rhs))
        ok = False
        for den in [1000, 10000, 100000]:
            rounded = [round(float(v) * den) for v in co]
            gammas = [math.ceil(float(g) * den) for g in lp.x[-3:-1]]
            for j, kind in enumerate(kinds):
                if kind in ["plus", "minus"]:
                    idx = 0 if kind == "plus" else 1
                    gammas[idx] = max(gammas[idx], -rounded[j + 2])
            M = Q(max(0, *rounded[:2], *gammas), den)
            for j, kind in enumerate(kinds):
                c = Q(rounded[j + 2], den)
                if c > 0:
                    M = max(M, c)
                elif kind == "bounded":
                    M = max(M, -c / ws[j])
            ok, failed = phase.verify(
                xs, rounded, gammas, den, info, exact, mult, stride
            )
            if ok:
                row["exact_denominator"] = den
                row["exact_numerators"] = rounded
                row["exact_gammas"] = gammas
                row["exact_M"] = str(M)
                row["exact_blocks_passed"] = len(starts)
                base.require(
                    all(
                        rounded[j + 2] >= 0
                        for j, k in enumerate(kinds)
                        if k == "positive"
                    ),
                    "negative root charges stay in the fixed disk",
                )
                selected = [
                    base.sp.Poly(sum(c * base.t**j for j, c in enumerate(p)), base.t)
                    for p, c, k in zip(names, rounded[2:], kinds)
                    if c < 0 and k == "bounded"
                ]
                for j, p in enumerate(selected):
                    for q in selected[:j]:
                        base.require(
                            base.sp.gcd(p, q).degree() == 0,
                            "joint Jensen roots are distinct",
                        )
                break
        row["exact_rational_certificate"] = ok
    print(
        json.dumps(
            {
                k: v
                for k, v in row.items()
                if k
                not in [
                    "a_b_factor_coefficients",
                    "factor_polynomials",
                    "factor_info",
                    "joint_weights",
                    "exact_numerators",
                ]
            }
        ),
        flush=True,
    )
    return row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=int, required=True)
    parser.add_argument("--horizon", type=int, required=True)
    parser.add_argument("--radius", default="9/10")
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).resolve().parent
        / "output"
        / "joint_root_candidate.json",
    )
    args = parser.parse_args()
    radius = Q(args.radius)
    if args.source <= 0 or args.horizon <= 0 or not 0 < radius < 1:
        parser.error(
            "source and horizon must be positive, and radius must lie in (0,1)"
        )
    if len(base.states(args.source, args.horizon)) <= 4:
        parser.error("this discovery problem needs at least one live four-step block")
    row = solve(args.source, args.horizon, radius)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(row, indent=2) + "\n")
    if not row.get("exact_rational_certificate"):
        raise SystemExit(
            "No exact finite certificate was obtained; the output is a diagnostic only."
        )
    print("Exact finite candidate written to", args.output)


if __name__ == "__main__":
    main()
