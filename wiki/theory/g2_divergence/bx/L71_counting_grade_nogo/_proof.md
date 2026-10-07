---
name: theory/g2_divergence/bx/L71_counting_grade_nogo/_proof
desc: |
  Proof of L71 (counting-grade no-go): the witness family cited
  from L49, the two-line uniformity contradiction, the
  Abel-summation reduction of logarithmic to natural lower density
  (re-derived in full), and the counting-grade consequence with
  the per-member constants discipline made explicit.
tags: []
sources: []
created: 2026-07-23T21:45:00Z
updated: 2026-10-07T20:16:54Z
---

# theory/g2_divergence/bx/L71_counting_grade_nogo/_proof

[[theory/g2_divergence/bx/L71_counting_grade_nogo/_index|..]]

***

Throughout, A is the class of (2,3) parity systems satisfying
Ax1-Ax3 with the canonical definitions of
[[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]], and A_P is
its parity-coherent subclass (pi(x) = s(x) mod 2 for all x, axiom
Ax-P). "Derivable from Ax1-Ax3 (+ Ax-P)" means: true in every
member of A (respectively A_P), each at its own finite constants.
The proof is by citation into the two-track witness family of
[[theory/g2_divergence/b2/L49_two_track_witness/_index|L49]]: that page owns the
construction and its machine verification, and this page adds only
the inference layer, given in full.

## Step 1: the witness family (cited)

L49 constructs, for every integer m >= 3, an explicit member
S_W(m) = (Z_{>=1}, T_W, s, pi) of A_P with constants
(C0, C1, C2) = (1, 11 m, 2), whose bad set

B_W(m) := {x : the T_W-orbit of x is disjoint from s^{-1}(1)}

has lower natural density at least 1 - 1/m:
liminf_N #(B_W(m) cap [1, N]) / N >= 1 - 1/m. The family's
membership in A_P (hence A), its uniform itinerary discrepancy
C2 = 2, its per-member branch constant C1 = 11 m, and the density
floor are all proved and machine-checked on L49; nothing below
re-proves or modifies them. This claim asserts part (i) exactly as
that family delivers it.

## Step 2: the no-go (ii)

**Natural density.** Let Q be any statement derivable from Ax1-Ax3
(+ Ax-P), and suppose Q entailed "the lower natural density of B_S
is at most 1 - delta" for some fixed delta > 0, uniformly over
members. Pick an integer m >= 3 with m > 1/delta. Then S_W(m) is
a member of A_P (hence of A), so Q holds in S_W(m); but its bad set
has lower density >= 1 - 1/m > 1 - delta. Contradiction. "B_S is
null in natural density" is the boundary instance (every delta < 1
works), so it too is underivable.

**Logarithmic density.** The same witnesses settle the logarithmic
clause, because lower logarithmic density dominates lower natural
density. Let S subset Z_{>=1} have lower natural density
d := liminf_N S(N)/N, where S(N) := #(S cap [1, N]). By Abel
summation, sum over n in S, n <= N of 1/n equals
S(N)/N + integral_1^N S(t)/t^2 dt. Fix epsilon > 0 and T with
S(t)/t >= d - epsilon for all t >= T. Then
integral_1^N S(t)/t^2 dt >= (d - epsilon)(log N - log T), so
(1/log N) sum_{n in S, n <= N} 1/n >= (d - epsilon)(1 - log T /
log N), whose liminf in N is >= d - epsilon; letting epsilon -> 0
gives lower log density >= d. (Averaging by the weights 1/n cannot
lower a liminf.) Hence B_W(m) also has lower logarithmic density
>= 1 - 1/m, and the two-line argument above runs verbatim with
"logarithmic density" in place of "natural density". QED (ii).

## Step 3: the counting-grade consequence (iii)

[[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]] derives the
Terras-type and Korec-type statistics from Ax1-Ax3 alone, in
constant-free per-member form: every member of A satisfies them at
its own finite constants. In particular every S_W(m) satisfies
them -- the limiting rates are member-independent while the
finite-N thresholds and error terms grow with m through C1 = 11 m,
and no m-uniform finite-N form is claimed. Adjoining those
statistics (or any other consequence of the axioms) to a candidate
Q changes nothing in Step 2: the conjunction still holds in
S_W(m), whose bad set still has lower density >= 1 - 1/m. So the
Terras/Everett/Korec-grade counting inputs, as axiomatized, are
jointly consistent with bad sets of lower density arbitrarily close
to 1, and cannot yield d(B_S) = 0 in any density notion. QED (iii).

## Scope

- **Model-internal only.** B_S is the kind-3, model-internal bad
  set. Nothing here concerns the genuine map's bad set: the
  witnesses are models, and the theorem is about what the AXIOMS
  can prove, not about the integers.
- **Grades outside Ax1-Ax3/Ax-P.** The Tao-grade axioms and the
  backward (Krasikov-Lagarias) grade are out of scope here; the
  S_W family in fact survives both -- it admits the full backward
  package with both of its attractors floored -- and those
  extensions of the no-go are their own claims (Tao grade: L437,
  with the compliance verdicts of L435; backward grade: L99,
  L100).
- **Relabeling-covariance context (inform, not support).** The
  witnesses arise from the genuine map by order isomorphisms, so
  uniform counting floors transfer into them with the same exponent
  and the constant multiplied by (2 lambda)^(-theta)
  (relabeling covariance, claim id L53); this is independent
  evidence that any input emptying the bad set must consume
  additive/2-adic label structure rather than counting, but it
  carries no load in the proof above.
