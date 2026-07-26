---
name: g0_cycles/L372_area1_shell/doors/bcz_gcd_upper_bound
desc: |
  Open door: G0 as a gcd UPPER bound. A fibration lemma sends every
  word at cell (K, A) to the unique primitive 3x+d cycle it
  realizes, with d = D/gcd(D, rho); so "no nontrivial cycles"
  becomes "gcd(rho, D) < D off the trivial-necklace powers" — the
  exact object of Bugeaud–Corvaja–Zannier / Levin subspace
  machinery. Sampled decay of log_D(gcd) is BCZ-shaped; the road is
  months-scale theory, unwalked.
tags: []
sources: []
statement: |
  Prove a subspace-theorem gcd bound on Bohm–Sontacchi pairs:
  log gcd(rho(w), D) <= eps * A uniformly off the trivial-necklace
  powers, for some eps small enough that (with the effective
  irrationality measure for log2 3) eps * A beats log D on the
  cycle-relevant cells; conclude finiteness of both twins'
  nontrivial cycles, completed below threshold by the verified
  floor.
status: open
created: 2026-07-23T23:01:20Z
updated: 2026-07-23T23:01:20Z
---

# g0_cycles/L372_area1_shell/doors/bcz_gcd_upper_bound

[[g0_cycles/L372_area1_shell/doors/_index|..]]

***

**The reduction.** Every word w at cell (K, A) realizes exactly one
primitive 3x+d cycle with d_w = D/gcd(D, rho_w), D = 2^A - 3^K (a
fibration lemma, machine-verified in its source campaign). The G0
question is therefore a gcd upper bound: full gcd = integer 3x+1
cycle, and gcd(rho, D) is a rotation-class invariant — a statement
about necklace conductors, which is this claim's frame (the
conductor D_j and its certificate primes; the Wronskian rigidity
package). A bound log gcd <= eps * A off the trivial-necklace
powers, with eps beating log D via the effective irrationality
measure of log2 3, gives finiteness for both twins at once, and the
verified floor closes the finite remainder.

**Why this is the subspace theorem's shape.** gcd(2^A - 3^K, rho)
with rho a 2-3-power sum is the moving-target gcd problem of
Bugeaud–Corvaja–Zannier and Levin (Invent. 2019, incl. moving
targets). The staircase: fixed run-rank via Levin as-is; a Vojta
pencil with explicit r(k); GCD bounds via explicit Pade
approximants at (2, 3) with geometric coefficients and the subsum
floor of [[g0_cycles/L184_cycle_subsum_nondegeneracy/_index|L184]];
exceptional families killed by word rigidity.

**Recorded calibration (its source campaign, not re-run here).** A
census with refutation intent failed to refute the shape: the only
full-gcd words found are trivial-necklace powers plus the twin
17-cycle's rotations, and the sampled maximum of log_D(gcd) decays
0.70 -> 0.21 over K = 20 -> 60 — the BCZ decay shape. This claim's
own known-cycle probe (five cycles satisfying x D = c rho, the
17-cycle at the non-convergent cell (7, 11)) is the same fibration
read at the realized points.

**Sign stratification.** D > 0 is the Collatz fiber; the
exceptional locus at the odd-branch fixed point is x = -1
(negative, excluded) versus x = +1 for the 3n-1 twin; the subspace
leg consumes Archimedean smallness of 2^A 3^{-K} - 1 on the D > 0
side.

**First test.** Write the exact quantifier gap between Levin's
strongest moving-target theorem and the staircase-sum statement
needed here; then prove the bounded-K / moving-A sub-case. The
first leg is a memo, not a computation; the full program is
months-scale theory.
