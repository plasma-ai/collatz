---
name: theory/g2_divergence/L13686_effective_bcz_gcd_conductor_order_and_vojta_blowup/evidence
desc: |
  Exact int, Fraction Gaussian elimination, GF(2)[t] polynomial GCD,
  and asymptotic verification suite (21 checks) for L13686: BCZ
  telescoping and primitivity, full-rank hyperplane polynomial map,
  uniform r < 27/eps^3 and -1/3 feasibility, generalized conductor
  telescoping and linear-r order scaling, Bl_((1,1))(P^1 x P^1)
  intersection ring, 5-chart blowup atlas and Bounded-H L328 escape,
  tower comparison, and GF(2)[t] Frobenius fence.
tags: []
sources: []
created: 2026-12-08T05:20:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/g2_divergence/L13686_effective_bcz_gcd_conductor_order_and_vojta_blowup/evidence

[[theory/g2_divergence/L13686_effective_bcz_gcd_conductor_order_and_vojta_blowup/_index|..]]

[[theory/g2_divergence/L13686_effective_bcz_gcd_conductor_order_and_vojta_blowup/evidence/main.py|main.py]]: Executable verification suite for `L13686`.

***

Run from the repository root:

    uv run --no-sync python -O \
        wiki/theory/g2_divergence/L13686_effective_bcz_gcd_conductor_order_and_vojta_blowup/evidence/main.py

Exit status 0 means all 21 checks passed. Both the default run and
`--quick` complete in under one second using exact Python `int`,
`Fraction`, bitmask `GF(2)[t]` algebra, and floating-point asymptotic
checks. The program reads no external files and writes no files.

**What is checked.**

1. **Clause (a) effective BCZ moving-GCD (11 checks).** Verifies exact
   telescoping `L_i(X) = y_i` and primitivity `gcd(X) = 1` for
   `m = 1..30`, full column rank of `c -> P(u, v)` via exact `Fraction`
   Gaussian elimination at `(k, h) in {(2, 3), (3, 4)}`, AM-GM
   parameter bounds and `L328` Rhin dominance over `eps in [0.01, 0.5]`,
   `-1/3` feasibility at `log_2 log_2 m in {10^5, 10^6, 10^9}`, uniform
   analytic bound `r < 27/eps^3` across `(0, 1/2]`, and the
   multiplicatively dependent negative control `(a, b) = (2, 4)`.
2. **Clause (b) effective conductor order growth (6 checks).** Verifies
   generalized telescoping `L_i(X) = 2^(h S) y'_i`, exact `2^(h S)`
   divisibility, and primitivity `gcd(X) = 1` across 5 supercritical
   conductors `(Delta, S)`, plus linear-`r` feasibility at
   `c = 0.25` and `log_2 log_2 L in {10^5, 10^6, 10^9}`.
3. **Clause (c) Silverman blowup, `L328` escape, and Frobenius fence (4 checks).**
   Verifies `K + D = E, A^2 = 2, E^2 = -1, D . E = 0` on
   `Bl_((1,1))(P^1 x P^1)`, checks the 5-chart blowup cover, the
   `P = (3^(2^j), 3^(2^(j+1)))` one-sided height counterexample
   (`v_2(u - 1) = j + 2`), and the `Bounded e H` `L328` escape inequality
   `2^e - 1 < 2^(m/(360 e^13.3))` at `m = ceil(360 e^14.3)`, checks the
   full-tower separation between `L13653` and `L13674` at `eps = 0.1`,
   and checks the `GF(2)[t]` Frobenius fence witness
   `w = (6, 2, 1, 1, 1, 1, 2)` (`deg gcd = 8 >= 7`).

**What the run cannot show.** The provisional statements-only imports
`L13653` and `L13674` (and `L13677(b)`) are assumed as hypotheses; this
script checks the algebraic, geometric, and asymptotic steps of the
deduction from them.
