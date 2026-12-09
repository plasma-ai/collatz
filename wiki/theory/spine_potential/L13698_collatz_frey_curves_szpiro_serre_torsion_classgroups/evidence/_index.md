---
name: theory/spine_potential/L13698_collatz_frey_curves_szpiro_serre_torsion_classgroups/evidence
desc: |
  Exact integer and Fraction verification suite (12 checks) for L13698:
  globally minimal semistable Collatz Frey invariants, split/non-split
  Tamagawa laws (including p = 3 split iff E == k mod 2), 3-square curve
  j-invariant and universal non-CM, precision-dependent L13653 / L13637 /
  L13669 / L13668 dominance, Dedekind cancellation on Q(sqrt(-3)), elementary
  divisor and 2-descent bounds, quadratic-twist collapse, prime-conductor
  controls, and modular curve genera g_0(N).
tags: []
sources: []
created: 2026-12-08T06:00:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/spine_potential/L13698_collatz_frey_curves_szpiro_serre_torsion_classgroups/evidence

[[theory/spine_potential/L13698_collatz_frey_curves_szpiro_serre_torsion_classgroups/_index|..]]

[[theory/spine_potential/L13698_collatz_frey_curves_szpiro_serre_torsion_classgroups/evidence/main.py|main.py]]: Executable verification suite (12 checks) for `L13698`.

***

Run from the repository root:

    uv run --no-sync python -O \
        wiki/theory/spine_potential/L13698_collatz_frey_curves_szpiro_serre_torsion_classgroups/evidence/main.py

Exit status 0 means all 12 checks passed. Both the default run and `--quick`
complete in under one second using exact Python `int`, `Fraction`, and `math`
arithmetic. The program reads no external files and writes no files.

**What is checked.**

1. **Clause (a1) globally minimal semistable Frey curves (3 checks).**
   Verifies exact Weierstrass invariants, `gcd(c_4, Delta_min) = 1`,
   `c_4 = (A_0^2 + B_0^2 + C_0^2)/2 in [(3/4) M^2, M^2]`, `N_E = rad(Delta_min)`,
   exact split/non-split Tamagawa numbers (including `p = 3` split iff
   `E == k (mod 2)`), `|Delta_min| >= 225` (hence `j not in Z` on all
   admissible triples, including `(-5, 16, 11)` where `v_3(j) = 3`),
   `v_3(j) = -2k` on F1 (`k >= 1`), and `4 * 2^omega(D) <= Tam <= prod m_p`
   across Family F1 and Family F2 curves.
2. **Clause (a2) 3-square Collatz elliptic curves (1 check).** Verifies
   `U + V = W`, `3 nmid rho(w')`, exact `d`-independent `j`-invariant, and
   `v_3(j) = -2(o_(t_2) - o_(t_1)) < 0` across words, triples, and shifts.
3. **Clause (b) Szpiro dominance, divisor bound, and Dedekind cancellation (4 checks).**
   Verifies `L13637` vs. `L13669.OverRationals` (`72m + 210` vs. `12m + 90`),
   `(64/27)^(1/6) = 2/sqrt(3)`, `L13669.OverField` `10^(224.08...)`, exact
   `L13653` vs. `L13637`/`L13669.OverRationals` crossovers (`m = 5` and
   `m = 40` on `log_2 log_2 log_2 C` for `M <= C |D|^(1 + 1/(m+1))`), direct `(e, f)` Dedekind cancellation on
   `Q(sqrt(-3))`, and the elementary divisor bound
   `prod v_p(Delta) <= j^(2^j) |Delta|^(1/j)`.
4. **Clause (c)-(d) class groups, 2-descent, twist collapse, and prime controls (4 checks).**
   Verifies `|D_(K_D)| <= 4 D` (including square-collapse `d_sf = 1` cases),
   Robin's 2-descent bound on primorials, quadratic-twist identity
   `X = x_0 X', Y = x_0^2 Y'` with prime/squarefree controls (`-139, 5, 13, -7153`),
   and modular curve genera `g_0(1) = g_0(2) = g_0(3) = g_0(6) = 0` vs.
   `g_0(30) = 3, g_0(78) = 11, g_0(834) = 137`.

**What the run cannot show.** The provisional statements-only imports
`L13668`, `L13669`, `L13637`, `L13653`, `L13644`, `L13663`, `L13670`,
`L13660`, and `L13659` are assumed as hypotheses; this script verifies all
unconditional invariants, Tamagawa laws, dominance inequalities, and controls.
