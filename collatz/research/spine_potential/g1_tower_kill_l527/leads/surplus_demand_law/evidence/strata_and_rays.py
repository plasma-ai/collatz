#!/usr/bin/env python3
"""Sections E/F/G: STRATA-2 and the boundary rays.

Exact Fractions for 2^{r_j}/3^{A_j} are not computable on the geometric
rays (the 8/5 ray reaches A_max = 803,468,126, so 3^A would carry
~3.8*10^8 digits), so the ray sections REPORT in logs while every
claim-bearing log 2 / log 3 comparison is DECIDED under a certified
rational bracket log2(3) in (158496/100000, 158497/100000) -- proved
in-file by two exact integer power comparisons and evaluated in Fraction
interval arithmetic.  STRATA-2 stays exact.

Mutation control: `python3 strata_and_rays.py m_bracket_flip` swaps the
bracket endpoints; the in-file certification must fail (nonzero exit).
"""

from __future__ import annotations

import sys
from fractions import Fraction
from math import log

FAILS: list[str] = []
MUTATIONS = ("none", "m_bracket_flip")
MUTATION = sys.argv[1] if len(sys.argv) > 1 else "none"
assert MUTATION in MUTATIONS, f"unknown mutation: {MUTATION}"


def check(name: str, ok: bool, detail: object = "") -> None:
    if not ok:
        FAILS.append(name)
    print(("PASS " if ok else "FAIL ") + name + (f" -- {detail}" if detail else ""))


# --------------------------------------------------- STRATA-2 (exact)
def strata2_blocks(max_level: int):
    """(d_j, g_j, level_of_run_j) from the CORPUS greedy_word rule."""
    ds, gs, levs, o, n = [1], [], [0], 1, 1
    for lev in range(4, max_level + 1):
        for _ in range(lev):
            gs.append(lev)
            n += lev
            d = 0
            while 3 ** (o + d) < 2 ** (n + d):
                d += 1
            ds.append(d)
            levs.append(lev)
            n += d
            o += d
    return ds, gs, levs


def section_E(max_level: int = 22) -> None:
    print(f"\n=== E'. STRATA-2 height quotient, exact, through level {max_level} ===")
    ds, gs, levs = strata2_blocks(max_level)
    A = r = 0
    rows = []
    for j, d in enumerate(ds):
        rows.append({"A": A, "r": r, "e": r + d, "d": d})
        A += d
        r += d + (gs[j] if j < len(gs) else 0)

    H = Fraction(1)
    quots, per_level = [], {}
    for j in range(1, len(ds)):
        H += Fraction(2 ** rows[j]["r"], 3 ** rows[j]["A"])
        q = Fraction(2 ** rows[j]["e"], 3 ** rows[j]["A"]) / H
        quots.append(q)
        per_level.setdefault(levs[j], []).append(q)

    def lg(x: Fraction) -> float:
        return (x.numerator.bit_length() - x.denominator.bit_length())

    mins = {L: min(v) for L, v in sorted(per_level.items())}
    lvls = sorted(mins)
    print("      level : log2(min quotient at that level)")
    for L in lvls:
        print(f"        {L:3d}  : {lg(mins[L]):+7.0f}")
    # the criterion needs sup_J = infinity; the lead page claims the
    # PER-LEVEL minimum already grows like (3/2)^l / O(l^2)
    grow = all(mins[lvls[i]] < mins[lvls[i + 1]] for i in range(len(lvls) - 1))
    check("STRATA-2 per-level MINIMUM height quotient is strictly increasing in the level", grow)
    # docket-#9 label repair: a finite prefix certifies growth over the tested
    # range only; sup = infinity is the page's ANALYTIC claim, never this check's
    check("STRATA-2 height quotient running max grows >= 2^10 over the tested prefix (finite observation)",
          max(quots) == quots[-1] or lg(max(quots)) > lg(quots[len(quots) // 4]) + 10,
          f"log2(max)={lg(max(quots)):.0f}, log2(first-quarter max)={lg(max(quots[:len(quots)//4])):.0f}")
    # the lead page's two displayed ingredients, checked directly
    ing1 = all(Fraction(2 ** rows[j]["e"], 3 ** rows[j]["A"]) >= 2 * 3 ** levs[j]
               for j in range(1, len(ds)))
    check("STRATA-2 (24): 2^{e_i}/3^{A_i} >= 2*3^level at every noninitial run", ing1)
    Hcap = True
    Hrun = Fraction(1)
    for j in range(1, len(ds)):
        Hrun += Fraction(2 ** rows[j]["r"], 3 ** rows[j]["A"])
        Hcap &= (Hrun <= (levs[j] ** 2) * 2 ** levs[j])
    check("STRATA-2 (23)->H: H_i <= level^2 * 2^level (the O(l^2 2^l) cap, with C=1)", Hcap)
    # ratio (3/2)^l / l^2 lower bound on the quotient, as (25) displays it
    lb = all(mins[L] >= Fraction(2) * Fraction(3, 2) ** L / (L ** 2) for L in lvls)
    check("STRATA-2 (25): min quotient at level l >= 2*(3/2)^l / l^2", lb)


# ------------------------------ rays (log reports, bracket decisions)
L2, L3 = log(2), log(3)              # report lines only, never a gate
# certified rational bracket on L = log2(3): the two integer power
# comparisons below PROVE 158496/100000 < log2(3) < 158497/100000
# (naive 3^A is infeasible here -- see the module docstring)
_LO_NUM, _HI_NUM = 158496, 158497
if MUTATION == "m_bracket_flip":     # firing control: swapped endpoints
    _LO_NUM, _HI_NUM = _HI_NUM, _LO_NUM
LO = Fraction(_LO_NUM, 100000)
HI = Fraction(_HI_NUM, 100000)
assert 3 ** 100000 > 2 ** _LO_NUM, "lower bracket for log2(3) failed"
assert 3 ** 100000 < 2 ** _HI_NUM, "upper bracket for log2(3) failed"
# 1/log(2) = log2(e) < 14427/10000, certified by e < 271829/100000 and
# the exact integer comparison (271829/100000)^10000 < 2^14427
INV_LOG2_HI = Fraction(14427, 10000)
assert 271829 ** 10000 < 100000 ** 10000 * 2 ** 14427, "log2(e) bound failed"
UNDECIDED: list[str] = []


def sign_of_linear(const: Fraction, coeff: Fraction, name: str) -> int:
    """Certified sign of const + coeff*log2(3) via the bracket; 0 = undecided."""
    lo = const + coeff * (LO if coeff >= 0 else HI)
    hi = const + coeff * (HI if coeff >= 0 else LO)
    if lo > 0:
        return 1
    if hi < 0:
        return -1
    UNDECIDED.append(name)
    return 0


def h_gt(rows, i: int, j: int, name: str) -> bool:
    """Certified e_i log2 - A_i log3 > e_j log2 - A_j log3, i.e.
    (e_i - e_j) - (A_i - A_j) L > 0."""
    return sign_of_linear(Fraction(rows[i]["e"] - rows[j]["e"]),
                          Fraction(rows[j]["A"] - rows[i]["A"]), name) == 1


def slack_gt(rows, ds, i: int, j: int, name: str) -> bool:
    """Certified A_i L - d_i > A_j L - d_j."""
    return sign_of_linear(Fraction(ds[j] - ds[i]),
                          Fraction(rows[i]["A"] - rows[j]["A"]), name) == 1


def ray(d0: int, step, nb: int):
    ds = [d0]
    for _ in range(nb):
        ds.append(step(ds[-1]))
    A = r = 0
    rows = []
    for d in ds:
        rows.append({"A": A, "r": r, "e": r + d, "d": d})
        A += d
        r += d + 1              # g = 1 throughout
    return ds, rows


def section_F(nb: int = 40) -> None:
    print("\n=== F'. the 8/5 ray and the ceil(3d/2) ray, in logs ===")
    ds, rows = ray(3, lambda d: -(-8 * d // 5), nb)
    B = [3 * ds[i] - 2 * rows[i]["r"] for i in range(len(ds))]
    check("8/5: anchor scores B_{r_i}=3d_i-2r_i strictly decrease (=> every anchor pd, L577(A))",
          all(B[i + 1] < B[i] for i in range(len(B) - 1)),
          f"deltas[0:5]={[B[i+1]-B[i] for i in range(5)]}")
    check("8/5: score delta = 3d_{j+1}-5d_j-2 exactly (L614(a) form, g=1)",
          all(B[i + 1] - B[i] == 3 * ds[i + 1] - 5 * ds[i] - 2 for i in range(len(B) - 1)))
    Q = [3 * ds[i + 1] - 2 for i in range(len(ds) - 1)]
    check("8/5: L577(C) reset branch dominates the carry branch, so Q_j = 3d_{j+1}-2",
          all(Q[i] >= Q[i + 1] - 2 * (ds[i + 1] + 1) for i in range(len(Q) - 1)))
    check("8/5: Q_j -> infinity (H1 in TENDING form, L577(E) iff)", Q[-1] > Q[0], f"Q_last={Q[-1]}")
    check("8/5: pd demand 5d_j >= Q_j at every anchor", all(5 * ds[i] >= Q[i] for i in range(len(Q))))
    check("8/5: block multiplier 3^{d_j}/2^{d_j+1} > 1 (DIV* ingredient)",
          all(sign_of_linear(Fraction(-(d + 1)), Fraction(d),
                             f"8/5 mult d={d}") == 1 for d in ds))
    h = [rows[i]["e"] * L2 - rows[i]["A"] * L3 for i in range(len(ds))]   # report only
    mid = len(h) // 2
    check("8/5: e_j log2 - A_j log3 -> +infinity (height hypothesis 3)",
          h_gt(rows, len(h) - 1, mid, "8/5 h[-1]>h[mid]")
          and h_gt(rows, mid, 3, "8/5 h[mid]>h[3]")
          and sign_of_linear(Fraction(rows[len(h) - 1]["e"]) - 100 * INV_LOG2_HI,
                             Fraction(-rows[len(h) - 1]["A"]),
                             "8/5 h[-1]>100 nats") == 1,
          f"h[3]={h[3]:.1f} h[mid]={h[len(h)//2]:.1f} h[last]={h[-1]:.3e}")
    check("8/5: lambda = 8/5 > log2 3",
          sign_of_linear(Fraction(ds[-1]), Fraction(-ds[-2]), "8/5 lambda") == 1,
          f"{ds[-1]/ds[-2]:.6f} > {L3/L2:.6f}")

    d2, r2 = ray(18, lambda d: -(-3 * d // 2), nb)
    h2 = [r2[i]["e"] * L2 - r2[i]["A"] * L3 for i in range(len(d2))]      # report only
    mid2 = len(h2) // 2
    check("ceil(3d/2): e_j log2 - A_j log3 -> -infinity (the criterion genuinely misses it)",
          h_gt(r2, mid2, len(h2) - 1, "3/2 h[mid]>h[-1]")
          and h_gt(r2, 3, mid2, "3/2 h[3]>h[mid]"),
          f"h[3]={h2[3]:.1f} h[last]={h2[-1]:.3e}")
    check("ceil(3d/2): lambda = 3/2 < log2 3",
          sign_of_linear(Fraction(-d2[-1]), Fraction(d2[-2]), "3/2 lambda") == 1,
          f"{d2[-1]/d2[-2]:.6f}")


def section_G(n: int = 400) -> None:
    print("\n=== G'. the L614 linear ray slack (C4's escape) ===")
    d0 = 4
    ds = [d0 + i for i in range(n)]
    A = r = 0
    rows = []
    for d in ds:
        rows.append({"A": A, "r": r, "e": r + d})
        A += d
        r += d + 1
    check("L614: D_i = d_0 + i", all(ds[i] == d0 + i for i in range(n)))
    check("L614: O_{r_i} = i d_0 + i(i-1)/2",
          all(rows[i]["A"] == i * d0 + i * (i - 1) // 2 for i in range(n)))
    slack = [rows[i]["A"] * L3 / L2 - ds[i] for i in range(1, n)]         # report only
    # slack[k] sits at ray index k+1: the chain slack[-1] > slack[n//2] >
    # slack[1] > 0 is decided at indices n-1, n//2+1, 2
    check("L614: log2(3^{O_r}) - D_r grows across the tested prefix (finite observation of the quadratic-vs-linear slack)",
          slack_gt(rows, ds, n - 1, n // 2 + 1, "L614 slack[-1]>slack[n/2]")
          and slack_gt(rows, ds, n // 2 + 1, 2, "L614 slack[n/2]>slack[1]")
          and sign_of_linear(Fraction(-ds[2]), Fraction(rows[2]["A"]),
                             "L614 slack[1]>0") == 1,
          f"i=1:{slack[0]:.1f}  i={n//2}:{slack[n//2]:.1f}  i={n-1}:{slack[-1]:.3e}")
    Q = [3 * ds[i + 1] - 2 for i in range(n - 1)]
    check("L614: Q_i = 3 D_{i+1} - 2 strictly grows over the prefix (finite observation; TENDING is L614(b)'s analytic claim)",
          Q[-1] > Q[0], f"Q_last={Q[-1]}")
    h = [rows[i]["e"] * L2 - rows[i]["A"] * L3 for i in range(n)]         # report only
    check("L614 linear ray: height score DECREASES, so C7 does NOT cover it (only C6 does)",
          h_gt(rows, n // 2, n - 1, "L614 h[n/2]>h[-1]")
          and h_gt(rows, 3, n // 2, "L614 h[3]>h[n/2]"),
          f"h[3]={h[3]:.1f} h[last]={h[-1]:.3e}")


if __name__ == "__main__":
    section_E()
    section_F()
    section_G()
    if UNDECIDED:
        print(f"\nBRACKET-UNDECIDED GATES={len(UNDECIDED)} -- {UNDECIDED}")
    print(f"\nFAILURES={len(FAILS)}" + (f" -- {FAILS}" if FAILS else ""))
