#!/usr/bin/env python3
"""Flip-line reachability projection for the R-1 battery (exact, no census).

For every cell of the committed 11-rung deep-census table (factorizations and
p-1 tables imported from the corpus's own evidence engine, read-only), compute
the EXACT per-sign-cell null weights of the battery decision statistic:

    q      = P * 2^(m - rank v2) / phi(D)      (order-2 layer consumed)
    n_eff  = #{odd y <= H unit, sig(y) in the sign's allowed signature coset}
             minus the deterministic anchor-chain members of that sign
    p_ge2  = exact binomial P(>= 2 accidents)  -- the violation probability
    p_ge1  = exact binomial P(>= 1 accident)

No <2>-membership test is run on any candidate (the root censuses are the
committed record; this script touches only signature counts, group constants,
and the committed anchor exponents).  One membership call decides sign
blindness at (401,253) where the committed roots leave it open.

Output: per-cell table + the reachability sum  SUM p_ge2  over the entire
factorized frontier, i.e. the exact distance to the pre-registered flip line
(prod(1 - p_ge2) <= 1/20) if every factorized cell were run clean.
"""

from __future__ import annotations

import importlib.util
import math
import sys
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENGINE = HERE / "battery_engine.py"
CORPUS = (HERE / "../deep_census.py").resolve()


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


eng = load("battery_engine", ENGINE)
corpus = load("deep_census_committed", CORPUS)

# committed anchor exponents s (archived report 01 S2.7 + route record);
# None = compute from one membership test on 3^s
COMMITTED_S = {
    (5, 3): 1, (8, 5): 1, (19, 12): 1, (27, 17): 1, (46, 29): 1,
    (65, 41): 1, (84, 53): 1, (149, 94): 2,
    (233, 147): None, (317, 200): None, (401, 253): None,
}


def cell_projection(A: int, K: int, fac: dict, standing: str) -> list[dict]:
    D = abs(2 ** A - 3 ** K)
    assert eng.product(fac) == D
    grp = eng.CellGroup(D, dict(fac), 4_000_000)
    P, phi, m = grp.P, grp.phi, len(grp.blocks)
    v = (P - 1).bit_length()
    H = (D - 1) >> v
    v2 = eng.sig_vector(2, grp.blocks)
    vm1 = eng.sig_vector(D - 1, grp.blocks)
    rank_v2 = 0 if all(c == 0 for c in v2) else 1
    zero = tuple(0 for _ in range(m))
    allowed_plus = {zero, v2}
    allowed_twin = {eng.xor(vm1, t) for t in allowed_plus}
    q = Fraction(P * 2 ** (m - rank_v2), phi)

    s = COMMITTED_S[(A, K)]
    if s is None:
        s = 1
        while not grp.member(pow(3, s, D)):
            s += 1
    anchor = 3 ** s
    sign_blind = grp.member(D - 1)  # one membership call

    cand = [y for y in range(1, H + 1, 2) if math.gcd(y, D) == 1]
    sigs = {y: eng.sig_vector(y, grp.blocks) for y in cand}
    rows = []
    for sign, allowed in (("+", allowed_plus), ("-", allowed_twin)):
        det = 0
        if sign == "+" or sign_blind:
            t = 1
            while t <= H:
                det += 1
                t *= anchor
        elig = sum(1 for y in cand if sigs[y] in allowed)
        n_eff = max(elig - det, 0)
        if n_eff == 0 or q >= 1:
            p1 = p2 = Fraction(0) if n_eff == 0 else Fraction(1)
            lam = n_eff * q
        else:
            p0 = (1 - q) ** n_eff
            p1 = 1 - p0
            p2 = 1 - p0 - n_eff * q * (1 - q) ** (n_eff - 1)
            lam = n_eff * q
        rows.append(
            {
                "cell": f"({A},{K}){sign}",
                "standing": standing,
                "H": H,
                "index": phi // P,
                "m": m,
                "rank_v2": rank_v2,
                "s": s,
                "sign_blind": sign_blind,
                "dup": sign == "-" and sign_blind,
                "elig2": elig,
                "det": det,
                "n_eff": n_eff,
                "lam": lam,
                "p_ge1": p1,
                "p_ge2": p2,
            }
        )
    return rows


def main() -> None:
    rows = []
    for A, K, fac, standing in corpus.RUNGS:
        rows.extend(cell_projection(A, K, fac, standing))
    tot2 = Fraction(0)
    tot1 = Fraction(0)
    prod2 = Fraction(1)
    n = 0
    print(f"{'cell':>12} {'stand':<9} {'H':>6} {'index':>7} {'nef':>4} "
          f"{'lam':>8} {'p>=1':>8} {'p>=2':>9}")
    for r in rows:
        if r["dup"]:
            continue
        n += 1
        tot2 += r["p_ge2"]
        tot1 += r["p_ge1"]
        prod2 *= 1 - r["p_ge2"]
        print(
            f"{r['cell']:>12} {r['standing'][:9]:<9} {r['H']:>6} "
            f"{r['index']:>7} {r['n_eff']:>4} {float(r['lam']):>8.4f} "
            f"{float(r['p_ge1']):>8.5f} {float(r['p_ge2']):>9.6f}"
        )
    print(
        f"\nFULL FACTORIZED FRONTIER ({n} sign-cells): "
        f"SUM p_ge2 = {float(tot2):.4f}   SUM p_ge1 = {float(tot1):.4f}\n"
        f"P(zero violations | exact null) = {float(prod2):.4f} "
        f"(flip line needs <= 0.05)\n"
        f"=> the 0.05 flip line is "
        + (
            "REACHABLE"
            if prod2 <= Fraction(1, 20)
            else f"UNREACHABLE by a factor exp({math.log(20) - (-math.log(float(prod2))):.2f}) "
            f"in SUM p_ge2 on the entire committed factorized ladder"
        )
    )


if __name__ == "__main__":
    main()
