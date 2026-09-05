#!/usr/bin/env python3
"""The SURPLUS demand law (strengthens the conductor-floor demand by r_J).

Definitions (block word v = 1^{d_0}0^{g_0}1^{d_1}0^{g_1}...):
    A_J = sum_{h<J} d_h,  G_J = sum_{h<J} g_h,  r_J = A_J + G_J,  e_J = r_J + d_J
    E_J = 2^{r_J} 3^{-A_J} = 1 / P_{r_J},   P_{r_J} = 3^{A_J} / 2^{r_J}
    Delta_J = log2 P_{r_J} = A_J log2(3) - r_J        (the divergence SURPLUS)
    H_J = 1 + sum_{j<=J} E_j

Facts assembled here:
  (a) C7 contrapositive: a word with nu(v) = M in Z_{>=0} obeys
      2^{e_J} <= C 3^{A_J} H_J with C = 3(M+1)   [verified: mantissa_identity.py]
  (b) H_J <= H_infty < infinity whenever sum_j E_j converges
  (c) L577(E), tier 1: at a pd anchor, 5 d_J >= Q_{r_J}; H1 <=> Q -> infinity

Conclusion under test (SURPLUS DEMAND):
      Delta_J  >=  d_J - c        with c = log2(3(M+1) H_infty)
  and hence, at pd anchors under H1,
      A_J log2(3) - r_J  >=  ceil(Q_{r_J}/5) - c.

Compare the conductor-floor demand (the lift-bit lead's (E)):
      A_J log2(3)        >=  D_J  >=  ceil(Q_{r_J}/5).
The new law subtracts the whole elapsed time r_J from the left side.

This script checks the law on real orbits (where it must HOLD, since those
words are realized), and checks on the two boundary rays that the law's
failure is exactly C7's firing.  The per-ray classifications are decided
under a certified rational bracket on log2(3) (proved in-file by two exact
integer power comparisons) and asserted against the filed vector.

Mutation control: `python3 surplus_demand.py m_ray_flip` forces one ray
classification wrong; the exact-vector gate must fail (nonzero exit).
"""

from __future__ import annotations

import sys
from fractions import Fraction
from math import log2

FAILS: list[str] = []
L23 = log2(3)                            # report lines only, never a gate
MUTATIONS = ("none", "m_ray_flip")
MUTATION = sys.argv[1] if len(sys.argv) > 1 else "none"
assert MUTATION in MUTATIONS, f"unknown mutation: {MUTATION}"
# certified rational bracket on L = log2(3), for the ray-classification
# gates below (each is linear in log2(3))
LO = Fraction(158496, 100000)
HI = Fraction(158497, 100000)
assert 3 ** 100000 > 2 ** 158496, "lower bracket for log2(3) failed"
assert 3 ** 100000 < 2 ** 158497, "upper bracket for log2(3) failed"
UNDECIDED: list[str] = []


def check(name: str, ok: bool, detail: object = "") -> None:
    if not ok:
        FAILS.append(name)
    print(("PASS " if ok else "FAIL ") + name + (f" -- {detail}" if detail else ""))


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


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit_blocks(seed: int, nblocks: int):
    x = seed
    while x % 2 == 0 and x > 0:
        x = T(x)
    start = x
    ds, gs = [], []
    x = start
    for _ in range(nblocks):
        d = 0
        while x % 2 == 1:
            x, d = T(x), d + 1
        g = 0
        while x % 2 == 0:
            if x <= 1:
                return start, ds, gs
            x, g = T(x), g + 1
        ds.append(d)
        gs.append(g)
    return start, ds, gs


def coords(ds, gs):
    A = r = 0
    rows = []
    for d, g in zip(ds, gs):
        rows.append({"A": A, "r": r, "e": r + d, "d": d, "g": g})
        A += d
        r += d + g
    return rows


def section_real() -> None:
    print("=== the surplus demand on REAL (hence realized) orbits ===")
    worst = None
    tested = 0
    c4_slack, new_slack = [], []
    for seed in range(3, 6000, 2):
        M, ds, gs = orbit_blocks(seed, 14)
        if len(ds) < 8:
            continue
        rows = coords(ds, gs)
        H = Fraction(1)
        for J in range(1, len(ds)):
            H += Fraction(2 ** rows[J]["r"], 3 ** rows[J]["A"])
            Delta = rows[J]["A"] * L23 - rows[J]["r"]
            c = log2(3 * (M + 1) * float(H))
            # exact integer decision (docket-#9 repair; floats above are
            # report-only): Delta >= d - c  <=>  3^(A+1)(M+1)H >= 2^(r+d)
            ok = (3 ** (rows[J]["A"] + 1) * (M + 1) * H.numerator
                  >= (1 << (rows[J]["r"] + rows[J]["d"])) * H.denominator)
            if not ok:
                check(f"surplus demand seed={seed} J={J}", False,
                      (Delta, rows[J]["d"], c))
                return
            tested += 1
            # how much each law actually demands, at this block
            c4_slack.append(rows[J]["A"] * L23 - rows[J]["d"])
            new_slack.append(Delta - rows[J]["d"])
            if worst is None or Delta - rows[J]["d"] < worst[0]:
                worst = (Delta - rows[J]["d"], seed, J, c)
    check("SURPLUS DEMAND Delta_J >= d_J - c holds on every real orbit block", True,
          f"{tested} blocks; tightest Delta_J - d_J = {worst[0]:.3f} at seed={worst[1]} J={worst[2]} (c={worst[3]:.3f})")
    print(f"      C4 (3.5) leaves slack A_J log2(3) - d_J : median {sorted(c4_slack)[len(c4_slack)//2]:.1f}")
    print(f"      new law leaves slack Delta_J     - d_J : median {sorted(new_slack)[len(new_slack)//2]:.1f}")
    print(f"      the new law is stronger by exactly r_J at every block (by definition of Delta_J).")


def ray(d0, step, nb, g=1):
    ds = [d0]
    for _ in range(nb):
        ds.append(step(ds[-1]))
    return ds, coords(ds, [g] * len(ds))


# the filed per-ray classification (the page's three named rays)
EXPECTED_FIRES = {"8/5": True, "ceil(3d/2)": False, "L614 linear": False}


def section_rays() -> None:
    print("\n=== the law's failure IS C7's firing, on the two boundary rays ===")
    fires_by_ray: dict[str, bool] = {}
    for key, name, d0, step, nb in (
            ("8/5", "8/5 (killed by C7)", 3, lambda d: -(-8 * d // 5), 30),
            ("ceil(3d/2)", "ceil(3d/2) (survivor)", 18, lambda d: -(-3 * d // 2), 30),
            ("L614 linear", "L614 linear (survivor of C7; killed by C6)", 4,
             lambda d: d + 1, 200)):
        ds, rows = ray(d0, step, nb)
        gaps = [rows[J]["A"] * L23 - rows[J]["r"] - rows[J]["d"] for J in range(1, len(ds))]
        Q = [3 * ds[J + 1] - 2 for J in range(len(ds) - 1)]
        surplus_vs_Q = [rows[J]["A"] * L23 - rows[J]["r"] - Q[J] / 5 for J in range(1, len(ds) - 1)]
        print(f"  {name}")
        print(f"     Delta_J - d_J   : first={gaps[0]:+.2f}  mid={gaps[len(gaps)//2]:+.3e}  last={gaps[-1]:+.3e}")
        print(f"     Delta_J - Q_J/5 : first={surplus_vs_Q[0]:+.2f}  last={surplus_vs_Q[-1]:+.3e}")
        # the gaps above are report lines; the classification is DECIDED under
        # the certified bracket (gap_J = A_J L - (r_J + d_J), linear in L):
        # fires <=> gaps[-1] < gaps[0] and gaps[-1] < -1
        last, first = len(ds) - 1, 1
        gap_lt_gap0 = sign_of_linear(
            Fraction((rows[first]["r"] + rows[first]["d"])
                     - (rows[last]["r"] + rows[last]["d"])),
            Fraction(rows[last]["A"] - rows[first]["A"]),
            f"{key}: gaps[-1] < gaps[0]") == -1
        gap_lt_m1 = sign_of_linear(
            Fraction(1 - (rows[last]["r"] + rows[last]["d"])),
            Fraction(rows[last]["A"]),
            f"{key}: gaps[-1] < -1") == -1
        fires = gap_lt_gap0 and gap_lt_m1
        print(f"     C7 fires (Delta_J - d_J -> -infinity)? {fires}")
        fires_by_ray[key] = fires
    if MUTATION == "m_ray_flip":         # firing control: one forced-wrong ray
        fires_by_ray["8/5"] = not fires_by_ray["8/5"]
    check("ray classification matches the filed dictionary",
          fires_by_ray == EXPECTED_FIRES, fires_by_ray)


if __name__ == "__main__":
    section_real()
    section_rays()
    if UNDECIDED:
        print(f"\nBRACKET-UNDECIDED GATES={len(UNDECIDED)} -- {UNDECIDED}")
    print(f"\nFAILURES={len(FAILS)}" + (f" -- {FAILS}" if FAILS else ""))
    raise SystemExit(1 if FAILS or UNDECIDED else 0)
