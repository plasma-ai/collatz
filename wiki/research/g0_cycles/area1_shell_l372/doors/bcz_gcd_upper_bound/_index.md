---
name: research/g0_cycles/area1_shell_l372/doors/bcz_gcd_upper_bound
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
  Prove an effective gcd bound of subspace-theorem shape on
  Bohm–Sontacchi pairs:
  log gcd(rho(w), D) <= eps * A uniformly off the trivial-necklace
  powers, for some eps small enough that (with the effective
  irrationality measure for log2 3) eps * A beats log D on the
  cycle-relevant cells; conclude finiteness of both twins'
  nontrivial cycles, completed below threshold by the verified
  floor.
status: open
created: 2026-07-23T23:01:20Z
updated: 2026-10-07T20:35:49Z
---

# research/g0_cycles/area1_shell_l372/doors/bcz_gcd_upper_bound

[[research/g0_cycles/area1_shell_l372/doors/_index|..]]

***

**The reduction.** Every word w at cell (K, A) realizes exactly one
primitive 3x+d cycle with d_w = D/gcd(D, rho_w), D = 2^A - 3^K (a
fibration lemma, machine-verified at its original derivation and not
re-run here). The G0
question is therefore a gcd upper bound: full gcd = integer 3x+1
cycle, and gcd(rho, D) is a rotation-class invariant — a statement
about necklace conductors, which is this claim's frame (the
conductor D_j and its certificate primes; the Wronskian rigidity
package). A bound log gcd <= eps * A off the trivial-necklace
powers, with eps beating log D via the effective irrationality
measure of log2 3, gives finiteness for both twins at once; the
verified floor closes the finite remainder only if the bound is
effective, and neither Levin's Theorem 1.1 nor the
Bugeaud–Corvaja–Zannier theorem prints an effective form (BCZ's
Remark (5) says their method does not compute the threshold).

**Why this is the subspace theorem's shape.** gcd(2^A - 3^K, rho)
with rho a 2-3-power sum is the moving-target form of the
Bugeaud–Corvaja–Zannier / Levin gcd problem (Levin, Invent. Math.
215 (2019), Theorem 1.1, p. 494, fixes f and g and varies only u
in Gamma; neither print has a moving-target theorem). The
staircase: fixed run-rank via Levin as-is; a Vojta
pencil with explicit r(k); GCD bounds via explicit Pade
approximants at (2, 3) with geometric coefficients and the subsum
floor of [[theory/g0_cycles/L184_cycle_subsum_nondegeneracy/_index|L184]];
exceptional families killed by word rigidity.

**Recorded calibration (from its original derivation, not re-run here).** A
census with refutation intent failed to refute the shape: the only
full-gcd words found are trivial-necklace powers plus the twin
17-cycle's rotations, and the sampled maximum of log_D(gcd) decays
0.70 -> 0.21 over K = 20 -> 60 — the BCZ decay shape. This claim's
retained positive control (the full cell (7, 11), whose exactly seven
hits are the rotations of the twin 17-cycle word, with the cycle
elements recomputed from x = c rho / D) is the same fibration read at
a realized point; the 17-cycle's cell is non-convergent.

**Recorded instrument (from its original derivation, not re-run here): the
parse-collapse route to the run decomposition.** The gap this door
owns on
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/_index|s_unit_ascent_path]]
link 7 — a finite rank/run decomposition writing every remaining
cycle-shaped rho(w) as a controlled moving-target S-unit sum — has a
recorded first object: a master parse identity
D(v) * rho(w) - rho(v) * D = W * S_u (verified exact on 300/300
instances at its original derivation), whose corridor cap
E_i < i * alpha + 1 excludes every {s_{r-1}, s_{r-2}}-parsable word at
every Delta > 0 cell once q_{r-1} > log_3(2 M' T); the exclusion fired
119/119 at four cells including rung-sum tower cells, with 120/120
controlled misses below the bar. The cap consumes Archimedean corridor
structure jointly with the closure divisibility (L5-compliant by
construction), and it converges with the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/quotient_t_slice_pipeline/_index|quotient_t_slice_pipeline]]
route, which measures the quotient the parse identity controls. Posed
sub-problem: file the identity as link 7's run-decomposition route.
Flagged reconstruction-owing at filing: the recorded row does not
exhibit its own objects (the block operands v and u of the parse, the
cofactor W, the block sum S_u, or the constants M', T), so it cannot
be carried as warrant — the filing must reconstruct the identity and its
verification data before any standing is claimed for it.

**Sign stratification.** D > 0 is the Collatz fiber; the
exceptional locus at the odd-branch fixed point is x = -1
(negative, excluded) versus x = +1 for the 3n-1 twin; the subspace
leg consumes Archimedean smallness of 2^A 3^{-K} - 1 on the D > 0
side.

**First test.** Write the exact quantifier gap between Levin's
strongest theorem (Theorem 1.1, p. 494, fixed f and g) and the
staircase-sum statement
needed here; then prove the bounded-K / moving-A sub-case. The
first leg is a memo, not a computation; the full program is
months-scale theory.
