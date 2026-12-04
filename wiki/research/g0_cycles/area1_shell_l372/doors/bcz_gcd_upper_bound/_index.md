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
status: open
created: 2026-07-23T23:01:20Z
updated: 2026-12-04T02:53:16Z
---

# research/g0_cycles/area1_shell_l372/doors/bcz_gcd_upper_bound

[[research/g0_cycles/area1_shell_l372/doors/_index|..]]

***

**Target.** Prove an effective gcd bound of subspace-theorem shape on
Bohm–Sontacchi pairs:
log gcd(rho(w), D) <= eps * A uniformly off the trivial-necklace
powers, for some eps small enough that (with the effective
irrationality measure for log2 3) eps * A beats log D on the
cycle-relevant cells; conclude finiteness of both twins'
nontrivial cycles, completed below threshold by the verified
floor.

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

**Literal parse instrument and its scope.** The gap this door owns on
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/_index|s_unit_ascent_path]]
link 7 — a finite rank/run decomposition writing every remaining
cycle-shaped rho(w) as a controlled moving-target S-unit sum — has an exact
conditional instrument in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/parse_collapse/_index|literal parse reconstruction]].
For a supplied concatenation of u = s_{r-1} and v = s_{r-2}, set
W = D(v) rho(u) - rho(v) D(u), and let S_u sum
2^{P_h} 3^{K-Q_h-|u|} over the u-block starts (Q_h,P_h). Telescoping gives
D(v) rho(w) - rho(v) Delta = W S_u. With M' equal to the number of
u-blocks and T = 3^K/Delta, the full corridor E_i < i alpha + 1 implies
nondivisibility when Delta > 0, M' > 0 and
q_{r-1} > log_3(2 M' T). The proof and 300 deterministic checks are
author-recorded. The cap consumes the Archimedean corridor and closure
divisibility together.

This instrument does not complete link 7. At a fixed basis, the literal
term count and normalized positive sum are unbounded even in the corridor,
and T is unbounded along positive convergent cells. At every depth and cut,
the parser accepts only letters 1 and 2, hence only m = A-K. An explicit
cofinal omitted family meets every fixed m, including m >= 92, outside the
small shells. For m >= 2 this omitted family is a one-defect circuit word,
whose integer realizations are excluded by the source-qualified
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/integral_cycle_bound|integral circuit argument]];
it is not a surviving integral complement. Conversely, the cap excludes
s_5^6 s_4^5 at (306,485), whose
minimum necklace height area is 6 and whose rational cycle spans more than
a factor of 2: top-band containment cannot be strengthened to containment
in the small shells. These statements concern the literal parser, leaving
other representations and solutionhood-dependent reductions open.

The reconstruction names four cells and checks both adjacent parse bases
there, including a 120/120 missed-cap control. The recorded 119/119
exclusions and 120/120 misses at four unnamed cells do not specify their
populations; the new table neither identifies nor refutes them. The
function-field comparison preserves the identity, with its extra Wronskian
factor 1+t, but the cap's domain and corridor do not hold for the committed
witnesses at (7,14) and (15,30).

The next global interface remains the general 1-run formula on the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/quotient_t_slice_pipeline/_index|quotient_t_slice_pipeline]]
route: it accepts the omitted larger letters, but needs a theorem controlling
its unbounded number of terms or its exceptional families.

**Sign stratification.** D > 0 is the Collatz fiber; the
exceptional locus at the odd-branch fixed point is x = -1
(negative, excluded) versus x = +1 for the 3n-1 twin; the subspace
leg consumes Archimedean smallness of 2^A 3^{-K} - 1 on the D > 0
side.

**Source comparison and next test.** The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/parse_collapse/source_comparison|quantifier-gap memo]]
gives the fixed-K specialization of Levin's Theorem 1.1 (claims checked),
including the origin and coprimality hypotheses and its unclassified
exceptional union. It supplies no uniform result for growing K or effective
threshold. The same account proves an elementary effective K = 2 bound:
for n = |A-2b| > 0, gcd(2^b+3,2^A-9) < 6^{floor(sqrt(2n))}; on A = 2b
the gcd is exactly 2^b+3. Its mechanism is a second independent
multiplicative relation modulo the gcd. The next discriminating test is
whether the K = 3 carry and conductor force an analogous small
multiplicative group outside explicit exceptional exponent planes. No such
relation or unbounded-rank theorem is supplied by the literal parse.
To advance link 7, this test must expose a relation modulo the whole word's
gcd with nonzero determinant bounded by C A^{2-delta}, for effective C and
delta > 0 independent of the number of runs, and a controlled exceptional
class. The elementary group bound would then give a sublinear logarithmic
gcd bound. A result confined to three-letter subwords does not provide
this interface, since their carries need not share the whole word's gcd.

**A reported form with constants.** In this door's letters, with
g = gcd(A, K), the floor DEN asks that log2 d_w >= c A / g - C log2(2A)
for every primitive word of a cell with 0 < A - K log2 3 < 1/4. As
reported, and not derived, DEN would give L526 when C/c <= 2500, and a
quadratic form at d_w = 1 would give it for every constant up to
183.56;
[[research/g0_cycles/integer_root_arithmetic/denominator_floor|the page on the denominator floor has both thresholds with their argument, and the one norm lemma reported for the floor]].
