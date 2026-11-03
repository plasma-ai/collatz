---
name: theory/g0_cycles/L84_shift_twisted_symmetrization_identities
desc: |
  L84 (shift-twisted symmetrization identities): the ordered k-slot
  sum of the cycle-equation congruence frame is an exact ray sum of
  incomplete doubling-orbit sums P_L(c) over anchored staircase
  coefficients; partition-lattice symmetrization closes inside the
  family {P_L(c)} at k = 2, 3; the k = 2 defect is a two-direction
  ray asymmetry, and the spike corollary yields the two-sided
  avoider criterion. Map-free, sign-indifferent; excludes nothing
  itself. Proved.
tags: []
sources: []
id: L84
statement: |
  In the group ring Z[Z/p] (p an odd prime, p != 3; basis [c],
  product [x][y] = [x+y]), with window sums
  P_L(c; s) = sum_{q=s}^{s+L-1} [c 2^q], P(c) = P_n(c; 0), and the
  ordered k-slot sum E_k(a_1..a_k) = sum_{0 <= q_1 < ... < q_k <=
  n-1} [sum_i a_i 2^{q_i}] for arbitrary weights a_i (staircase
  a_i = t 3^{k-i} in the cycle-equation application): (i) gap
  decomposition -- E_k = sum over gap vectors g (|g| <= n-1) of
  P_{n-|g|}(c(g)), with anchored staircase coefficient
  c(g) = sum_j a_j 2^{G_j}; (ii) partition-lattice symmetrization
  at k = 2, 3 -- E_2(a,b) + E_2(b,a) + P(a+b) = P(a) P(b), and the
  S_3 sum of E_3 equals P(a)P(b)P(c) - P(a+b)P(c) - P(a+c)P(b) -
  P(b+c)P(a) + 2 P(a+b+c); every collision term stays inside the
  closed family {P_L(c)}; (iii) mirror form at k = 2 -- E_2(a,b)
  and E_2(b,a) are the two directions of the single two-sided
  coefficient ray c_g = a + 2^g b (g in Z), so the ordered defect
  is exactly the ray's two-direction asymmetry; (iv) spike
  corollary -- N_0^{unpinned} = sum_{g : c(g) = 0} (n - |g|)
  exactly, with the k = 2 staircase closed form N_0 =
  sum_{1 <= g <= n-1, 2^g = -3 (mod p)} (n - g), and the two-sided
  avoider criterion: p avoids the k = 2 window of length n iff -3
  is not in <2> mod p (order obstruction) or ind_2(-3) has no
  representative in [1, n-1] (range obstruction); both branches
  are inhabited (p = 17 order; p = 13 range, first hit sharp at
  n = 11). Sign-indifferent, map-free; excludes nothing by itself.
  [map: cycle-equation side (map-free); no orbit dynamics enter]
status: proved
tier: 0
lean: Collatz.L84.claim
depends_on: []
created: 2026-07-23T17:05:00Z
updated: 2026-10-07T22:39:10Z
---

# theory/g0_cycles/L84_shift_twisted_symmetrization_identities

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L84_shift_twisted_symmetrization_identities/_proof|_proof]]: Proof of L84: the gap decomposition of the ordered k-slot sum
into anchored ray windows, the k = 2 and k = 3 partition-lattice
symmetrization identities, the two-sided mirror form, and the
spike/avoider corollary, all as identities in the group ring
Z[Z/p].

[[theory/g0_cycles/L84_shift_twisted_symmetrization_identities/evidence/_index|evidence/]]: Machine evidence for L84: gap decomposition, symmetrization and
mirror identities checked entrywise in Z[Z/p] over prime/window
batteries including degenerate weights, the spike corollary and
k = 2 closed form, the avoider-criterion witnesses (p = 17 order
branch, p = 13 range branch sharp at n = 11, p = 5 hit control),
and the avoider rungs at tight windows against an independent DP.
Exit 0 = green; ~0.1 s quick, ~0.2 s full.

***

**Significance.** This is the structural/analytic normal form of the
same nested sums whose computational normal form is
[[theory/g0_cycles/L59_unipotent_transfer_matrix_identity/_index|L59]]:
where L59 turns the residue census into an O(nkp) dynamic program,
L84 says what the sums ARE — exact sums of incomplete doubling-orbit
sums P_L(c) along coefficient rays. Three consequences carry the
weight. First, the ordered-vs-unrestricted defect needs no new
bounding theory at the algebraic level: the ordered sum is a
canonical ray sum, symmetrized combinations are factorized products
minus collision terms, and every collision term stays inside the one
closed family {P_L(c)} — the shift twist (weights that differ by
doubling shifts) is precisely what keeps the calculus closed. Second,
the spike corollary makes the zero-hit count N_0 exactly a sum of
translation slacks over vanishing anchored coefficients, which at
k = 2 collapses to a single discrete-logarithm condition
2^g = -3 (mod p) and yields the two-sided avoider criterion with both
branches machine-witnessed. Third, the mirror form localizes the
k = 2 asymmetry to the two directions of one two-sided ray. The
joint-group continuation with two shift parameters — over H = <2, 3>,
which is larger than the doubling orbit exactly when 3 is not in it — is
the two-shift normal form
[[theory/g0_cycles/L85_two_shift_normal_form/_index|L85]].

**Where the analytic gap sits.** Every object above is a sum of
window sums P_L(c) with L <= n - 1 < 2k on tight rungs (n/k < 2
there), while p can be exponential in k. Completion-type character
bounds need L >> sqrt(p) log p to beat the trivial bound, so in the
tight window the canonical form yields NO nontrivial cancellation
bound from classical inputs. The identities localize the remaining
analytic question of this route to exactly: nontrivial bounds for
P_L(c) with L << sqrt(p), or a non-analytic use of the ray
structure.

**Scope honesty (map-free, sign-indifferent, calibration regime).**
No orbit dynamics enter; the identities hold for arbitrary weights,
and the 3n-1 twin produces the SAME staircase coefficients c(g) — the
two systems differ only in which (n, k) windows are admissible, so
any exclusion built on these identities must consume the window range
explicitly (the p = 13 witness shows range-blocking is real and
sharp). The claim excludes nothing by itself. Moreover, by
[[theory/g0_cycles/L46_records_are_rungs/_index|L46]] (its T7, conditional
on H(V): every positive integer up to V = 2^68 or 2^71 reaches 1) no
nontrivial positive cycle of the shortcut map has odd-step count below
R* = 72,057,431,991, so all small-rung structure here (avoiders,
spikes) is calibration of the machinery, not load-bearing exclusion.

**How to verify.** Run `evidence/main.py` (fractions of a second in
both modes). It re-implements the group ring directly as integer
coefficient vectors and checks (i)-(iii) entrywise over prime/window
batteries with staircase, arbitrary, and degenerate weights; the
spike corollary against enumeration both pinned and unpinned; the
k = 2 closed form on a 21-pair battery; the three named witnesses
with strict positivity where hits are claimed; and the avoider rungs
(k, p) in {(3,5), (4,47), (5,13), (7,83), (8,233), (11,7727)} at
their tight windows, where enumeration, ray count, and an independent
unpinned DP all give N_0 = 0 with binomial checksums, against the
hitting controls (7,23), (8,7), (11,11).

**Standing.** Proved; the proofs are elementary reindexings and an
inclusion-exclusion over the partition lattice, valid over any
commutative ring through the group-ring reading. The declaration named
in the `lean:` field, `Collatz.L84.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
tier stays as recorded. Open work lives
downstream: short-window bounds for P_L(c) (the localized analytic gap
above), and the two-shift refinement in
[[theory/g0_cycles/L85_two_shift_normal_form/_index|L85]].
Author-recorded (tier 0): no independent verification record (subject
paths, date, scope, verdict) is retained under `evidence/verify/`; the standing rests
on the proof and evidence named here.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim in the rung-and-counting stratum: the staircase's ordered slot
sums symmetrized into incomplete geometric orbit sums, map-free and
excluding nothing itself]].

## Roadmap

- [x] Proved: elementary reindexings and a partition-lattice
  inclusion-exclusion, valid over any commutative ring; machine
  evidence green with both avoider branches witnessed.
- [ ] Tier 1: an independent fresh-context refutation review under the
  verification contract, with its report (subject paths, date, scope,
  verdict) and a distinct grader's grade retained under
  `evidence/verify/`.
- [ ] The localized analytic gap: nontrivial bounds for P_L(c) with
  L << sqrt(p) — tight rungs have L <= n - 1 < 2k while p can be
  exponential in k, below every completion-type threshold — or a
  non-analytic use of the ray structure.

**Next:**

1. Attack the short-window regime directly: any nontrivial cancellation
   bound for P_L(c) below the sqrt(p) log p completion threshold moves
   this route.
2. Work the same gap in the two-shift coordinates of
   [[theory/g0_cycles/L85_two_shift_normal_form/_index|L85]], where it takes
   its cleanest corner-vs-box form.

## Research

Approaches and exploratory work concerning L84 are collected in
[[research/g0_cycles/shift_twisted_symmetrization_identities_l84/_index|its research collection]].
