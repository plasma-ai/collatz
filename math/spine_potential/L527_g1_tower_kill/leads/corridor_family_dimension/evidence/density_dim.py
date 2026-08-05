#!/usr/bin/env python3
"""Driver R1: the DIV* density law and the dimension ceiling.

Machine layer for two analytic claims (proofs on the lead page,
`_index.md`'s density-law and dimension-ceiling sections; this driver
validates every ingredient the proofs consume):

R1 (density law): DIV*(w) forces liminf_N O_N/N >= 1/log2(3) = log3(2).
  Ingredients validated exactly here:
    height_forms : the three forms of the positional height agree exactly —
                   L601's P_N(1+S_N) (Fraction), the integer cylinder ledger
                   (3^{O_N}+C_N)/2^N, and the real orbit recursion
                   H <- (3H+1)/2 at ones, H <- H/2 at zeros, H_0 = 1
                   (on seeded pseudorandom words and a w_FE prefix)
    witness_FE   : w_FE's cumulative density -> log3(2) from the band
                   (the law is attained with equality: R1 is SHARP)
    witness_FS   : w_FS likewise (full_entropy_corridor's full-shift word)

R1b (dimension ceiling): dim_H(DIV*) <= H(log3 2) = 0.94996...;
  a fortiori dim_H(DIV* cap H1) <= 0.94996... < 1.
  Ingredients validated exactly here:
    chernoff     : the covering count Sum_{j>=ceil(rho N)} C(N,j) <=
                   rho^{-m}(1-rho)^{-(N-m)}, m = ceil(rho N) — verified as
                   an exact Fraction inequality for a grid of N and three
                   rationals rho > 1/2 (this is the only combinatorial
                   ingredient of the upper bound)
    constants    : 50-digit values of rho0 = log3(2), H(rho0) (two
                   independent formulas agree), lambda/(2 log2 3) (the
                   THEOREM B / R4 dimension), and H(rho*)/dim ceiling rows
                   for the summary table

Usage: python3 density_dim.py <output-dir>
Exit 0 iff FAILURES == 0.
"""

import json
import os
import random
import sys
from decimal import Decimal, getcontext
from fractions import Fraction
from math import comb

import full_entropy_tools as fet
import full_shift_check as r2

CHECKS = 0
FAILURES = 0
REPORT = {}


def check(name, ok, detail=""):
    global CHECKS, FAILURES
    CHECKS += 1
    status = "PASS" if ok else "FAIL"
    if not ok:
        FAILURES += 1
    print(f"{status} {name}" + (f": {detail}" if detail else ""))
    REPORT.setdefault("checks", []).append(
        {"name": name, "ok": bool(ok), "detail": str(detail)}
    )
    return ok


def height_three_ways(word):
    """Return True iff all three height forms agree exactly at every N."""
    # form 1: L601 direct P_N (1 + S_N) as Fractions
    P = Fraction(1)
    S = Fraction(0)
    # form 2: integer ledger (3^O + C)/2^N
    A = 1
    C = 0
    # form 3: orbit recursion
    H = Fraction(1)
    for i, w in enumerate(word):
        h1 = P * (1 + S)
        h2 = Fraction(A + C, 2 ** i)
        if not (h1 == h2 == H):
            return False, i
        if w == 1:
            S += Fraction(1, 3 * P)
            P *= Fraction(3, 2)
            C = 3 * C + (1 << i)
            A *= 3
            H = (3 * H + 1) / 2
        else:
            P /= 2
            H = H / 2
    return True, len(word)


def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else "output"
    os.makedirs(outdir, exist_ok=True)

    # ---------------- height forms agree ----------------
    rng = random.Random(20260731)
    ok_all = True
    where = None
    for trial in range(6):
        word = [rng.randint(0, 1) for _ in range(220)]
        ok, i = height_three_ways(word)
        if not ok:
            ok_all = False
            where = (trial, i)
            break
    check("height_forms_random", ok_all,
          "P(1+S) == (3^O+C)/2^N == orbit((3H+1)/2, H/2) exactly, "
          "6 seeded words x 220 letters" + ("" if ok_all else f" {where}"))

    fe = fet.generate_corridor(4)
    ok, i = height_three_ways(list(fe.word[:400]))
    check("height_forms_wFE", ok, "w_FE prefix, 400 letters, exact equality")

    # ---------------- Chernoff covering ingredient ----------------
    # For rho > 1/2, m = ceil(rho N):
    #   Sum_{j >= m} C(N, j) <= rho^{-m} (1 - rho)^{-(N - m)}
    # (equivalently Sum_{j>=m} C(N,j) rho^m (1-rho)^{N-m} <= 1, which is the
    # binomial identity minorised at its smallest retained term).
    ok_ch = True
    detail_rows = []
    for rho in (Fraction(2, 3), Fraction(7, 11), Fraction(41, 65)):
        for N in (40, 80, 160, 320, 640, 1000):
            m = -((-rho.numerator * N) // rho.denominator)  # ceil(rho N)
            lhs = sum(comb(N, j) for j in range(m, N + 1))
            bound = Fraction(1) / (rho ** m * (1 - rho) ** (N - m))
            if Fraction(lhs) > bound:
                ok_ch = False
                detail_rows.append((str(rho), N, "VIOLATION"))
        # record the exponential rate at the largest N for this rho
        import math
        rate = (math.log2(float(bound)) / N)
        hrho = (-float(rho) * math.log2(float(rho))
                - float(1 - rho) * math.log2(float(1 - rho)))
        detail_rows.append((str(rho), N, f"rate {rate:.5f} vs H {hrho:.5f}"))
    check("chernoff", ok_ch, "; ".join(str(r) for r in detail_rows))

    # ---------------- constants to 50 digits ----------------
    getcontext().prec = 60
    ln2 = Decimal(2).ln()
    ln3 = Decimal(3).ln()
    rho0 = ln2 / ln3                      # log3 2 = 1/log2 3
    lam = ln3 / ln2 - 1                   # log2(3/2)
    lg3 = ln3 / ln2
    # H(rho0), formula 1: -rho lg rho - (1-rho) lg(1-rho)
    H1_ = (-rho0 * (rho0.ln() / ln2)
           - (1 - rho0) * ((1 - rho0).ln() / ln2))
    # H(rho0), formula 2: lg lg 3 - lambda lg lambda / lg 3
    H2_ = (lg3.ln() / ln2) - lam * (lam.ln() / ln2) / lg3
    check("constants_H_rho0",
          abs(H1_ - H2_) < Decimal(10) ** -50,
          f"H(log3 2) = {str(H1_)[:22]} (two formulas agree to 50 digits)")
    dimB = lam / (2 * lg3)
    REPORT["constants"] = {
        "rho0_log3_2": str(rho0)[:32],
        "H_rho0_dim_ceiling": str(H1_)[:32],
        "lambda": str(lam)[:32],
        "dim_F_theoremB": str(dimB)[:32],
    }
    print("  rho0 = log3 2      =", str(rho0)[:30])
    print("  H(rho0) (ceiling)  =", str(H1_)[:30])
    print("  lam/(2 lg3) (dim F)=", str(dimB)[:30])

    # sanity: the ceiling is strictly below 1 and above THEOREM D's scheme sup
    check("ceiling_between", Decimal("0.5769") < H1_ < Decimal(1),
          "0.5769 (scheme sup) < H(log3 2) < 1")

    # ---------------- witnesses attain the density law ----------------
    fe = fet.generate_corridor(9)
    w = fe.word
    ones = 0
    dens_tail_min = None
    burn = 2000
    for i, ch in enumerate(w):
        ones += ch
        if i + 1 >= burn:
            dd = ones / (i + 1)
            if dens_tail_min is None or dd < dens_tail_min:
                dens_tail_min = dd
    d_end = ones / len(w)
    check("witness_FE", abs(d_end - 0.6309297535714574) < 0.002,
          f"w_FE (plateau 9): density(end) = {d_end:.6f}, "
          f"min prefix density after N={burn}: {dens_tail_min:.6f} "
          f"(law floor log3 2 = 0.630930)")

    B = r2.build(9)
    w2 = B["word"]
    ones = 0
    dens_tail_min2 = None
    for i, ch in enumerate(w2):
        ones += ch
        if i + 1 >= burn:
            dd = ones / (i + 1)
            if dens_tail_min2 is None or dd < dens_tail_min2:
                dens_tail_min2 = dd
    d_end2 = ones / len(w2)
    check("witness_FS", abs(d_end2 - 0.6309297535714574) < 0.002,
          f"w_FS (plateau 9): density(end) = {d_end2:.6f}, "
          f"min prefix density after N={burn}: {dens_tail_min2:.6f}")

    REPORT["CHECKS"] = CHECKS
    REPORT["FAILURES"] = FAILURES
    with open(os.path.join(outdir, "density_dim_report.json"), "w") as f:
        json.dump(REPORT, f, indent=1, default=str)
    print(f"CHECKS={CHECKS} FAILURES={FAILURES}")
    sys.exit(0 if FAILURES == 0 else 1)


if __name__ == "__main__":
    main()
