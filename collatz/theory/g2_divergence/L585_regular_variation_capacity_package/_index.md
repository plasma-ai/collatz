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
standing: stale
tier: 1
depends_on: []
created: 2026-07-29T00:00:00Z
updated: 2026-09-19T01:07:53Z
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
there ([[library/bingham_goldie_teugels_regular_variation/_index|card]];
[[library/bingham_goldie_teugels_regular_variation/theorem_1_5_6|Theorem 1.5.6]] and
[[library/bingham_goldie_teugels_regular_variation/theorem_1_2_1|Theorem 1.2.1]] read on the
publisher preview).  Cautions recorded on the card: the "lower direction" of
Theorem 1.5.6(i) used in clause 2a is a consequence of the printed two-sided
ratio bound (y = X fixed), not a printed clause; both theorems are printed
for positive measurable functions of a real variable on a neighborhood of
infinity, and the step to the integer weight w(x) = x^{-rho} L(x)
(interpolation, or the sequence theory of § 1.9, not held) is not stated on
this page or its reports; and the preview read is the 1989 paperback's 2001
digital printing, whose theorem numbers agree with the 2013 online edition
cited above for the two theorems used, no other edition check being possible.

The proof is [_proof.md](_proof.md).  The primary evidence driver preserves
the source lead's exact RV, sharpness, and feasibility legs and adds a
mutation-sensitive assertion leg for the resolvent norm and pointwise
identity:

```sh
python collatz/theory/g2_divergence/L585_regular_variation_capacity_package/evidence/main.py
```

**Standing.**  Proved by the self-contained argument in
[_proof.md](_proof.md), with green machine evidence.  Tier 1 on a filed
record: the four clauses 2a--2d frozen at commit
`000f274e3b86af8167b2a0700c6a80094d9da96b` survived an independent
fresh-context refutation-charge review (reviewer: an isolated fresh-context
session; verdict **refutation-failed** on each clause), whose report passed
the contract grade filed as `evidence/verify/grading_record.md`; the tier-1
assertion is the countersign of a non-author grader (the commissioning
parent, distinct from the author and the reviewer), recorded on
[verification_record.md](verification_record.md) with the re-run legs it
rests on.  The record -- `evidence/verify/report.md`, the grading record,
and the reviewer's structurally disjoint checker
`evidence/verify/disjoint_verifier.py` -- is retained under
`evidence/verify/`.  The card asserts no tier of its own; the author never
made a promotion.

Standing stale since 2026-10-02.  The source paragraph above, added on
2026-09-09, records that the step from BGT's real-variable theorems to
the integer weight w(x) = x^{-rho} L(x) (interpolation, or the sequence
theory of § 1.9, not held) is not stated on this page or its reports;
the review of 2026-07-29 predates that paragraph and cannot have checked
a step the page did not state. The lead page that review derived its
clause block from, the ks_mass_duplication_tail lead it read as its
Subject 2 claim and proof page, records since the same day, 2026-09-09,
that the lower direction of Theorem 1.5.6(i) used in clause 2a is a
consequence of the printed two-sided bound, not a printed clause; the
stale mark covers that caveat together with the integer-weight step.
Under `standing: stale` (`wiki/anatomy.md`, Claims) the row no longer
warrants its prior verified standing, though qualified provisional use
remains available; the `tier:` field keeps the tier the record
established, qualified by the stale mark, until the step is stated on
the page and an independent re-verification of the whole rechecks it.
Stale does not assert that any clause is false.

On 2026-10-02 the card's statement (the map convention and clauses 2a to
2d) was compared with the clause block the review of 2026-07-29
verdicted, the commission's docket text, and found identical apart from
formatting.  Measured against the fuller lead page the review derived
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

**Next**

1. Decide the antichain packing bound for the pinned beyond-\(\Theta\) tube
   family; one violating finite antichain refutes the content route at that
   exponent.
2. Pin the height-to-tube and root-ensemble bridge before using any
   difference-inequality certificate.
