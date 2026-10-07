---
name: theory/wall/wallb/d2_d3/L199_depth_budget_law
desc: |
  L199 (depth-budget law):
  for every k, d >= 0, x mod 2^(k+d) |-> (k-window parity word,
  T^k(x) mod 2^d) is a bijection, so a class guaranteeing a length-k
  word plus endpoint congruence mod 2^d meets every block iff
  k + d <= n - 1; past the boundary at most one sporadic member per
  scale. At the c = 1 horizon the budget is zero: L167's jump
  directions are class-unrealizable. Map: T, q = 3.
tags: []
sources: []
id: L199
statement: |
  q = 3 throughout; T is the 2-branch shortcut map T(n) = (3n+1)/2
  for odd n, n/2 for even n (the shared tools package fixes the map
  definitions). SETTING as on L195 (door 2 of the wallb build): MARF
  potential over template (m, U_PRIMARY); a growing-window
  certificate for a schedule k(.) is (R, delta > 0, n0) with
  R(T^{k(x)}(x)) - R(x) <= -delta for every x >= n0. LEMMA
  (bijection): for every k, d >= 0 the map
  x mod 2^(k+d) |-> (parity word of the k-window from x,
  T^k(x) mod 2^d) is a bijection Z/2^(k+d) -> {0,1}^k x Z/2^d
  (induction on k; each T-branch is an affine bijection on the
  relevant classes; exhaustive machine instances at (k, d) in
  {(6, 4), (10, 6), (12, 4)}). CONSEQUENCE (budget): a residue class
  of starts guaranteeing a fixed length-k parity word AND an endpoint
  congruence mod 2^d is exactly one class mod 2^(k+d);
  k + d <= n - 1 is what GUARANTEED membership at every scale
  requires — every class mod 2^(k+d) meets [2^(n-1), 2^n) iff
  k + d <= n - 1 — and classes with k + d > n - 1 contribute at most
  ONE (sporadic, not class-forced) member per scale. The boundary is
  sharp in exactly this form: the anchor class
  C_n = {x == 2^n - 1 mod 2^n} class-guarantees word 1^(n-1) plus an
  odd endpoint (k + d = n > n - 1) with exactly one member (2^n - 1)
  at every scale, and the mod 2^(n+e) variant makes the excess
  (k + d) - (n - 1) = e + 1 unbounded while still holding its one
  member — so "no members beyond the boundary" would be false, and
  would even forbid the anchor family that the horizon alpha-forcing
  rows (L301) are built on. COROLLARY (the horizon): under s1 with
  c = 1 the window is k0 = n - 1 at scale n, so class-guaranteed
  families have ZERO depth budget: no residue-class family realizes
  endpoint nu2-depth growing with the scale, and L167's JUMP_X1 /
  JUMP_X recession directions (+e_{x+1}, +e_x) are
  class-unrealizable at c = 1 — the realization hypothesis of
  L167's recession reduction (P7 of its proof) provably fails for
  the class-family method at the horizon schedule. For c < 1 the
  budget is ~n(1-c) > 0 (why L196's jump families exist). FENCE:
  the law kills CLASS-guaranteed realization only; sporadic
  deep-ending windows exist (exhaustive census at n in {16, 18, 20}:
  the n = 18 endpoint-depth histogram leads 65359, 33018, 16395,
  consistent with the 2^(n-1-d) heuristic — heuristic, not exact —
  with one member reaching depth 15 = k0 - 2); existence at
  unbounded scale is OPEN, and a proof of it would re-arm the jump
  directions sporadically against c = 1. NOT claimed: nothing about
  sporadic realization at unbounded scale (open both ways), nothing
  at c > 1 (L200's vacuity), and the census is exhaustive at three
  scales only [map: T, q = 3]
status: proved
tier: 1
depends_on: [L195]
created: 2026-07-24T03:20:00Z
updated: 2026-10-07T20:31:25Z
---

# theory/wall/wallb/d2_d3/L199_depth_budget_law

[[theory/wall/wallb/d2_d3/_index|..]]

[[theory/wall/wallb/d2_d3/L199_depth_budget_law/_proof|_proof]]: Proof of L199: the window bijection by induction on k, the budget
consequence in its guaranteed-membership form with the sharp
boundary illustrated by the anchor class, the zero-budget horizon
corollary killing class realization of the jump directions at
c = 1, and the sporadic fence with the committed census.

[[theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/_index|evidence/]]: Machine evidence for L199: exhaustive bijection instances at three
(k, d) pairs, the budget boundary swept across k + d in
{n-2, ..., n+2} at n in {10, 12}, the anchor-class boundary case
with its unbounded-excess mod 2^(n+e) variant, the exact c = 1
horizon window, and the full sporadic census at n in {16, 18, 20}
with the n = 18 histogram pinned. Exact arithmetic; full 0.8 s,
--quick 0.3 s (drops n = 20).

***

**Significance.** Door 2's central structure theorem: it prices, in
bits, what a residue-class family can force about its own scheduled
window. A class mod 2^(k+d) buys exactly a length-k parity word plus
an endpoint congruence mod 2^d — no more — and staying present at
every dyadic scale costs k + d <= n - 1. The corollary is the door's
hinge: at the horizon schedule s1 with c = 1 the window k0 = n - 1
consumes the entire budget, so no class-guaranteed family can force
endpoint depth growing with scale, and the jump recession directions
that close L167's fixed-K kill cone are class-unrealizable there.
That single fact splits the door's verdicts: at c < 1 the surplus
~n(1-c) is exactly what L196's jump families spend, and at c > 1 even
the window's own word exceeds the budget
([[theory/wall/wallb/d2_d3/L200_beyond_horizon/_index|L200]]). The bijection
lemma also serves outside this door: it is the theorem-grade form of
the 2-adic mixing that
[[research/wall/wallb/d2_d3/s3_confrontation_l203/doors/general_km_connectivity/_index|L203's
general_km_connectivity door]] names as the route past its committed
pure-gamma (K, m) grid — instantiated at (k, d) = (K, m) it would make
the K-window transition digraph on Z/2^m complete for K >= m, every
edge realized by a full residue class mod 2^(K+m), with composed
windows covering K < m. It serves the divergence area the same way:
[[theory/g2_divergence/L543_depth_mantissa_factorization/_index|L543's
clauses (d)/(e) (tier 0, author-recorded) state the same
congruence-realization law in Syracuse-word parametrization —
realizers of a word with budget E and arrival class mod 2^l occupy
one class mod 2^(E+l), which is (k, d) = (E, l) here under the word
dictionary 1 0^(v_1-1) ... 1 0^(v_r-1), S^r = T^E]]. That law was the
2-adic witness the superseded statements of
[[theory/g2_divergence/L566_carry_four_gap_reduction/_index|L566]] (its DEEP
branch) and
[[theory/g2_divergence/L567_deep_funnel_identification/_index|L567]] (its
witness (i)) used; both were refuted as stated and re-scoped, and neither
re-scoped claim consumes L543(d)/(e). A re-basing of L543(d)/(e) on this
bijection would put this tier-1 row in the realizer-supply chain that a
DEEP inventory for L566's re-scoped template would draw on, and hand a
DEEP consumer this law's class-forced-versus-sporadic fence for pricing
sporadic realizers.

**Conventions.** Window data and reads as on
[[theory/wall/wallb/d2_d3/L195_instrument_crosscheck/_index|L195]]. The
parity word of the k-window from x is the sequence of parities of
x, T(x), ..., T^{k-1}(x); endpoint depth at the horizon means
nu2(T^{k0}(x) + 1). "Class-guaranteed" means forced by the residue
class of the start alone, uniformly over all its members at all
scales.

**Scope.** The budget boundary is stated as a guaranteed-membership
criterion, and that form is load-bearing: classes beyond the boundary
are not empty, they are sporadic — at most one member per scale block
— and the anchor class C_n sits exactly on that line with exactly one
member at every scale (the mod 2^(n+e) variant pushes the excess
arbitrarily high while keeping its one member). An earlier boundary
sentence claiming membership itself forces k + d <= n - 1 was false
at this boundary and is corrected here;
the horizon corollary and the fence consume only the corrected
guaranteed-membership form, and both survive it unchanged — at c = 1
the window length is tied to the scale, so no fixed increment vector
is realized at arbitrarily large starts at all. The law says nothing
about sporadic deep-enders beyond the committed census scales: their
existence at unbounded scale is the open face (see the door below),
and it is open in both directions.

**Area frame.** [[theory/wall/wallb/d2_d3/_index|The door-2 stratum index
cites the depth-budget law for why the fixed-template cone cannot close
through class families at c = 1, and for locating the chain ledger's
killing chains strictly beyond every start's pinnable range, where no
residue-class family argument sees them]].

**Standing.** Proved as stated (see [_proof.md](_proof.md)); the
evidence checks the bijection lemma exhaustively at three (k, d)
pairs, the budget boundary exhaustively at n in {10, 12} across
k + d in {n-2, ..., n+2}, the anchor-class boundary case with its
unbounded-excess variant, the horizon window k0 = n - 1 via the
exact schedule, and the full sporadic census at n in {16, 18, 20}
(full 0.8 s; --quick 0.3 s drops n = 20). The boundary restatement
is a recorded correction confirmed by an independent
fresh-context adversarial verification (the batch report of
record, shared with L195/L196/L197): lemma, corollary-as-fenced, and census all
verified, the anchor counterexample machine-confirmed, and a skeptic
re-check ran green on the restated form. The cross-row note of that
verification calls this row otherwise self-contained. The statement
field was reworded on 2026-09-17: the realization hypothesis that the
horizon corollary says fails is named by its source, L167's recession
reduction (P7 of its proof), in place of the bare identifier that the
graded report's finding F2 found undefined; the rest of the field is
unchanged in words. Under the frozen-statement rule (`docs/verification.md`, Grading and
claim standing) the reworded statement was a new frozen subject,
author-recorded at tier 0, until a blind fresh-context comparison of the
reviewed statement (preserved under `evidence/assets/frozen_subject/`)
with the current one, made on 2026-10-02 and charged to find any
difference in meaning, found the two identical in meaning (the bare
label and the named hypothesis denote the same lemma, L167's P7, whose
text is unchanged) and a grader distinct from the comparer graded the
comparison PASS the same day; the record is filed at
[[theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify/statement_comparison/_index|evidence/verify/statement_comparison]],
the acceptance of 2026-07-27 warrants the current statement, and the
card is at tier 1. On 2026-10-07 the Significance was corrected to stop
describing L543(d)/(e) as the input to L566's DEEP branch and L567's
witness (i), which belong to those claims' superseded statements, and
the Area frame was repointed to the door-2 stratum index, which frames
this row; the statement field is unchanged.

**The acceptance of 2026-07-27.** The commissioning grader graded the
contract-complete report of an isolated fresh-context reviewer
(working on its own branch) against the statement at the pin frozen for
the review of 2026-07-27. The verifier was
charged to refute the whole displayed row; it restated every clause,
attacked the horizon quantifier by exhaustive depth-forcing search
over every modulus coarser than the scale at four scales, reproduced
every pinned census number by a structurally disjoint word-side DFS
(no orbit iteration on the counting path), re-derived the bijection by
explicit inverse construction, re-ran the frozen author evidence from
committed bytes, and filed a clean dependency check — the only
consumed premise, L167, stood at tier 1 at verdict filing (L167 reads
tier 0 in the live ledger since it was lowered on 2026-09-17); the
SETTING import is definitional with the definition displayed inline.
The commissioner's verdict is refutation-failed / contract met. The
adopted keeper legs and the graded report live at
[[theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify/_index|evidence/verify]].
The acceptance is read at its filing and covers the statement as frozen
there; the graded statement comparison of 2026-10-02 (see Standing)
carries it to the field as reworded on 2026-09-17.

## Roadmap

- [x] Contract-complete verification outcome booked: refutation
  failed at the pin frozen for the review of 2026-07-27;
  tier 1 asserted by the commissioning grader for the statement as
  frozen there (record in Standing; keeper legs and graded report
  under `evidence/verify/`).
- [x] Proved: the window bijection, the guaranteed-membership budget
  k + d <= n - 1 with its sharp boundary (the anchor class holds
  exactly one member per scale), and the zero-budget horizon
  corollary — L167's jump recession directions class-unrealizable at
  c = 1.
- [x] Evidence green: exhaustive bijection and boundary sweeps, the
  anchor-class boundary case with its unbounded-excess variant, the
  sporadic census at n in {16, 18, 20}; full 0.8 s.
- [x] Survived the batch independent fresh-context adversarial
  verification (the boundary restatement is a recorded correction it
  confirmed) — the warrant for the card's tier 1, carried over the rewording of the
  statement field on 2026-09-17 by the graded statement comparison of
  2026-10-02.
- [ ]
  [[research/wall/wallb/d2_d3/depth_budget_law_l199/doors/sporadic_deep_enders/_index|sporadic_deep_enders]]
  — existence of deep-ending horizon windows at unbounded scale, open in both
  directions; a proof would re-arm the jump directions sporadically against
  c = 1.
- [x] A blind fresh-context comparison of the reviewed statement
  (`evidence/assets/frozen_subject/_index.md.txt`) with the current
  statement field, graded PASS by a grader distinct from the comparer on
  2026-10-02, restored tier 1.
- [ ] Tier 2: a Lean proof passing the axiom audit and an independent
  whole-statement fidelity audit of it; no Lean declaration exists.

**Next:**

1. Attack the sporadic question by a Krasikov-Lagarias-style
   backward-tree count (the door's named route), with wider census
   scales as calibration for the 2^(n-1-d) heuristic.

## Research

Approaches and exploratory work concerning L199 are collected in
[[research/wall/wallb/d2_d3/depth_budget_law_l199/_index|its research collection]].
