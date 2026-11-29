---
name: theory/g2_divergence/kl/L99_sw_full_package
desc: |
  L99 (S_W full package): the two-track witness S_W admits the full
  backward package BX(+1, K) at every level K including infinity
  (piecewise conjugacy labels = track index mod 3^k; every unit eps
  by gauge); both attractors carry the x^(1/4) engine floor;
  variants S_W' and S_W(m) comply likewise. Hence Ax1-Ax3 plus full
  BX plus O(1) discrepancy are jointly consistent with a bad set of
  lower density >= 1/5 (1 - 1/m with Ax-P). Proved; map: model
  member S_W.
tags: []
sources: []
id: L99
statement: |
  Class A of (2,3) parity systems and its axioms Ax1 (counting,
  constant C0), Ax2 (branch geometry, constant C1), Ax3 (itinerary
  equidistribution, constant C2) are those of L32; the backward
  package BX(eps, K) (label axioms BX0-BX3 with unit gauge eps and
  level K, the eps-gauge lemma, the even/odd backward maps E and O)
  is that of L96; the engine floor is L97(i); the two-track witness
  S_W = (Z+, T, s = id, pi) with constants (C0, C1, C2) = (1, 4, 2)
  -- tracks F = 5 Z+ (planted cycle {5, 10}) and G = Z+ minus 5 Z+
  (order isomorphism g(4q + r) = 5q + r, r in {1, 2, 3, 4}; true
  cycle {1, 2}), each conjugate to the genuine shortcut map T0 --
  and its variants S_W' (parity-preserving) and S_W(m) are those of
  L49. Then: (i) FULL COMPLIANCE: S_W satisfies BX(+1, K) for EVERY
  level K in {1, 2, ...} union {infinity}, with the piecewise
  conjugacy labels lambda_k(x) = (track index of x) mod 3^k -- and
  hence, by the gauge lemma, BX(eps, K) for every unit eps -- with
  the backward maps explicitly E(5n) = 10n, E(g(n)) = g(2n), and O
  defined exactly at index = 2 mod 3, where O(5n) = 5 (2n - 1)/3
  and O(g(n)) = g((2n - 1)/3). (ii) BOTH ATTRACTORS FLOORED: with
  s~ = s + 2 C1 = s + 8, the engine applies to the off-cycle
  unit-label roots 20 (basin of the planted cycle) and 4 (basin of
  the true cycle): #{z in Anc(20) : z <= x} >= (1/2) (x/28)^(1/4)
  for all x >= 28, and #{z in Anc(4) : z <= x} >= (1/2)
  (x/12)^(1/4) for all x >= 12. (iii) VARIANTS: S_W' satisfies
  BX(+1, K) for all K likewise (and Ax-P); S_W(m) satisfies
  BX(+1, K) for all K likewise, with C1 = 11m. (iv) ATLAS
  CONSEQUENCE: Ax1-Ax3 + BX(eps, K) at all levels K, all unit eps,
  + uniform O(1) itinerary discrepancy are JOINTLY consistent with
  a bad set of lower density >= 1/5 -- and, via S_W(m) with Ax-P
  added, of lower density >= 1 - 1/m for every m >= 3 -- so no
  statement derivable from these axioms, at any level including
  infinity, can prove that a member's bad set is empty or
  density-null, or that its attractor is unique. Moreover no raw
  residue labeling mu_k(x) = x mod 3^k satisfies BX2 for S_W: the
  package's labels are structural (conjugacy-invariant), not
  arithmetic. [map: model member S_W over the genuine shortcut map
  T0; everything shortcut-form]
status: proved
tier: 0
lean: Collatz.L99.claim
depends_on: [L32, L33, L34, L49, L96, L97]
created: 2026-07-23T21:00:00Z
updated: 2026-11-24T18:27:42Z
---

# theory/g2_divergence/kl/L99_sw_full_package

[[theory/g2_divergence/kl/_index|..]]

[[theory/g2_divergence/kl/L99_sw_full_package/_proof|_proof]]: Proof of L99: per-track conjugacy transports the elementary
preimage structure of the shortcut map into both tracks of S_W,
giving BX(+1, K) at every level with index labels (Steps 0-5);
the engine floors both attractor roots (20 and 4); the variants
inherit the same proof; the atlas no-go is model existence.

[[theory/g2_divergence/kl/L99_sw_full_package/evidence/_index|evidence/]]: Machine evidence for L99: exact-integer verification of the order
isomorphism g, track invariance of all preimages, the E/O backward
maps with the BX3 iff, the BX2 transport laws at k <= 5, the two
raw-residue label failures, the engine-root facts and BFS ancestry
floors for roots 20 and 4, the S_W' h-track laws with Ax-P, and
the S_W(3) instance end to end.

***

**Significance.** This claim upgrades the two-track witness S_W (L49) from
statistics-grade to KL-grade: the witness does not merely satisfy the counting
axioms Ax1-Ax3 -- it admits the FULL backward package BX at every level,
including the inverse limit K = infinity, with both of its attractors carrying
the x^(1/4) ancestry floor of the engine (L97). Since the bad set of S_W has
proved lower density >= 1/5 (L49(a): F = 5 Z+ is T-invariant and 1 is not in
F), the entire Krasikov-Lagarias-grade backward apparatus, as axiomatized in
BX, is jointly satisfiable with two disjoint attractors and a positive-density
bad set. Backward structure at any label depth therefore fails to exclude a
second attractor or force the bad set to be empty or density-null. The class-A axioms consumed here are those
of [[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]] (the class-A
statistics claim, which defines Ax1-Ax3 and derives their consequences); the
BX package and its gauge lemma are defined on
[[theory/g2_divergence/bx/L96_backward_package_bx/_index|L96]], the engine floor on
[[theory/g2_divergence/bx/L97_backward_tree_floor/_index|L97]],
and the witness construction on
[[theory/g2_divergence/b2/L49_two_track_witness/_index|L49]]. The KL-Count grade
statement built on
top of this compliance is
[[theory/g2_divergence/kl/L100_kl_count_interlock/_index|L100]] (the interlock
verdict, which consumes (i) and (ii) here); the basin-density form of the
second-attractor question routes to
[[theory/g2_divergence/kl/L101_kl_question_routing/_index|L101]] (which cites (i)
and (ii) as its part-(a) instance).

**Why the labels must be structural.** The compliance in (i) is through
piecewise conjugacy labels -- each point is labeled by its track INDEX mod
3^k, not by its raw value. This is forced, not a convenience: the raw
labeling mu_k(x) = x mod 3^k provably fails BX2 (E(g(3)) = g(6) = 7 has
mu_1 = 1 while 2 mu_1(g(3)) = 0), and the O-enabled points of the F-track
form the class x = 10 mod 15, not a class mod 3. The package's existential
quantifier over label families is doing real work: BX is a structural
(conjugacy-invariant) package, and that is exactly why it can hold in a
member whose raw values are rearranged.

**Honesty: what is and is not claimed.**

- The positive-density result proved by this claim concerns the BAD SET,
  via invariance of F. The planted basin of {5,10} is exactly 5 times
  the genuine convergent set.
  [[theory/g2_divergence/kl/L716_sw_positive_density_second_basin/_index|L716]]
  adds its positive lower-density
  conclusion from Mazur's L715 input, with its own author-recorded
  standing. That corollary answers L101's literal routing question;
  it is not part of this claim's original statement or proof.
- The engine floors in (ii) are counting floors (at least
  (1/2)(x/s~)^(1/4) ancestors below x), not density statements.
- The S_W(m) compliance in (iii) is BX compliance only: the KL-Count GRADE
  of [[theory/g2_divergence/kl/L100_kl_count_interlock/_index|L100]] is proved for
  S_W (C1 = 4) and is NOT claimed for S_W(m) -- the grade constants degrade
  with C1 (the large-C1 grade question is the open door recorded on L100).
- Everything is shortcut-form and model-internal; no claim is made about the
  genuine bad set of the Collatz map.

**How to verify.** [_proof.md](_proof.md) is the complete argument,
self-contained given the statements of L49 (witness construction and
Ax1-Ax3 verdicts), L96 (package definition, gauge lemma), and L97 (engine
floor), each restated there in the exact form consumed. `evidence/main.py`
re-verifies every finite leg in exact integer arithmetic: the order
isomorphism g, track invariance of all preimages, the four backward-map
formulas, the BX3 iff, the BX2 transport laws at levels k <= 5, the two
raw-label failures, the engine-root facts and BFS ancestry floors for both
roots, the S_W' h-track laws with Ax-P, and the S_W(3) instance end to end.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L99 as the compliance theorem of its KL interlock lane: the two-track
witness upgraded to full BX compliance at every level, both attractors
floored by the engine]].

**Standing.** Proved (see [_proof.md](_proof.md)); machine evidence green in
quick and full modes. The declaration named in the `lean:` field,
`Collatz.L99.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide); it
states every clause of the statement field, with L49's witnesses and L96's
and L97's packages and floor taken from their Lean modules (the Lean proof
therefore uses L32, L33, L34, L49, L96 and L97). No `Fidelity.lean` pins and
no independent whole-statement fidelity audit of that declaration are
retained, and the tier stays as recorded. Author-recorded (tier 0): the retained verification
evidence is the reviewer harness under `evidence/verify/`, a leg without a
report or grade. This card describes a fresh-context refutation review -- the
filed statement matched clause-for-clause to the registry row of record
(including the restored-in-full form: BX(+1, K) at every level including
infinity, the index-mod-3^k labels, the E/O formulas, roots 20 and 4 with
the floor constants 28 and 12 re-derived from s~ = s + 2 C1, and the
S_W'/S_W(m) variants with C1 = 11m), every proof step re-derived by hand
(the T0 preimage structure, E doubling the index, the integer identity
2 T0(n) = 3n + 1 delivering BX2 at every level, the BX3 iff at index
2 mod 3, the engine-hypothesis discharge at both roots, the S_W(m) track
formulas including the planted cycle, and the model-existence no-go), both
evidence modes green with five mutation probes convicting red and fast, and
four original attacks (a full-floor sweep of statement (ii) at every integer
x in [s~, 10^6] for both roots; fresh end-to-end compliance of the untested
variants S_W(5) and S_W(7); deep-level BX2 transport at k = 9 on 30k
points; a gauge probe at eps = 5) -- that failed to refute the claim, as had
two earlier refutation passes; no report, grade or verdict of any of these
passes naming its subject revision is retained in this repository. The
verification's one proof-precision finding -- the Lemma-G gauge congruence
must pin the unit mod 3^K, not merely mod 3 -- is folded into
[_proof.md](_proof.md); its two evidence-precision findings (endpoint-only
floor checks, the untested variant region) are closed by the verification's
own harness, retained verbatim under
[[theory/g2_divergence/kl/L99_sw_full_package/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report or grade, so it confers no tier. The
argument was re-derived in full for this page from the witness construction
and the package statements, and the supporting computations were
re-implemented fresh. The claim consumes L49 (construction, Ax1-Ax3
compliance, bad-set density), L96 (package definition and gauge), and L97
(engine floor) at their filed statements; its own contribution is the label
family, the per-axiom BX compliance at all levels, the two floored roots,
and the joint-consistency consequence (iv).

## Roadmap

Nothing mathematical is open on this card. The large-C1 grade remains on
L100's doors. L716 answers L101's literal routing question at
author-recorded standing under its L715 premise; the stronger all-live
realization and Perron/exponent questions remain on L101's research pages.
Open:

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report of
  an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader. The retained
  reviewer harness there is a leg, not a report; the passes described in
  Standing left none.
