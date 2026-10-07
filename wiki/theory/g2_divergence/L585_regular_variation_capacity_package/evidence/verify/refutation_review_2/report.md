---
name: theory/g2_divergence/L585_regular_variation_capacity_package/evidence/verify/refutation_review_2/report
title: "L585 refutation review 2: the regular-variation and capacity package"
desc: |
  2026-10-07. Fresh-context tier-1 refutation-charge reviewer (Claude Opus
  5.5), not the author. Attacked the RV floor (UCT, Potter, integer weights),
  the 2b fence with an oscillating-delta family, the resolvent algebra and
  Theorem R (edge cases, dual certificates, random search), and reran all
  evidence. Verdict: refutation-failed. Five findings, none refuting the
  statement: an unnamed tail-card convention, two proof gaps, two minor.
tags: []
sources: []
created: 2026-10-07T21:25:16Z
updated: 2026-10-07T21:25:16Z
---

# L585 refutation review 2: the regular-variation and capacity package

***

## Subject

- **Reviewer.** Tier-1 refutation-charge whole-claim reviewer. Fresh-context
  session, model Claude Opus 5.5. I am not the author of L585 and did not
  help construct it. I had no prior context on L585. No earlier cycle's
  attacks were supplied, and I read no earlier review.
- **Frozen subject (frozen 2026-10-07).** The `statement:` field of
  `wiki/theory/g2_divergence/L585_regular_variation_capacity_package/_index.md`,
  read only through the commissioner's extraction
  `tmp/review_L585/subject.md` (an ignored scratch file); the proof
  `wiki/theory/g2_divergence/L585_regular_variation_capacity_package/_proof.md`;
  the evidence program `evidence/main.py` and `evidence/util/`
  (`feasibility_check.py`, `resolvent_assertion.py`, `rv_check.py`,
  `sharpness_check.py`) under the same claim folder; and the library source
  `library/bingham_goldie_teugels_regular_variation/_index.md` with its
  pages `theorem_1_2_1.md`, `theorem_1_5_6.md` and the held preview PDF
  `bingham_goldie_teugels_regular_variation_preview.pdf` (printed pages 6
  and 25 read on the page images). The commissioner listed no consumed
  premise rows. The proof file's front matter records an update at
  2026-10-07T21:00:07Z, before the extraction was made. The proof text I
  read equals the extraction's proof section line for line.
- **Claim scope and convention.** All four clauses 2a-2d of the statement
  field, under its in-statement convention. The convention is the shortcut
  map on the positive integers, with the gated inverse odd branch
  y_x = (2x - 1)/3 at x == 2 (mod 3). The tube tree, node-gauge axioms,
  level families P_j and the level-uniformity clause are "as defined on the
  pinned tail card", which the frozen bytes do not name (Finding 1). BGT is
  Bingham-Goldie-Teugels, *Regular Variation*.
- **Independent code.** Three legs and a runner in
  `wiki/theory/g2_divergence/L585_regular_variation_capacity_package/evidence/verify/refutation_review_2/`:
  `leg_antichains.py` (2d), `leg_sign.py` (2a, 2b), `leg_resolvent.py`
  (2c) and `run.py`. They use the standard library only. Rerun from the
  repository root:

  ```sh
  .venv/bin/python wiki/theory/g2_divergence/L585_regular_variation_capacity_package/evidence/verify/refutation_review_2/run.py
  ```

  The runner writes `output.txt` beside itself and exits 0 only if every
  leg passes. It ran in about two seconds on 2026-10-07, and the filed
  `output.txt` is that run's output.

## Independence

- **Separation.** I worked in a fresh context with only this assignment. I
  received no author plans, notes, motivation or sibling verdicts. I wrote
  no part of the subject. I made no broad filesystem search.
- **Read.** `docs/verification.md` (whole); `docs/anatomy.md` section
  "Tiers"; the extraction `tmp/review_L585/subject.md`; the proof file;
  the five evidence files; the three library pages; and PDF pages 28 and 47
  of the preview (printed pages 6 and 25). The repository instruction files
  loaded automatically. I did not read the card file itself, the evidence
  index, or anything under `evidence/verify/` except this record folder. An
  `_index.md` stub with no content appeared in this folder during the
  review; it was generated automatically, not by me.
- **Subject unchanged.** I compared `_proof.md` with the extraction and
  found the same text. I read the evidence files from the tree at the paths
  the extraction names, and I did not modify them. All evidence runs wrote
  only to ignored scratch (`tmp/review_L585/`).
- **Exposure.** The commissioned library pages carry standing text about
  L585. The digest's "Hooks" paragraph calls L585 "tier 1, standing stale".
  It says that L585's verification report and L586's component report
  record "The only imported results are BGT Theorems 1.2.1 and 1.5.6(i)".
  It also says that the integer-indexed extension is unstated on the
  consumer pages and that L585 records this as a reason for its stale
  standing. The two theorem pages repeat the extension caution. I received
  this through the read set the assignment named, not by search. It bears
  on one attack direction (integer-indexed weights, weakest step 3). The
  frozen proof raises that direction itself in its § 1, where it reads
  integer weights through an extension and cites BGT § 1.9. My treatment
  of it, which shows that § 1.9 is not needed, is my own. No finding
  depends on the exposed text. The evidence docstrings also carry author
  labels ("tier 0, author-recorded", "N8(b)", "the repaired N9"). They are
  part of the subject and immaterial to the verdict.

## (a) Restatement

Throughout, R_w(x) = [w(2x) + w(y_x)]/w(x) at gated x (x == 2 mod 3), with
y_x = (2x - 1)/3. This y_x is the unique odd preimage of x under the
shortcut map, and the only other preimage is 2x.

- **2a.** Let w be a positive weight on the integers of the form
  w(x) = x^(-rho) L(x), with rho >= 0 and L slowly varying. Then w cannot
  be both summable and uniformly strictly sub-duplicating, meaning that
  there is no eps > 0 with R_w(x) <= 2 - eps at all sufficiently large
  gated x. If rho < 1, w is not summable (by Potter's bound). If rho >= 1,
  R_w(x) tends to F(rho) = 2^(-rho) + (3/2)^rho along gated x (by the UCT).
  F is strictly convex with F(0) = F(1) = 2, so F < 2 exactly on (0, 1)
  and F > 2 for rho > 1. At rho = 1 the limit is 2, so no fixed deficit
  survives.
- **2b.** At the boundary index (w = x^(-1) L(x), implicit in "the
  boundary" and in the leading 2), suppose L is eventually C^1 and
  delta = -x L'/L satisfies delta > 0, delta -> 0, and
  sup over c in [2/3, 2] of |delta(cx)/delta(x) - 1| -> 0. Then
  R_w(x) = 2 + delta(x) C + o(delta(x)) + O(1/x), with
  C = (3/2) log(3/2) - (1/2) log 2 > 0, and R_w(x) > 2 at all large gated
  x. The strict sign follows without comparing the O(1/x) term with
  delta. The local-ratio hypothesis cannot be replaced by normalized
  (Zygmund) slow variation alone. The witness
  delta(x) = (a/log x)(1 + (1/2) cos(4 log x + phi)) gives a smooth,
  normalized, summable (for a > 1), index-one weight. Its gated ratios lie
  above 2 along one infinite sequence of gated integers and below 2 along
  another.
- **2c.** Fix lambda in (1, 2) and a pointwise positive summable mu. Then
  w = sum_k lambda^(-k) P^k mu is positive and summable, with
  sum w = ||mu|| lambda/(lambda - 1). It satisfies
  Pw = lambda(w - mu) <= lambda w pointwise, so R_w <= lambda = 2 - eps
  with eps = 2 - lambda at every gated x. By 2a no such w is regularly
  varying. More generally, a summable weight with a uniform gated deficit
  is not regularly varying.
- **2d (Theorem R).** Take an ancestor-closed family P in the binary tube
  tree, theta real and gamma = 2^theta. A "content" is a nonnegative c with
  0 < c(root) < infinity. The following are equivalent. (i) For some
  lambda > 0 there is a content with sum over Ch(u) of c <= lambda c(u) at
  every node and c(u) >= c(root)(lambda/gamma)^|u| on P. (ii) The same
  holds for every lambda > 0. (iii) Every finite antichain A of P has
  sum over A of gamma^(-|u|) <= 1. Necessity (i => iii) does not need
  ancestor-closure. The pinned consequences are as follows. Level slices
  are antichains, so #P_j <= gamma^j. A family with level counts
  1, 1, 2, 3, 5, 6 (all <= (3/2)^j) has an antichain of mass 316/243 > 1
  at gamma = 3/2. The depth-14 congruence proxy has an extracted 46-node
  antichain of mass 5344744/4782969 > 1 at gamma = 3/2. The caterpillar
  fails the indicator condition prod_{i<j} K_i <= gamma^j from j = 11 on,
  yet is content-feasible at gamma = 15/8.

## (b) Checklist verdicts

Canonical failure modes:

- **"Almost all" upgraded to "all": pass.** The statement makes no density
  claim. The quantifiers "at every sufficiently large gated x", "eventually"
  and "infinite subsequences" are proved as stated.
- **Induction that presupposes termination: pass.** The antichain push-up
  in the necessity proof is an induction on the maximum depth of a finite
  antichain, so it terminates. The recursion for S(u) is an identity
  between suprema, not an induction. S is finite because
  S(u) <= gamma^|u| S(root) (weakest step 2).
- **Probabilistic or averaging heuristics as proofs: pass.** There are
  none. My float simulation (leg H) is labelled as illustration and carries
  no inference.
- **Circular use of an equivalent statement: pass.** 2c consumes 2a, which
  is not equivalent to 2c. The two directions of Theorem R are proved
  separately, and neither assumes the other.
- **Exceptional sets dropped from density arguments: inapplicable.** No
  density argument appears. The "eventually" sets in 2a and 2b are
  complements of finite sets.
- **Finite verification cited as more than base-case coverage: pass.** The
  proof states that the finite calculations "are not used to prove the
  universal equivalence". The 2b witness relies on one exact constant
  inequality (|H|/2 > C) plus analysis, not on sampled integers.
- **Relaxed or averaged system standing in for the actual objects: pass,
  with a note.** 2b's fixed-2/3 proxy is linked to the actual y_x term by
  an exact monotonicity comparison (actual > proxy). On the witness's
  below-2 side, the proof leaves unstated that the actual-minus-proxy term,
  which is O(1/x), is o(1/log x). I re-derived this (weakest step 1).

Named patterns:

- **Model-class transport instead of entailment: inapplicable.** No axiom
  system or certificate class is extended.
- **Uniformity asserted from finitely many instances: pass.** The lambda
  independence in Theorem R is proved algebraically. The evidence's three
  lambda values are illustration only. In 2c, eps = 2 - lambda is uniform
  in x by algebra. In 2a, the constants C and X depend on (rho, eta, L),
  and the statement asserts nothing uniform in them.
- **Extremal claims audited in the claim's own units: pass.** I computed
  the antichain masses as exact rationals. Subset enumeration over all
  2^18 subsets gives 316/243 as the maximum. An antichain and a dual
  supermeasure of equal value show that 5344744/4782969 is both attained
  and maximal. The indicator threshold j = 11 follows from the exact
  integer comparisons 16^10 <= 2 * 15^10 and 16^11 > 2 * 15^11, and
  monotonicity. "F < 2 exactly on (0, 1)" is exact by strict convexity.
- **Consequence sentences are claim surfaces: two findings.** I attacked
  each consequence sentence separately. "No fixed deficit survives" (2a),
  "conservation of difficulty" and "necessity needs no ancestor-closure"
  (2d) all hold. "By 2a no resolvent weight is regularly varying" (2c) has
  a gap for positive indices (Finding 3). The proof sentence "The
  local-ratio hypothesis is necessary for this conclusion" is false for the
  strict sign (Finding 2). The statement's own fence ("does NOT imply")
  is correct.
- **Carry hypotheses actually used: findings 1 and 4.** Clause 2b uses
  rho = 1, and the witness's summability uses a > 1. Neither is written in
  the statement (Finding 4). Theorem R uses c(root) > 0 and the exact form
  of the floor, which are fixed only by the proof's restated definitions
  and the statement's parenthetical, not by the unnamed card (Finding 1).
  Ancestor-closure is carried for sufficiency. Finite branching holds
  because the tree is binary.
- **A composition inherits its unproved premises: pass, with Finding 1.**
  The imported results are BGT Theorem 1.2.1 and Theorem 1.5.6(i). Both
  match the printed statements on pages 6 and 25. The y = X instance of
  1.5.6(i) gives l(x) >= (l(X) X^delta / A) x^(-delta) for x >= X. BGT
  § 1.9 is cited only for an alternative reading of "integer weight", and
  I show below that it is not needed (weakest step 3). The tail-card
  definitions are the only external content the statement relies on.
- **Reproducibility notes are claims: pass, with Finding 5.** I ran
  `evidence/main.py` in full mode (all four legs PASS, about 21 s). I also
  ran it under `python -O --quick` (PASS). It contains no bare `assert`
  statements, so the docstring's claim that the legs stay active under
  `python -O` holds. The rerun note in `rv_check.py` matches its default
  output path. The proof's "reproduced by `evidence/main.py`" is true in
  the sense that the values are printed. They are not asserted
  (Finding 5).
- **Verifier quotations are claims: inapplicable to the reviewer.** The
  card's standing text is outside my subject. One sentence on the library
  page quotes an earlier L585 report. Checking it is the grader's task
  under this pattern.
- **Verdict words spelled in full: pass.** This report writes
  refutation-failed in full.
- **Certified-bracket functions fail loudly: pass.** The author's
  enclosures (atanh logarithm, dyadic square root, Taylor sine and cosine)
  use fixed term counts with explicit rigorous tails and no cap artifacts.
  The square root raises if its bracket fails. My leg F evaluates the
  coefficient at fixed explicit phases with outward-rounded intervals, so
  it needs no periodic window.
- **A harness leg with no failing input is decoration: Finding 5.** In
  `feasibility_check.py`, T6 and T7 check only "> 1" and agreement with
  their own dynamic program (DP). The pinned values 316/243 and
  5344744/4782969 and the size 46 are printed, not asserted. T7's
  antichain block sits under `if S[()] > 1`, so that leg passes even if
  the proxy were feasible. My legs A and B assert all three values, and
  each check in my legs names the input that would make it fail.
- **A gate that reads caches instead of re-running is defective: pass.**
  `main.py` re-executes each utility in a subprocess on every run and reads
  no stored summaries.
- **2-adic conjugacy misuse (Collatz-specific): inapplicable.** No 2-adic
  transport occurs. The gated preimage is integral and odd exactly when
  x == 2 (mod 3). For x = 3k + 2 it equals 2k + 1. Leg I checks the
  preimage sets exhaustively for x < 150000.

Neighbouring disciplines: no statistical inference is made, so the
correlated-samples rule is inapplicable. Each computational check matches
its stated coverage, apart from Finding 5.

## (c) Weakest steps re-derived

**1. The 2b witness crosses 2 at actual gated integers.** Put t = log x and
theta = 4t + phi. For s between log c and 0, with c in [2/3, 2],
delta(x e^s) = (a/t)(1 + O(1/t))(1 + eps cos(theta + 4s)), with eps = 1/2.
Then

log L(cx)/L(x) = -int_0^(log c) delta(x e^s) ds
= -(a/t)[log c + eps int_0^(log c) cos(theta + 4s) ds] + O(1/t^2).

Write A = log 2 and B = log(3/2), and form the fixed-2/3 proxy
(1/2) L(2x)/L(x) + (3/2) L(2x/3)/L(x). It equals 2 + (a/t) K(theta) +
O(1/t^2), where

K(theta) = C + eps[(3/2) I_B - (1/2) I_A],
I_B = int_(-B)^0 cos(theta + 4s) ds,
I_A = int_0^A cos(theta + 4s) ds.

So K(theta) = C + eps Re(e^(i theta) H), with
H = (3/2) int_(-B)^0 e^(4is) ds - (1/2) int_0^A e^(4is) ds. This is the
author's H. Leg F certifies, by a different method (pointwise values at
explicit phases rather than |H|), that K(21/5) = -0.0961700565 (to ten
places) and K(1) = 0.6180914604 > 0. The actual
gated ratio differs from the proxy by
(x/y_x - 3/2) L(y_x)/L(x) + (3/2)[L(y_x) - L(2x/3)]/L(x) = O(1/x), and this
difference is positive. Phases within a small fixed distance of 21/5
(mod 2 pi) give K <= -0.09. Then R_w - 2 <= -(0.09 a)/t + O(1/t^2) +
O(1/x) < 0 for large t, because 1/x = o(1/t). Consecutive integers
change theta by 4/x -> 0, and every third integer is gated, so each such
phase window holds infinitely many gated integers. The same holds for the
above-2 side near theta = 1. Leg H (floating point, illustrative) finds
R - 2 = -4.10e-4 and +2.69e-3 at gated x ~ e^461, matching (2/t) K. The
witness is smooth and normalized: L = exp(-int delta(s)/s ds), and
int cos(4u + phi)/u du converges, so L ~ C' (log x)^(-a). It is summable
for a > 1. It fails local ratio regularity, because
delta(2x)/delta(x) -> (1 + eps cos(theta + 4A))/(1 + eps cos theta),
which is not identically 1.

**2. Theorem R sufficiency on infinite P.** Every finite antichain below u
is an antichain of P below the root. Its mass relative to u is therefore
gamma^|u| times its absolute mass, which is at most gamma^|u|. So
S(u) <= gamma^|u| is finite. A finite antichain below u is either {u} or
a union of antichains (possibly empty) below the P-children of u. For
children not in P the part is empty by ancestor-closure. This gives
S(u) = max(1, gamma^(-1) sum over Ch(u) in P of S(v)), because S(v) >= 1
dominates the empty choice. With c(u) = (lambda/gamma)^|u| S(u) on P and 0
off P, the children's content at u in P is
(lambda/gamma)^(|u|+1) sum S(v) <= lambda c(u). At u not in P, every child
is outside P, so both sides are 0. The floor holds because S >= 1, and
c(root) = S(root) = 1. Necessity uses m(u) = c(u)/(c(root) lambda^|u|).
This m is a supermeasure with m(root) = 1 and m >= gamma^(-|u|) on P. For
a finite antichain, the deepest members are replaced by their parent
(siblings first), and the mass never decreases. So any finite antichain
has mass at most 1. Two edge cases depend on the definition of content.
If c(root) = 0 were allowed, c = 0 would satisfy (i) for every family and
the equivalence would fail. If P is empty, the construction gives c = 0,
and any c with c(root) > 0 and zero elsewhere works instead. Both are
settled only by c(root) > 0, which the statement's normalization by
c(root) presupposes (Finding 1). Leg D searched 200 random small trees and
found no violation of either direction. It also confirms that necessity
holds for families that are not ancestor-closed.

**3. Integer weights in 2a.** The proof reads w as the restriction of a
measurable function x^(-rho) L(x). Under that reading both BGT theorems
apply directly. For rho >= 1, y_x/x = 2/3 - 1/(3x) lies in [3/5, 2/3] for
x >= 2, and this compact set is where the UCT is used. Under the
alternative reading, w is a regularly varying sequence with
w(floor(lambda n))/w(n) -> lambda^(-rho) for each lambda > 0. In that case
§ 1.9 is not needed, for two reasons. First, y_x = floor(2x/3) at gated x
(x = 3k + 2 gives 2k + 1), so the rho >= 1 limit uses only the pointwise
limits at lambda = 2 and lambda = 2/3. Second, for rho < 1, take
lambda = 1/2. Choose q < 2^(-rho) with 2q > 1 and N with
w(n) >= q w(floor(n/2)) for n >= N. Halving maps the dyadic block
[2^k N, 2^(k+1) N) into the previous block. So the minimum on block k is
at least q^k m_0, where m_0 = min over [N, 2N) of w > 0. Each block sum is
then at least N m_0 (2q)^k >= N m_0, and the series diverges. Either
reading therefore gives 2a without the unheld section.

## (d) Strongest attack

The strongest attack aimed at the fence in 2b: can normalized slow
variation still force R_w > 2, or can the local-ratio hypothesis be
weakened? I perturbed the witness family to
delta = (a/log x)(1 + eps cos(4 log x + phi)) and tracked the coefficient
K_eps(theta) = C + eps((3/2) I_B - (1/2) I_A). Since |I_B| <= B and
|I_A| <= A,

K_eps(theta) >= C - eps((3/2) B + (1/2) A).

At eps = 1/4 this lower bound is (9/8) log(3/2) - (5/8) log 2. It is
positive because 3^9 = 19683 > 2^14 = 16384, and leg G encloses it at
0.0229312588. So the eps = 1/4 weight has R_w > 2 at all large gated x,
although delta(2x)/delta(x) keeps oscillating, so local ratio regularity
fails. Leg H finds min R - 2 = +3.65e-4 over 64 phases. The attack does
not reach the statement. 2b claims only that normalized slow variation
"alone does NOT imply this", and the eps = 1/2 member proves that, with
both signs certified (leg F). The attack does refute the proof sentence
"The local-ratio hypothesis is necessary for this conclusion", read as
logical necessity for the strict sign (Finding 2). For the full expansion
with coefficient exactly delta(x) C, the eps = 1/4 weight is not a
counterexample to necessity, because its first-order term is
(a/t) K(theta), not delta C. Necessity in that sense is unproved, not
refuted.

Other attacks, all of which failed:

- A summable index-one weight with a uniform gated deficit. This is
  impossible: the UCT forces R_w -> 2.
- Moving lambda_x = y_x/x outside the UCT's compact set. It stays in
  [3/5, 2/3].
- Breaking Theorem R through lambda < 1. Leg D uses lambda = 1/2.
- Breaking Theorem R through families that are not ancestor-closed. Only
  sufficiency uses ancestor-closure, and the statement grants it.
- Breaking Theorem R through infinite families. S is finite by the bound
  in weakest step 2.
- Breaking the resolvent through mass leakage. The map has exactly one
  image per point (leg I), and a duplicated-preimage mutation is rejected
  (leg L).
- Overstating the caterpillar claim. The infinite caterpillar, not only
  its depth-14 truncation, is feasible. Its dual supermeasure satisfies
  (8/7 + 1)/(15/8) = 8/7 and (8/7)/(15/8) <= 1 (leg C).

## (e) Dependencies

The frozen statement and proof name no ledger row. I found no `L<id>`
anywhere in them. The evidence mentions L538 only in a docstring of the
sharpness leg, which does not bear on L585's statement. So no premise row
is consumed, and I opened no row of `wiki/standing.md` at filing
(2026-10-07). The imported external results are BGT Theorem 1.2.1 (UCT)
and Theorem 1.5.6(i) (Potter). I checked both against the printed page
images, as recorded under (b). BGT § 1.9 is not needed (weakest step 3).
The only further external content is the definitional material of the
unnamed "pinned tail card" (Finding 1). If the grader rules that card a
consumed row, its standing must be read at integration. Under the contract
it counts as definitional material, admissible once its definitions are
confirmed to coincide with those restated in the proof's § 4.

## Findings

1. **Unnamed definitional source (assignment and statement surface).** The
   convention defers four definitions to "the pinned tail card": the
   binary tube tree, the node-gauge axioms, the level families P_j and the
   level-uniformity clause. The frozen bytes do not identify this card,
   and the assignment lists no consumed rows. I verified 2d under the
   definitions that the frozen bytes fix themselves. These are proof § 4
   (sub-duplication sum over Ch(u) of c <= lambda c(u), and the floor
   c(u) >= c(root)(lambda/2^theta)^|u| on P) and the statement's
   parenthetical (normalization by c(root), which presupposes
   c(root) > 0). Theorem R is true under these definitions. It would be
   false if a content could have c(root) = 0, and it would change if the
   card's clause carried a constant or an eventual form. I could not check
   that the card's definitions coincide. This may be an omitted
   definitional row, which I disclose for the grader to resolve. The
   repair is to name the card by id and path in the convention, or to
   restate the four definitions inline.
2. **Proof sentence overclaims necessity (proof surface, not the
   statement).** In `_proof.md` § 2, "The local-ratio hypothesis is
   necessary for this conclusion" is false for the strict sign. The
   eps = 1/4 weight of (d) fails local ratio regularity but has R_w > 2 at
   all large gated x, certified by 3^9 > 2^14. For the exact expansion,
   the sentence is unproved. The witness shows only that the hypothesis
   cannot be dropped in favour of normalized slow variation, which is
   exactly what the statement claims. Suggested wording: "The local-ratio
   hypothesis cannot be replaced by normalized slow variation."
3. **2c's "by 2a" omits positive indices (consequence gap; repair is one
   line).** 2a covers w = x^(-rho) L with rho >= 0 only. A regularly
   varying weight of positive index (rho < 0 in the card's sign) is not
   covered. It is not summable, because Potter gives
   w(x) >= C x^(|rho| - eta) -> infinity. The conclusion "no resolvent
   weight is regularly varying" is true, but the proof's "Clause 2a
   excludes regular variation" needs this sentence. The same applies to
   "every witness of bare sub-duplication is necessarily irregular".
4. **Implicit hypotheses in 2b (statement wording, minor).** Clause 2b
   does not say w = x^(-1) L. Its leading 2 and the word "boundary"
   determine this, and for rho != 1 the expansion is false. It also calls
   the pinned witness "summable" without the condition a > 1. The proof
   states that condition, and for a <= 1 the weight is not summable. The
   expansion's "> 2" is eventual, which the asymptotic form implies.
   Neither omission changes the mathematics.
5. **Pinned finite values are not asserted by the evidence (harness).**
   `evidence/util/feasibility_check.py` prints 316/243, 5344744/4782969
   and the 46-node antichain but asserts only "> 1" and agreement with its
   own DP. T7's antichain check is skipped if the proxy is feasible. A
   mutation of these values, or of the extraction, would pass. My legs A
   and B assert them independently, with subset enumeration and a dual
   certificate. The author's printed values agree.

## Verdict

**refutation-failed.** Clauses 2a-2d survived the attacks above under the
definitions the frozen bytes fix. Findings 2 and 3 are gaps in the proof
text with one-line repairs. Neither refutes the statement. Finding 4 is
wording. Finding 5 concerns the harness, and my legs cover it. Finding 1
is disclosed for the grader: the statement's convention cites an unnamed
card whose definitions I could not compare with those the proof restates.
The grader decides whether it is an omitted consumed row and whether this
review covers the convention as written.
