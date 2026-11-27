"""Optional finite-window diagnostics for orbit logarithmic mass and parity counts.

These experiments use actual finite histories. A finite pd-window label is
not a certification of the infinite pd condition. Frequencies over a finite
population are not independence along one orbit. Quadrature values and a
grid-doubling comparison are diagnostics, not certified enclosures.

Run with --kind windows or --kind logmass. --quick restricts to small declared
controls; otherwise the full declared finite domains are used. Optional
--outdir writes recomputed JSON to explicit working storage. There are no
external inputs, cached successes, or default output artifacts. Dependencies
are NumPy and the standard library. Use one thread and the memory wrapper.
"""
import argparse
import json
import math
import os
from pathlib import Path

for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
            "VECLIB_MAXIMUM_THREADS"):
    os.environ[key] = "1"
import numpy as np

def T(x, a, c):
    return x // 2 if x % 2 == 0 else (a * x + c) // 2

def orbit(n, a, c, N):
    xs = [n]
    for _ in range(N - 1):
        xs.append(T(xs[-1], a, c))
    return xs

def depth(x):
    y, d = x + 1, 0
    while y % 2 == 0:
        y //= 2; d += 1
    return d

def finite_pd_times(xs, horizon):
    ds = [depth(x) for x in xs]
    out = []
    for k in range(len(xs) - horizon):
        if all(ds[k + h] <= ds[k] + (2 * h) // 3 for h in range(horizon)):
            out.append(k)
    return ds, out

def next_pow2(m):
    p = 1
    while p < m:
        p *= 2
    return p

def logmass(exps, U=None, S=None, chunk=4096):
    exps = np.asarray(exps, dtype=np.int64)
    N = len(exps)
    if U is None:
        U = next_pow2(4 * int(exps.max()) + 8)
    if S is None:
        S = next_pow2(4 * N + 8)
    tot = 0.0
    for k0 in range(0, U, chunk):
        k = np.arange(k0, min(U, k0 + chunk), dtype=np.int64)
        ph = (np.outer(k, exps) % U).astype(np.float64) * (2 * np.pi / U)
        C = np.exp(1j * ph)                      # rows: u-sample, cols: time
        Fs = np.fft.fft(C, n=S, axis=1)          # values on the s-circle
        tot += np.log1p(np.abs(Fs) ** 2).sum()
    return tot / (U * S), U, S

def run_case(name, n, a, c, Nmax, horizon):
    xs = orbit(n, a, c, Nmax + horizon + 2)
    ds, pds = finite_pd_times(xs, horizon)
    res = {"name": name, "n": n, "a": a, "c": c, "Nmax": Nmax,
           "max_x": max(xs[:Nmax + 1]), "pd_window_length": horizon, "rows": []}
    for N in range(2, Nmax + 1):
        M, U, S = logmass(xs[:N])
        ML, _, _ = logmass(xs[1:N + 1], U=next_pow2(4 * max(xs[:N + 1]) + 8), S=S)
        M1, _, _ = logmass(xs[:N + 1], U=next_pow2(4 * max(xs[:N + 1]) + 8), S=S)
        res["rows"].append({"N": N, "M": M, "M_next": M1, "M_LF": ML,
                            "R1_gap": abs(M1 - ML),
                            "cut_meets_finite_pd_window": N in pds, "depth_at_cut": ds[N],
                            "x_cut": xs[N]})
    return res


def window_case(a, c, W, theta):
    x = np.arange(1, 2 ** W, dtype=np.int64)
    O1 = np.zeros_like(x)
    y = x.copy()
    for _ in range(W):
        if a*int(y.max())+c > np.iinfo(np.int64).max:
            raise OverflowError("int64 shortcut numerator")
        odd = (y & 1).astype(bool)
        O1 += odd
        y = np.where(odd, (a * y + c) >> 1, y >> 1)
    O2 = np.zeros_like(x)
    z = y.copy()
    for _ in range(W):
        if a*int(z.max())+c > np.iinfo(np.int64).max:
            raise OverflowError("int64 shortcut numerator")
        odd = (z & 1).astype(bool)
        O2 += odd
        z = np.where(odd, (a * z + c) >> 1, z >> 1)
    k = math.ceil(theta * W)
    d1 = O1 >= k
    d2 = O2 >= k
    p2 = d2.mean(); p1 = d1.mean()
    p21 = d2[d1].mean() if d1.any() else float('nan')
    # correlation of odd counts
    r = float(np.corrcoef(O1, O2)[0, 1])
    return {"a": a, "c": c, "W": W, "threshold_odd_steps": k,
            "population_size": int(len(x)), "first_dense_count": int(d1.sum()),
            "next_dense_count": int(d2.sum()), "both_dense_count": int((d1 & d2).sum()),
            "P_first_dense": float(p1), "P_next_dense": float(p2),
            "P_next_dense_given_first": float(p21),
            "ratio": float(p21 / p2) if p2 > 0 else None,
            "corr_O1_O2": r, "max_abs_value": int(np.abs(z).max())}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kind", choices=("windows", "logmass"), default="windows")
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--outdir", type=Path)
    args = parser.parse_args()
    out = []
    if args.kind == "windows":
        for a, c in ((3,1), (3,-1), (5,1)):
            for W in ((8,) if args.quick else (12,16,20,22)):
                if a == 5 and W > 16:
                    continue
                row = window_case(a,c,W,math.log(2)/math.log(a))
                out.append(row)
                print(json.dumps(row), flush=True)
    else:
        cases = [("ternary 27 transient",27,3,1,70,40),
                 ("ternary 3 basin",3,3,1,24,30),
                 ("signed cycle seed 5",5,3,-1,24,30),
                 ("quinary 7 prefix",7,5,1,22,20)]
        if args.quick:
            cases = [("ternary 3 finite diagnostic",3,3,1,8,30)]
        for case in cases:
            row = run_case(*case)
            rows = row["rows"]
            selected = [x["M_next"]-x["M"] for x in rows
                        if x["cut_meets_finite_pd_window"] and x["depth_at_cut"] <= 2]
            other = [x["M_next"]-x["M"] for x in rows
                     if not x["cut_meets_finite_pd_window"]]
            row["summary"] = {
                "count_selected":len(selected), "count_failed_finite_window":len(other),
                "mean_selected_increment":float(np.mean(selected)) if selected else None,
                "mean_failed_window_increment":float(np.mean(other)) if other else None,
                "max_source_update_gap":max(x["R1_gap"] for x in rows),
                "log3":math.log(3)}
            out.append(row)
            print(row["name"], json.dumps(row["summary"]), flush=True)
        seed, length = (3,8) if args.quick else (27,40)
        xs = orbit(seed,3,1,length)
        M,U,S = logmass(xs)
        doubled,_,_ = logmass(xs,U=2*U,S=2*S)
        check = {"grid_check":{"source":seed,"N":length,"M":M,
                               "M_doubled":doubled,"difference":abs(M-doubled)}}
        out.append(check)
        print(json.dumps(check), flush=True)
    if args.outdir is not None:
        args.outdir.mkdir(parents=True,exist_ok=True)
        (args.outdir/(args.kind+"_diagnostics.json")).write_text(
            json.dumps({"scope":"finite diagnostic only","results":out},indent=2)+"\n")


if __name__ == "__main__":
    main()
