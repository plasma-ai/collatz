---
name: theory/g2_divergence/L585_regular_variation_capacity_package
desc: |
  The regular-variation obstruction, its sharp index-one fence and resolvent
  corollary, and the exact finite-antichain criterion for a
  level-uniform sub-duplication content.
tags: []
sources:
  - https://doi.org/10.1017/CBO9780511721434
id: L585
statement: |
  Map convention: the shortcut map on the positive integers with gated
  inverse odd branch y_x = (2x - 1)/3 at gated x == 2 (mod 3); the binary
  tube tree, node-gauge axioms, level families P_j, and the level-uniformity
  clause are as defined on the pinned tail card; BGT is
  Bingham–Goldie–Teugels, Regular Variation, as cited there.

  - **2a (regular-variation floor).** With
    R_w(x) = [w(2x) + w(y_x)]/w(x): no positive regularly varying integer
    weight w(x) = x^{-rho} L(x), rho >= 0, is both summable and uniformly
    strictly sub-duplicating (R_w <= 2 - eps at every sufficiently large
    gated x). For rho < 1, Potter's Theorem (BGT Thm 1.5.6(i), lower
    direction) gives eventual w(x) >= x^{-(rho+eta)} with rho + eta < 1,
    hence nonsummability; for rho >= 1 the uniform convergence theorem (BGT
    Thm 1.2.1) on the fixed compact ratio set around {2, 2/3} gives
    R_w(x) -> F(rho) = 2^{-rho} + (3/2)^rho, with F strictly convex,
    F(0) = F(1) = 2, F < 2 exactly on 0 < rho < 1, F > 2 for rho > 1; at
    rho = 1 the limit is exactly 2, so no fixed deficit survives.
  - **2b (the boundary's second-order sign, fenced).** If L is eventually
    C^1 with delta(x) = -x L'(x)/L(x) > 0, delta -> 0, and local ratio
    regularity (sup over c in [2/3, 2] of |delta(cx)/delta(x) - 1| -> 0),
    then R_w(x) = 2 + delta(x)((3/2)log(3/2) - (1/2)log 2) + o(delta(x)) +
    O(1/x) > 2, the strictness exact rather than asymptotic; normalized/
    Zygmund slow variation alone does NOT imply this — the pinned
    oscillatory-delta witness (-x L'(x)/L(x) = (a/log x)(1 + (1/2)cos(4 log
    x + phi))) is a smooth normalized summable index-one weight whose gated
    factors cross both sides of 2 along infinite subsequences.
  - **2c (resolvent corollary).** The resolvent weight
    w = sum_k lambda^{-k} P^k mu (any positive summable mu, any lambda in
    (1,2)) is positive, summable (sum w = ||mu|| lambda/(lambda - 1)),
    satisfies Pw = lambda(w - mu) <= lambda w pointwise, hence is strictly
    sub-duplicating with eps = 2 - lambda; by 2a no resolvent weight is
    regularly varying, so every witness of bare sub-duplication is
    necessarily irregular at some scale.
  - **2d (Theorem R — the clause-(6) feasibility theorem).** For an
    ancestor-closed property family P on the tube tree, a content satisfying
    sub-duplication and the level-uniformity clause at exponent theta exists
    for SOME lambda > 0 iff for EVERY lambda > 0 iff every finite antichain
    A of P satisfies sum over u in A of 2^{-theta |u|} <= 1 (necessity needs
    no ancestor-closure: normalize g = c/(c(root)(lambda/2^theta)^j), lambda
    cancels, push antichains up the tree; sufficiency is the explicit gauge
    S(u) = sup of normalized antichain sums below u, satisfying
    S(u) = max(1, 2^{-theta} sum over Ch of S)). Exact consequences pinned
    with it: conservation of difficulty (level slices are antichains);
    strictness witnesses (level counts 1,1,2,3,5,6 with violating antichain
    mass 316/243 at theta = log_2(3/2); the congruence proxy's extracted
    46-node antichain of mass 5344744/4782969); the caterpillar separation
    (indicator-dead from j = 11, content-feasible at theta = log_2(15/8)).
status: proved
tier: 1
depends_on: []
created: 2026-07-29T00:00:00Z
updated: 2026-10-31T20:50:13Z
---

# theory/g2_divergence/L585_regular_variation_capacity_package

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L585_regular_variation_capacity_package/_proof|_proof]]: Proof of the regular-variation floor, fenced second-order sign, resolvent
corollary, and finite-antichain feasibility theorem.

[[theory/g2_divergence/L585_regular_variation_capacity_package/evidence/_index|evidence/]]: Aggregate exact RV, sharpness, feasibility, and mutation-sensitive
resolvent checks for L585.

[[theory/g2_divergence/L585_regular_variation_capacity_package/verification_record|verification_record]]: Adopted candidate verification record for the four Theorem R clauses,
including the N9 evidence defect and its filing-time repair, and the
commissioning parent's non-author countersign that warrants the tier-1
assertion.

***

The four clauses are one package because they locate the capacity route's
entire remaining content.  Regular variation cannot furnish a summable strict
sub-duplication weight; the boundary sign needs a local-ratio fence; bare
sub-duplication is nevertheless cheap by the resolvent; and the genuinely
counting-relevant tube floor exists exactly when every finite property
antichain satisfies the same exponential packing bound.

The statement's BGT is Bingham–Goldie–Teugels, Regular Variation, as cited
there ([[../library/bingham_goldie_teugels_regular_variation/_index|card]];
[[../library/bingham_goldie_teugels_regular_variation/theorem_1_5_6|Theorem 1.5.6]] and
[[../library/bingham_goldie_teugels_regular_variation/theorem_1_2_1|Theorem 1.2.1]] read on the
publisher preview).  Cautions recorded on the card: the "lower direction" of
Theorem 1.5.6(i) used in clause 2a is a consequence of the printed two-sided
ratio bound (y = X fixed), not a printed clause; both theorems are printed
for positive measurable functions of a real variable on a neighborhood of
infinity, and the step to the integer weight w(x) = x^{-rho} L(x) is stated
in section 1 of [_proof.md](_proof.md) and was re-derived by the review of
2026-10-07 under both integer readings without the sequence
theory of § 1.9 (not held); and the preview read is the 1989 paperback's 2001
digital printing, while the 2013 online edition cited above was not
inspected, so its numbering of the two theorems used is assumed, not checked.

The proof is [_proof.md](_proof.md).  The primary evidence driver preserves
the source lead's exact RV, sharpness, and feasibility legs and adds a
mutation-sensitive assertion leg for the resolvent norm and pointwise
identity:

```sh
python wiki/theory/g2_divergence/L585_regular_variation_capacity_package/evidence/main.py
```

**Standing.**  Proved by the self-contained argument in
[_proof.md](_proof.md), with green machine evidence.  Tier 1 on the second
refutation-charge whole-claim review, filed under
`evidence/verify/refutation_review_2/` on 2026-10-07: the statement field as
frozen on 2026-10-07, with [_proof.md](_proof.md) as updated at
2026-10-07T21:00:07Z, survived the review in
[report.md](evidence/verify/refutation_review_2/report.md) (reviewer:
fresh-context session, Claude Opus 5.5; verdict **refutation-failed** on
each of 2a to 2d), and
[grade.md](evidence/verify/refutation_review_2/grade.md) (grader:
separately spawned fresh-context session, Claude Opus 5.5) passed the
report and asserts tier 1.  The card asserts no tier of its own; the author
never made a promotion.  The statement consumes no ledger row; its external
imports are BGT Theorems 1.2.1 and 1.5.6(i), which the reviewer and the
grader checked on the printed pages.

The warrant holds under the readings of the grade's section 5.  Clause 2b
is the index-one case w = x^{-1} L, and its oscillatory witness is summable
for a > 1.  Clause 2d takes c(root) > 0 and the tube tree, node-gauge
axioms, level families and level-uniformity clause as restated in section 4
of [_proof.md](_proof.md).  An integer weight in 2a is either the
restriction of x^{-rho} L(x) with L slowly varying on [X, infinity) or a
regularly varying sequence; the clause holds under both.  The "pinned tail
card" of the statement's convention is the research lead
`wiki/research/g2_divergence/ks_mass_closing_composite_l416/leads/ks_mass_duplication_tail/_index.md`,
whose minimal counting core and level-uniformity clause define those
objects; the grade rules it definitional material, not a dependency.

The review's commissioned library pages carried text outside the
extraction cut: L585's tier and stale mark, and sentences recounting L585's
earlier verification report and L586's component report.  The evidence
docstrings carry author item labels ("tier 0, author-recorded", "N8(b)",
"the repaired N9").  The reviewer disclosed both, and the grade rules the
library exposure immaterial and the docstring labels immaterial and inside
the subject.

The current [_proof.md](_proof.md) differs from the reviewed text in two
sentences, changed as the grade's filing condition 2
requires; the grade states that these edits leave the acceptance in force.
In section 2, "The local-ratio hypothesis is necessary for this
conclusion." became "The local-ratio hypothesis cannot be replaced by
normalized slow variation alone.": the old sentence is false for the strict
sign, as the grade confirms, since for an oscillation amplitude of 1/4 the
first-order coefficient stays positive although the ratios of delta still
oscillate.  Section 3 gained the
sentence that a regularly varying weight of positive index is not summable,
which 2c's appeal to 2a needs, since 2a covers only rho >= 0.

The current `evidence/util/feasibility_check.py` differs from the examined
code: it asserts the finite values clause 2d pins -- the level counts 1, 1,
2, 3, 5, 6, the violating antichain mass 316/243, the proxy's infeasibility
with its 46-node antichain of mass 5344744/4782969, and the caterpillar's
indicator failure from j = 11 -- as the grade's Finding 5 recommends.  The
change touches the examined code, not the statement or the proof; the grade
records it as a recommendation, not a condition.

The earlier record warranted tier 1 for clauses 2a to 2d and their proof as
they stood on 2026-07-29: an isolated fresh-context refutation-charge review
(verdict **refutation-failed** on each clause), its contract grade
`evidence/verify/grading_record.md`, and the countersign of the
commissioning parent, a non-author grader, recorded on
[verification_record.md](verification_record.md).  That record --
`evidence/verify/report.md`, the grading record, and the reviewer's
structurally disjoint checker `evidence/verify/disjoint_verifier.py` -- is
retained under `evidence/verify/`; it does not warrant the proof as
repaired.

The step from BGT's real-variable theorems to the integer weight was not
stated on the page or its reports, so the review of 2026-07-29 could not
have checked it; and the lead that review read as its Subject 2 has since
recorded that the lower direction of Theorem 1.5.6(i) used
in 2a is a consequence of the printed two-sided bound, not a printed
clause.  Since that review, the integer-weight step has been stated in
section 1 of [_proof.md](_proof.md), which also names the lower direction
as the y = X instance of the printed bound.  The second review re-checked
the whole repaired proof, re-deriving 2a under both integer readings; its
grade records it as the proof's independent re-verification.

The card's statement (the map convention and clauses 2a to 2d) is
identical, apart from formatting, to the clause block the review of
2026-07-29 verdicted, the commission's docket text.  Measured against the
fuller lead page the review derived
from, that clause block is a condensation: it omits auxiliary facts and
examples, and in 2b it states the oscillatory witness as a summable
index-one weight without the page's explicit hypothesis a > 1, which the
card carries through the word "pinned" and in its proof.  The statement
field itself is left unchanged, since a change would make a new frozen
subject; the omission is recorded here.

## Roadmap

- [x] Prove the regular-variation floor and its index-one fence.
- [x] Prove the resolvent corollary and add a mutation-sensitive evidence leg.
- [x] Prove the finite-antichain feasibility theorem and its exact strictness
  witnesses.
- [x] Make `evidence/util/feasibility_check.py` assert the finite values
  clause 2d pins (the grade's Finding 5); Standing records the change.

**Next**

1. Decide the antichain packing bound for the pinned beyond-\(\Theta\) tube
   family; one violating finite antichain refutes the content route at that
   exponent.
2. Pin the height-to-tube and root-ensemble bridge before using any
   difference-inequality certificate.
