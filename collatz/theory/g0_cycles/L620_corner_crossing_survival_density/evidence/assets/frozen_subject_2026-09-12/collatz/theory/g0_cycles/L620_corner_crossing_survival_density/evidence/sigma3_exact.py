#!/usr/bin/env python3
"""L620 evidence, second engine: sigma_3 by the direct six-fold exact sum
with one-sided tail brackets, plus scoped Haar-law comparisons.

Independent implementation lineage from main.py (no shared code): main.py
computes the shat_1/shat_2 partial sums by its own accumulation; this engine
recomputes both by a different code path in the same `shat_k = p/q`
format, so an auditor can diff the printed rationals across the two
engines. sigma_3 is new here: the six-fold sum over
(g, d, h1, e, h2, f) with exact dyadic accumulators and one-sided
truncation, so value <= sigma_3 <= value + slack with
slack = 2^-(G+1) + 2^-H1 + 2^-H2.

Framework (the claim's own): alpha_nu = sum_{i<=nu} 2^{D_{i-1}}
(2^{delta_i}-1) q^{E_i}, q = 2/3, E_1 = 1+g, E_{i+1} = E_i + h_i;
phase law (part C): g ~ Geom_0, delta_i, h_i ~ Geom_1, independent;
sigma_nu = Pr[alpha_nu <= 1]. Exact integer survival conditions at common
denominator 3^{E_i} (C1, C2, C3 odd, never zero):
  C1 = 3^{E1} - (2^d-1) 2^{E1}              >= 0  iff  alpha_1 <= 1
  C2 = C1*3^{h1} - 2^d (2^e-1) 2^{E2}       >= 0  iff  alpha_2 <= 1
  C3 = C2*3^{h2} - 2^{d+e} (2^f-1) 2^{E3}   >= 0  iff  alpha_3 <= 1
Admissible-count closed forms (integer shifts, no floats):
  dmax(E1)           largest d with (2^d-1) <= 3^{E1} >> E1
  emax(C1,h1,d,E2)   largest e with (2^e-1) <= (C1*3^{h1}) >> (d+E2)
  fmax(C2,h2,d,e,E3) largest f with (2^f-1) <= (C2*3^{h2}) >> (d+e+E3)

Usage: sigma3_exact.py [G3 H1 H2] [--mutate]
Defaults (50, 50, 50): exact tail allowance 5/2^51, displayed width 3e-15; runtime ~2 min.
--mutate deepens every admissibility shift by one bit (halving every
cap); it must flip the anchor and consistency checks and exit 1.
Expected terminal line (normal mode): RESULT: ALL CHECKS PASSED
"""

import sys
from fractions import Fraction

SC = 512          # global dyadic accumulator scale
ISC = 192         # inner (h2, f) accumulator scale

MUTATE = "--mutate" in sys.argv
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
G3, H1, H2 = (int(ARGS[0]), int(ARGS[1]), int(ARGS[2])) if len(ARGS) >= 3 else (50, 50, 50)
BUMP = 1 if MUTATE else 0   # mutation: every admissibility shift gets +1

FAILURES = []


def check(name: str, ok: bool, detail: str = "") -> None:
    print(f"  {'PASS' if ok else 'FAIL'}  [{name}] {detail}")
    if not ok:
        FAILURES.append(name)


def dmax(E1: int) -> int:
    cap = (3 ** E1) >> (E1 + BUMP)
    return (1 + cap).bit_length() - 1


def sigma1_fraction(G: int) -> Fraction:
    s = Fraction(0)
    for g in range(G + 1):
        dm = dmax(1 + g)
        if dm >= 1:
            s += Fraction(1, 2 ** (g + 1)) * (1 - Fraction(1, 2 ** dm))
    return s


def sigma2_scaled(G: int, H: int) -> int:
    """Integer accumulator at scale 2^SC over g<=G, d<=dmax, h1<=H."""
    acc = 0
    for g in range(G + 1):
        E1 = 1 + g
        dm = dmax(E1)
        p2E1, p3E1 = 1 << E1, 3 ** E1
        for d in range(1, dm + 1):
            C1 = p3E1 - ((1 << d) - 1) * p2E1
            C1_3h = C1
            for h1 in range(1, H + 1):
                C1_3h *= 3
                E2 = E1 + h1
                cap = C1_3h >> (d + E2 + BUMP)
                if cap:
                    em = (1 + cap).bit_length() - 1
                    w = (g + 1) + d + h1          # dyadic weight exponent
                    acc += ((1 << em) - 1) << (SC - w - em)
    return acc


def sigma3_scaled(G: int, H1c: int, H2c: int) -> tuple[int, int]:
    """(acc3, acc2) integer accumulators at scale 2^SC for sigma_3 and the
    same-caps sigma_2 by-product."""
    acc3 = 0
    acc2 = 0
    for g in range(G + 1):
        E1 = 1 + g
        dm = dmax(E1)
        p2E1, p3E1 = 1 << E1, 3 ** E1
        for d in range(1, dm + 1):
            C1 = p3E1 - ((1 << d) - 1) * p2E1
            C1_3h = C1
            for h1 in range(1, H1c + 1):
                C1_3h *= 3
                E2 = E1 + h1
                cap_e = C1_3h >> (d + E2 + BUMP)
                if not cap_e:
                    continue
                emax = (1 + cap_e).bit_length() - 1
                w2 = (g + 1) + d + h1
                acc2 += ((1 << emax) - 1) << (SC - w2 - emax)
                p2E2 = 1 << E2
                for e in range(1, emax + 1):
                    C2 = C1_3h - (((1 << d) * ((1 << e) - 1)) * p2E2)
                    # C2 odd and >= 0 by e <= emax, hence > 0
                    C2_3h = C2
                    sh = d + e + E2 + BUMP
                    inner = 0                      # scale 2^ISC
                    for h2 in range(1, H2c + 1):
                        C2_3h *= 3
                        sh += 1
                        cap_f = C2_3h >> sh
                        if cap_f:
                            fm = (1 + cap_f).bit_length() - 1
                            inner += ((1 << fm) - 1) << (ISC - h2 - fm)
                    if inner:
                        acc3 += inner << (SC - ISC - w2 - e)
    return acc3, acc2


def main() -> None:
    mode = "MUTANT (every admissibility shift deepened by 1 bit)" if MUTATE else "normal"
    print(f"sigma3_exact: mode={mode}, caps G={G3} H1={H1} H2={H2}, "
          f"comparison caps (90,140)")

    # ---- anchors: dmax pattern (own code path) --------------------------
    pat = [dmax(1 + g) for g in range(15)]
    brk = next((g for g in range(60) if dmax(1 + g) != g // 2 + 1), None)
    print(f"dmax(g) g=0..14: {pat}")
    check("ANCHOR-dmax", brk == 11 and dmax(12) == 7,
          f"floor(g/2)+1 first fails at g={brk} with dmax={dmax(12)} "
          f"(the claim records g=11, dmax=7)")

    # ---- depth 1 and 2 at the comparison caps (90, 140) ------------------
    s1 = sigma1_fraction(90)
    check("ANCHOR-sigma1", Fraction(4, 7) < s1 <= Fraction(4, 7) + Fraction(219, 10**8),
          f"shat_1 - 4/7 = {float(s1 - Fraction(4, 7)):.6e} (recorded: +2.18e-6)")
    s2 = Fraction(sigma2_scaled(90, 140), 1 << SC)
    print(f"shat_1 = {s1.numerator}/{s1.denominator}")
    print(f"shat_2 = {s2.numerator}/{s2.denominator}")
    print(f"shat_1 rounded for display = {float(s1):.15f}")
    print(f"shat_2 rounded for display = {float(s2):.15f}")

    # ---- planted controls -------------------------------------------------
    # survivor plant: (g,d,h1,e,h2,f) = (4,1,1,1,1,1): alpha_3 <= 1 and the
    # engine's caps must admit it at every level.
    q = Fraction(2, 3)
    a3 = (2**1 - 1) * q**5 + 2 * (2**1 - 1) * q**6 + 4 * (2**1 - 1) * q**7
    E1, d = 5, 1
    C1 = 3**E1 - ((1 << d) - 1) * (1 << E1)
    emax_p = (1 + ((C1 * 3) >> (d + 6 + BUMP))).bit_length() - 1
    C2 = C1 * 3 - (1 << d) * ((1 << 1) - 1) * (1 << 6)
    fmax_p = (1 + ((C2 * 3) >> (d + 1 + 7 + BUMP))).bit_length() - 1
    check("PLANT-SURVIVE", a3 <= 1 and dmax(E1) >= 1 and emax_p >= 1 and fmax_p >= 1,
          f"alpha_3 = {float(a3):.4f} <= 1 and admitted (emax={emax_p}, fmax={fmax_p})")
    # dead plant: (g,d,h1) = (0,1,1): alpha_2 > 1 for every e, engine must
    # admit no e.
    a2min = (2**1 - 1) * q**1 + 2 * (2**1 - 1) * q**2
    C1d = 3**1 - 1 * 2**1
    emax_d = (1 + ((C1d * 3) >> (1 + 2 + BUMP))).bit_length() - 1
    check("PLANT-DEAD", a2min > 1 and emax_d == 0,
          f"alpha_2(min e) = {float(a2min):.4f} > 1 and engine admits emax={emax_d}")

    # ---- mutant mode stops here: the control's job is to flip the checks
    # above, not to pay for the depth-3 leg ---------------------------------
    if MUTATE:
        if FAILURES:
            print(f"\nRESULT: FAIL ({', '.join(FAILURES)})")
            sys.exit(1)
        print("\nRESULT: ALL CHECKS PASSED")
        return

    # ---- depth 3 (the six-fold sum) ---------------------------------------
    acc3, acc2_same = sigma3_scaled(G3, H1, H2)
    s3_lo = Fraction(acc3, 1 << SC)
    slack3 = Fraction(1, 2 ** (G3 + 1)) + Fraction(1, 2 ** H1) + Fraction(1, 2 ** H2)
    s3_hi = s3_lo + slack3
    s2_same = Fraction(acc2_same, 1 << SC)
    print(f"\nsigma_3 lower/upper bounds rounded for display: "
          f"{float(s3_lo):.15f}, {float(s3_hi):.15f}")
    print(f"exact tail allowance = {slack3}")
    print(f"sigma_3 lower value as exact dyadic rational: {s3_lo}")
    slack2_same = Fraction(1, 2 ** (G3 + 1)) + Fraction(1, 2 ** H1)
    check("CONS-depth2", s2_same <= s2 <= s2_same + slack2_same,
          f"same-caps depth-two sum and its tail bound bracket shat_2 at (90,140) "
          f"(diff {float(s2 - s2_same):.2e} <= slack {float(slack2_same):.2e})")
    check("MONO", s3_hi < s2 < s1, "sigma_3 < sigma_2 < sigma_1 strictly")
    dp3 = Fraction("0.066215276111")
    check("DP-3", dp3 <= s3_hi,
          f"Lemma E DP lower bound 0.066215276111 <= sigma_3 upper "
          f"(exact - DP = {float(s3_lo - dp3):.3e}, expected small positive)")

    # ---- Haar-law comparisons at depth 3 ----------------------------------
    print("\n=== depth-3 Haar alpha-test bounds (not finite-band counts) ===")
    print(f"1 - s3_hi lower-bounds the Haar alpha-test pass mass; "
          f"rounded value {float(1 - s3_hi):.15f}")
    print(f"s3_hi upper-bounds sigma_3; rounded value {float(s3_hi):.15f}")
    print(f"46*s3_hi, rounded for comparison = {float(46 * s3_hi):.6f}")
    print(f"42.7847*s3_hi, rounded for comparison = {float(Fraction(427847, 10000) * s3_hi):.6f}; "
          "42.7847 is a rounded census-growth constant")
    print(f"1/s3_lo upper-bounds the Haar alpha-test reduction; "
          f"rounded value {float(1 / s3_lo):.4f}")
    print("Finite counts and runtime require a cylinder construction and endpoint accounting.")
    print(f"DP(B=14) had sigma_3 >= 0.066215276111; exact deficit "
          f"{float(s3_lo - dp3):.3e} ({float((s3_lo - dp3) / s3_lo):.2e} relative)")

    # ---- verdict -----------------------------------------------------------
    if FAILURES:
        print(f"\nRESULT: FAIL ({', '.join(FAILURES)})")
        sys.exit(1)
    print("\nRESULT: ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
