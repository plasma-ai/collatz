#!/usr/bin/env python3
"""The height argument's integer IS the mantissa.

Claim under test.
Let a block word v = 1^{d_0}0^{g_0}1^{d_1}0^{g_1}... be realized by a
nonnegative integer M (so nu(v) = M), with A_j, r_j, e_j as in C7 and
P_J = -1 - sum_{j<=J} (2^{g_{j-1}}-1) 2^{e_{j-1}} 3^{-A_j}.  Let
x_k = T^k(M), let m_J = (x_{r_J}+1)/2^{d_J} be the anchor mantissa
(odd, d_J = v_2(x_{r_J}+1)).  Then the height argument's integer is exactly

        Z_J := 3^{A_J} (M - P_J) = 2^{e_J} m_J.

Corollaries tested here:
  (i)   v_2(Z_J) = e_J is exactly the oddness of m_J;
  (ii)  C7's criterion 2^{e_J} <= C 3^{A_J} H_J is the mantissa floor
        m_J >= 1 transported through the seed telescope, in the exact form
            m_J = (M - P_J) / (2^{d_J} E_J),      E_J = 2^{r_J} 3^{-A_J};
  (iii) the explicit contrapositive constant: Phi_J := 2^{e_J}/(3^{A_J} H_J)
        satisfies Phi_J <= 3(M+1) for every realized word and every J.
"""

from __future__ import annotations

from fractions import Fraction

FAILS: list[str] = []


def check(name: str, ok: bool, detail: object = "") -> None:
    if not ok:
        FAILS.append(name)
    print(("PASS " if ok else "FAIL ") + name + (f" -- {detail}" if detail else ""))


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def blocks_of(seed: int, nblocks: int):
    """(d_j, g_j) block decomposition of the T-orbit of `seed`, from its first anchor."""
    x, t = seed, 0
    while x % 2 == 0 and x > 0:          # skip the opening even segment
        x, t = T(x), t + 1
    start = t
    ds, gs, times = [], [], []
    for _ in range(nblocks):
        times.append(t)
        d = 0
        while x % 2 == 1:
            x, t, d = T(x), t + 1, d + 1
        g = 0
        while x % 2 == 0:
            if x <= 1:
                return start, ds, gs, times
            x, t, g = T(x), t + 1, g + 1
        ds.append(d)
        gs.append(g)
    return start, ds, gs, times


def run() -> None:
    tested = 0
    worst_phi = Fraction(0)
    for seed in range(3, 4000, 2):
        start, ds, gs, times = blocks_of(seed, 12)
        if len(ds) < 6:
            continue
        M = seed
        # the block word's own coordinates, from the START of the first anchor
        # (the theory is stated for a word beginning at a block boundary, so the
        #  realizing integer of THAT word is x_start, not the original seed)
        Mw = seed
        for _ in range(start):
            Mw = T(Mw)
        A = r = 0
        rows = []
        for j, (d, g) in enumerate(zip(ds, gs)):
            rows.append({"A": A, "r": r, "e": r + d, "d": d, "g": g})
            A += d
            r += d + g
        for J in range(1, len(ds)):
            P = Fraction(-1)
            for j in range(1, J + 1):
                P -= Fraction((2 ** gs[j - 1] - 1) * 2 ** rows[j - 1]["e"], 3 ** rows[j]["A"])
            Z = Fraction(3 ** rows[J]["A"]) * (Mw - P)
            # the anchor value and its mantissa, read off the real orbit
            xr = Mw
            for _ in range(rows[J]["r"]):
                xr = T(xr)
            v = ((xr + 1) & -(xr + 1)).bit_length() - 1
            m = (xr + 1) >> v
            if v != rows[J]["d"]:
                check(f"depth matches run length seed={seed} J={J}", False, (v, rows[J]["d"]))
                return
            if Z != Fraction(2 ** rows[J]["e"] * m):
                check(f"Z_J = 2^{{e_J}} m_J seed={seed} J={J}", False, (Z, 2 ** rows[J]["e"] * m))
                return
            # (ii) the mantissa in seed coordinates
            E = Fraction(2 ** rows[J]["r"], 3 ** rows[J]["A"])
            if Fraction(Mw - P, 2 ** rows[J]["d"]) / E != m:
                check(f"m_J = (M-P_J)/(2^d E) seed={seed} J={J}", False, "")
                return
            # (iii) the explicit bound Phi_J <= 3(M+1)
            H = Fraction(1) + sum(Fraction(2 ** rows[j]["r"], 3 ** rows[j]["A"]) for j in range(1, J + 1))
            Phi = Fraction(2 ** rows[J]["e"], 3 ** rows[J]["A"]) / H
            worst_phi = max(worst_phi, Phi / (Mw + 1))
            if Phi > 3 * (Mw + 1):
                check(f"Phi_J <= 3(M+1) seed={seed} J={J}", False, (float(Phi), Mw))
                return
            tested += 1
    check("Z_J = 2^{e_J} m_J on real orbits (the height integer IS the mantissa)", True, f"{tested} (seed,J) pairs")
    check("m_J = (M - P_J) / (2^{d_J} E_J)", True, tested)
    check("Phi_J <= 3(M+1) for every realized word", True,
          f"worst observed Phi_J/(M+1) = {float(worst_phi):.4f}")
    # and the criterion's contrapositive read as a mantissa ceiling
    print("\n  Reading: C7's criterion sup_J 2^{e_J}/(3^{A_J} H_J) = infinity is exactly")
    print("  the failure of the mantissa ceiling  m_J <= C(M) H_J 2^{Delta_J - d_J},")
    print("  with Delta_J = A_J log2(3) - r_J the accumulated divergence surplus.")


if __name__ == "__main__":
    run()
    print(f"\nFAILURES={len(FAILS)}" + (f" -- {FAILS}" if FAILS else ""))
