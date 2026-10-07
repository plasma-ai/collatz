---
name: theory/g2_divergence/div/L335_circle_pinning_run_count_law
desc: |
  L335 (circle pinning + the subadditive run-count law): the
  region-forced continuation map on a dyadic block glues to an
  injective orientation-preserving circle map with unique seam
  preimage gamma_j, so itinerary complexity is Sturmian-linear
  p_j(m) <= m + 1; hence the subadditive run-count law
  2^{j-E_min(L)} + L (beats L329(c) for L >= 6), hover counts
  linear in j, suppression sharpened to ~2^{-3L/2}, and the
  hover-kill criterion widened to any beta < 1. Proved; map: T /
  Syracuse odd points.
tags: []
sources: []
id: L335
statement: |
  Setting as in L329: T(x) = (3x+1)/2 for odd x, x/2 for even x;
  j >= 2, B_j = [2^j, 2^{j+1}), b_j = floor((2^{j+2}-2)/3); runs,
  dwell, internal words, E_min(L) = (L-1) + floor((L-1)/2), W(m),
  and L*(j) = min{L : E_min(L) >= j+1} per L329. New objects: the
  real cut gamma_j = (2^{j+2}-1)/3 (where 3x+1 = 2^{j+2} exactly)
  and, for odd x in B_j, the block dwell dwell_j(x) := the number
  of odd points (x included) the T-orbit of x produces in B_j
  before first leaving it -- a function of x alone, equal to the
  dwell of any run entering at x. Claims (a)-(f) are about ALL odd
  integers of a block; no orbit hypothesis enters until the orbit
  corollaries. (a) CIRCLE LEMMA (exact seam gluing): define
  f(x) = (3x+1)/2 on [2^j, gamma_j) and f(x) = (3x+1)/4 on
  [gamma_j, 2^{j+1}). Then, exactly: (i) each branch is strictly
  increasing, with images [(3 2^j+1)/2, 2^{j+1}) and
  [2^j, (3 2^{j+1}+1)/4), both contained in B_j; (ii) the images
  are disjoint, abutting the gap [3 2^{j-1}+1/4, 3 2^{j-1}+1/2) of
  constant length 1/4, so f is injective; (iii) the one-sided
  limits at the cut hit the block endpoints exactly --
  (3 gamma_j+1)/2 = 2^{j+1} and (3 gamma_j+1)/4 = 2^j -- so on the
  circle C_j obtained from B_j by identifying 2^{j+1} with 2^j
  (the dyadic seam), f is an injective orientation-preserving
  circle map, continuous except one jump at the seam, and the
  unique f-preimage of the seam point is gamma_j; (iv) interface
  with the integer dichotomy L329(a): for odd integers
  x != gamma_j, x <= b_j iff x < gamma_j (b_j < gamma_j <= b_j+1,
  equality iff j even); gamma_j is an integer iff j is even, is
  then odd with v_2(3 gamma_j+1) = j+2 >= 4 and T-successor odd
  point exactly 1 -- it always exits and is never internal to any
  run (explicit boundary exception, dwell_j(gamma_j) = 1). While a
  run continues, the integer step equals f and the emitted letter
  (= intrinsic v) equals the region letter (1 on [2^j, gamma_j),
  2 on [gamma_j, 2^{j+1})). (b) STURMIAN-LINEAR ITINERARY
  COMPLEXITY: with p_j(m) = the number of length-m letter
  itineraries of f realized by points of C_j, the m-step coding
  partition is cut exactly by
  S_m = {seam} union {f^{-k}(gamma_j) : 0 <= k <= m-1} (the seam
  chain collapses into the gamma_j chain since
  f^{-1}(seam) = {gamma_j}), injectivity gives |S_m| <= m+1, and
  the itinerary is constant on each complementary arc, so
  p_j(m) <= m + 1 for every m >= 1, j >= 2; arcs count ALL
  realized itineraries (f and the coding are right-continuous on
  the circle, so cut points realize their right-adjacent arc's
  itinerary). SHARPNESS (measured-range datum, never a for-all-m
  claim): equality holds at the hover-relevant level m = L*(j)-1
  for every j = 2..16, and at every (j, m) with 3 <= j <= 16,
  m <= 20; at j = 2 the cut chain dies in the image gap at level 1
  (19/3 lies in [25/4, 13/2)), so p_2(m) = 3 for all m >= 2.
  Against the multiplicative subword count W(m) ~ (4/3)^m,
  p_j(m) = m+1 wins from m = 5 on (W(5) = 7 > 6), by an
  exponential margin in the hover regime. (c) UNIVERSAL
  SUBADDITIVE RUN-COUNT LAW: for every j >= 2 and L >= 2,
  #{odd x in B_j : dwell_j(x) >= L} <= 2^{j-E_min(L)} + L. Orbit
  form (corollary, via distinct entries of distinct j-runs on
  distinct-values orbits, L325(a)):
  R_j(L) <= 2^{j-E_min(L)} + L, replacing L329(c)'s multiplicative
  law R_j(L) <= W(L-1) max(1, 2^{j+1-E_min(L)}): the new law is
  smaller for every L >= 6 at every j; at exactly 7 small points
  (j, L) in {(2,3), (2,4), (2,5), (3,4), (3,5), (4,5), (5,5)} --
  all with L <= 5, in the hover regime E_min(L) >= j+1 -- the old
  law is smaller. Both stand; a consumer cites the minimum.
  (d) HOVER LINEARIZATION: at L = L*(j), E_min(L*) >= j+1 gives
  H_j = #{odd x in B_j : dwell_j(x) >= L*(j)} <= L*(j)
  <= (2/3)(j+1) + 3 -- hover candidates per block are LINEAR in j
  (vs L329(e)'s exponential cap 6 2^{(7/25)(j+1)}).
  (e) SUPPRESSION SHARPENING: with
  tail(L_0) := sum_{L > L_0} 2^{-E_min(L)}, exactly
  (12/7) 8^{-L_0/2} for even L_0 and (5/7) 8^{-(L_0-1)/2} for odd
  L_0, and delta'(L_0) := L_0 2^{-E_min(L_0)} + tail(L_0): for
  every j >= 2 and 2 <= L_0 < L*(j),
  (1/2^j) sum_{x odd in B_j, L_0 <= dwell_j(x) < L*(j)} dwell_j(x)
  <= delta'(L_0) + Q_j(L_0) 2^{-j}, where
  Q_j(L_0) := L_0^2 + sum_{L=L_0+1}^{L*(j)-1} L
  <= L_0^2 + L*(j)^2/2. Exact display values: delta'(5) = 5/56,
  delta'(10) = 73/57344 < 13/10^4, delta'(15) = 55/7340032
  < 8/10^6, delta'(20) = 143/1879048192 < 8/10^8 -- decay rate
  2^{-3/2} per dwell step (vs L329(d)'s sqrt2/3). The Q_j 2^{-j}
  correction is summable over j; the block-independent delta'(L_0)
  is the per-block irreducible and never sums over blocks.
  (f) HOVER-KILL CRITERION, WIDENED (supersedes-by-improvement
  L330(e), which remains true): if a divergent orbit's hover runs
  in B_j (j >= j_1) have dwell <= D_j, its total hover mass obeys
  sum_{hover runs} dwell 2^{-j} <= sum_{j >= j_1} L*(j) D_j 2^{-j}
  + (finite prefix); the hover channel is closed by ANY cap
  sequence with sum_j L*(j) D_j 2^{-j} < infinity. Displays:
  D_j = 2^j/(j+1)^3 suffices (sum_{j>=2} L*(j)/(j+1)^3 <= 13/12,
  certified exactly); any exponent beta < 1 suffices
  (D_j = 2^{beta j}: linear times decaying geometric), widening
  L330(e)'s beta < 18/25; the capacity-order trivial cap gives
  terms growing linearly -- the hover residual gap is one factor
  of j^{2+eps} below capacity. (g) ROUTE LEDGER (EXPLORATORY --
  program bookkeeping at framing grade, not theorem content): the
  mid-dwell channel's per-block correction sharpens to delta'
  (mass mu_j forces non-hover dwells <= c log(1/mu_j) with
  c = (2/3)(1+o(1))); the hover channel carries at most L*(j) runs
  per block and dies under any (f)-summable cap sequence, leaving
  the hover residual one polylog below capacity; the spray
  residual is UNTOUCHED -- (c) prices dwell >= 2 runs at
  2^{j-1} + 2 and cannot see dwell-1 runs (empty internal word,
  E_min(1) = 0). GUARD (inherited from L329, carried on the
  claim): nothing in this claim consumes sub-L3 strip-language
  results for full T-orbits. FENCES: real-arc counting bounds
  integer realizers from ABOVE and says nothing about integer
  existence; no dwell cap of any shape is proved here; (c) is
  per-block counting and cannot by itself produce a
  summable-over-j bound (the L327(c) ceiling applies); census legs
  are finite verification, never coverage beyond the scanned
  range. [map: T; odd points in Syracuse form; runs, dwell, and
  internal words per L329's setting]
status: proved
tier: 1
depends_on:
  - L325
  - L329
  - L330
created: 2026-07-24T00:20:00Z
updated: 2026-10-07T20:27:38Z
---

# theory/g2_divergence/div/L335_circle_pinning_run_count_law

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/_proof|_proof]]: Proof of L335: exact rational bracketing for the circle lemma
(disjoint images, seam identities, unique seam preimage), the
cutting-sequence argument for Sturmian-linear complexity, the
assembly with Lemma T for the subadditive run-count law, the
hover linearization, Abel summation with exact geometric tails
for the sharpened suppression, and the widened hover-kill
criterion with its 13/12 certificate.

[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/_index|evidence/]]: Machine evidence for L335: exact-rational circle-lemma sweeps, a
fresh cut-chain/arc census with the recorded sharpness census
quoted, the subadditive law against exhaustive block dwell
censuses and the four reference orbits, the law-comparison grid
(seven small exceptions exact), and exact certificates for every
suppression and hover-kill display. Exit 0 = green.

***

**Significance.** The complexity engine of the reciprocal-sum floor
program, and the point where the lane's word combinatorics is
replaced by dynamics. The dwell rigidity
[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/_index|L329]] prices
each internal word at one residue class but counts words
multiplicatively (W(m) <= 2 (4/3)^m); this claim shows the in-block
continuation map is an injective circle map with ONE cut orbit, so
only m + 1 length-m itineraries exist at all -- Sturmian-linear, an
exponential improvement precisely in the hover regime. Feeding that
count into the same Terras pinning (Lemma T, restated in L329(c))
yields the subadditive law (c), the linear hover count (d), the
~2^{-3L/2} suppression (e), and the widened hover-kill criterion (f)
that the run ledger
[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index|L330]]
spends (its (e) is superseded-by-improvement here: beta < 18/25
widens to any beta < 1, and one polylog below capacity suffices).
The setup currencies come from
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]]
(distinct values for the orbit corollaries; the dyadic occupancy
target that dwell mass prices).

**Statement notes (fidelity).** The statement is the source row's
canonical content with clause labels (a)-(g) kept. Three riders the
row carries are kept in-statement verbatim in substance: the
gamma_j boundary exception (dwell = 1) is explicit in (a)(iv); the
(b) sharpness is a measured-range datum (j = 2..16 census), never a
for-all-m claim; and (g) is loudly EXPLORATORY -- route bookkeeping
at framing grade, filed for fidelity because the row names it, with
its live content carried by the doors here and the program doors on
L325. The source's route-ledger notes on external instrument tiers
are process records, not mathematics, and are not reproduced. The
supersedes relations are by-improvement, never by-replacement: L329(c)
and L330(e) remain true as stated, and at the seven named small
(j, L) points L329(c) is still the sharper law -- consumers cite the
minimum. One declared repair: the closing sentence of (f), which as of
2026-09-18T14:25:53Z read "the capacity-order trivial cap gives linear
divergence -- the hover residual gap is one factor of j^{1+eps} below
capacity", now reads "terms growing linearly" and "j^{2+eps}", the
repair the graded review's Finding 1 established and its grade
specifies (see Standing): with D_j = 2^j/j^{1+eps} the claim's own
criterion diverges for every 0 < eps <= 1, and the proof's cap
2^j/j^{2+eps} is what suffices. The repair corrects a consequence
sentence; the criterion and both displays are as reviewed.

**Later claims touching this one.** Two later claims touch
this one. The dwell-cap theorem
[[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343]]
(dwell_j <= 2 L*(j) - 1 off eventual periodicity) supplies a D_j
far inside criterion (f) and closes the hover channel on
distinct-values orbits -- (f) is what it fires through, and its
counting-law input is (c)+(d) here, re-proved self-contained on its
own page. And the kernel form of the run-count law
[[theory/g2_divergence/div/L348_run_count_law_kernel/_index|L348]]
(the all-windows rebuild of this law, superseding-by-improvement
the (c)/(d)/(e) constants from L ~ 0.6309 j on while eliminating
the W-machinery of (b) from the law's proof; below that threshold
(c) here remains the smaller bound -- consumers cite the minimum)
is filed. Neither claim is consumed by this one.
L348's sweep-instrument conditionality on (b) is recorded
on its own page (law vs instrument).

**What this claim does NOT assert.** No integer realizability: cells
and arcs bound integer realizers from above, and nothing here claims
any word is realized by an integer. (The existence half lives in
spine_potential:
[[theory/spine_potential/L93_entry_sequence_realizer/_index|L93's Lemma V
makes every finite valuation word -- position ignored -- exactly one
nonempty odd residue class]], so an arc empty of integers never
witnesses an unrealizable word, only realizers sitting outside the
position window the arc tracks; context, not an input.) No dwell
cap: the hover channel
is unbounded by this package alone -- only the closing criterion is
narrowed. No cross-scale coupling: (c) is per-block counting, and
the occupancy ceiling
[[theory/g2_divergence/div/L327_occupancy_criterion_capacity/_index|L327]](c)
applies to it as to every packing/counting argument -- it cannot by
itself produce the summable-over-j bound the floor needs. Census
legs (the j = 2..16 sharpness census, the 0-hovers fence) are finite
verification, quoted as recorded data with their exact scanned
ranges, never coverage beyond them.

**Proof shape.** [_proof.md](_proof.md) is self-contained given L329's
letter dichotomy and Lemma T: (a) is exact rational bracketing at
the cut; (b) is the cutting-sequence argument on the circle (one cut
orbit, injectivity, right-continuity); (c) assembles (b) with Lemma
T and the residue-class-in-interval count; (d) is (c) at L = L*(j);
(e) is Abel summation of (c) with the exact geometric tails; (f) is
(d) times a dwell cap, summed. Evidence: exact-rational circle-lemma
sweeps, a fresh cut-chain/arc census on a light range with the old
certified census quoted as recorded constants, the law against
exhaustive block dwell censuses and the four reference orbits, the
law-comparison grid, and exact certificates for every display
constant ([evidence/](evidence/)).

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter lists
L335 among its fourteen tier-1 claims, its graded review of the repaired
statement retained as refutation_review_2/, and records that the floor
lane's kernel law L348 proves the Sturmian complexity bound in integers
only, eliminating the circle-pinning machinery from the law]].

**Standing.** Proved by the self-contained argument in [_proof.md](_proof.md),
with the declared (f) repair named in the statement notes; the statement
otherwise matches the registry row of record for L335 with its riders kept.
Tier 1 on a filed record: the whole statement field with its scope paragraph
("What this claim does NOT assert"), `_proof.md`, `evidence/_index.md` and
`evidence/main.py` as of 2026-09-18T23:06:10Z -- the text as repaired at the
landing of 2026-09-18T14:25:53Z, unchanged since -- survived an independent
fresh-context refutation-charge whole-claim review (reviewer: fresh-context
session, Claude Fable 5.1; `report.md`; thirteen attacks and five planted
controls; verdict **refutation-failed**), graded **PASS** with tier 1 asserted
by a separately spawned fresh-context grader (Claude Fable 5.1; `grade.md`),
distinct from author and reviewer: "Tier asserted: 1, for the statement field
of L335 as frozen on 2026-09-18T23:06:10Z, with clause (g) carried as labelled
exploratory text and not certified. This grade is the acceptance; the card
cites it and asserts no tier of its own." The record -- report, grade, the
reviewer's two legs with their recorded outputs, the five planted controls as
unified diffs with their outputs, and the grader's spot-check program with its
output -- is retained under
[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_2/_index|evidence/verify/refutation_review_2/]],
whose filing page names the subject by date and paths, the reviewer and the
grader by role and model, the grade's five conditions and how each is met, the
dependency rows as read and as live, the rerun line and exit code of each leg,
the disclosed exposure with the grader's ruling, and the filing edits; this
card records the tier citing that grade and report and asserts none of its
own, and the filing supplies none. What the acceptance covers: clauses (a)-(f),
the GUARD and the FENCES as theorem content; clause (g) (ROUTE LEDGER,
EXPLORATORY) is carried under its own label and is not certified -- the grade:
"this acceptance certifies clauses (a)-(f), the GUARD and the FENCES as
theorem content; clause (g) is carried under its own label and is not
certified by it" -- and its placement stays a Roadmap decision, since moving
it would change the frozen text. The review re-derived (a)-(f) clause by clause
with the three weakest steps ((b) arc constancy, (c) the arc count with Lemma
T, (e) the Abel summation and tails) and the comparison algebra; reproduced (b)
by forward refinement of the two-cell partition, a route structurally
different from the author's backward chain, on the whole stated census range,
with a periodicity and chain-death scan to j = 60 and 400 pullbacks; ran an
exhaustive dwell census to j = 20 with its own dwell function for (c), (d) and
(e) at every admissible L_0; checked the comparison grid to j, L <= 400 with
the all-j algebra, L*(j) to 10^5, the tails and displays in exact rationals,
the (f) certificates, six convergent orbits and the definition of dwell_j; and
reran the author evidence in both modes (20 checks, exit 0) with five planted
controls (one passes, Finding 6; three fail their legs; one crashes before any
verdict). The grader re-derived the two load-bearing steps, reran the author
evidence and both legs, ran its own arc-by-arc program exercising the (c)
mechanism (j = 2..14; tightest ratio 0.443...) and a third route to (b), and
recomputed every display constant. Eight findings, none load-bearing, none
applied, recorded on the record page and as a Roadmap item here: the
SHARPNESS census quoted rather than recomputed by `evidence/main.py` (true on
its whole range by the reviewer's leg), the unproved forcing sentence inside
clause (g), the word "exactly" in (b) outrunning the containment the proof
shows, the undeclared L327 citation, dwell_j possibly infinite in an open edge
case the clauses tolerate, two census legs with no failing input on their
range, the overloaded H_j and the undeclared `typer` dependency. The current
statement field, scope paragraph, [_proof.md](_proof.md), `evidence/_index.md`
(outside its `verify/` row) and `evidence/main.py` are the reviewed text of
2026-09-18T23:06:10Z: since that date this folder has changed only in this
card's `tier:` line, `updated:` stamp, Standing, Roadmap, one retitled
paragraph heading and one phrase in that paragraph, the description and
standing prose of `evidence/verify/_index.md`, the earlier record page's
description, `updated:` stamp, one citation sentence and one pointer
sentence, the generated `verify/` row and `updated:` stamp of
`evidence/_index.md`, the added record, and the leaf-page delimiter carried
into `_proof.md` on 2026-10-01; any edit to the statement field, the placement
of (g) included, is a new frozen subject under the frozen-statement rule
(`docs/verification.md`, Grading and claim standing) needing its own review,
disclosed here when made. The premises: L329 and L325 are consumed as the
record reads them (L329(a), (b) and Lemma T in (a)(iv) and (c), the no-11 step
resting on the pointwise fact L329(b)'s own parenthetical states, as the grader
notes, with W and its recurrence in the comparison; L325(a) in the orbit
corollary and (f), L325(c)(5) as the occupancy currency) and read proved, tier
1, no stale mark in the live ledger (`wiki/standing.md` as of 2026-09-19 and
as of 2026-10-07), their records retained under
[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/refutation_review/_index|L329's refutation_review/]]
and
[[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review/_index|L325's refutation_review/]];
L330 is declared in `depends_on` and only compared ((f)'s
"supersedes-by-improvement L330(e), which remains true" and "widening
L330(e)'s beta < 18/25"), consumed by no proof step, its tier-1 record under
[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_2/_index|L330's refutation_review_2/]];
L327 (tier 0) is a limitation citation only (the FENCES, the proof's Remark,
the uncited 2^j/3 + 3 figure of Display 2), consumed by no proof step; L93 is
context only. The acceptance rests on L329 and L325 at tier 1 with no stale
mark, and the grade is written conditional on the premise rows (its condition
1); under `docs/verification.md`, Grading and claim standing, if a
load-bearing premise later falls to tier 0 for want of a retained record
rather than by refutation, the acceptance stays in force and this card
discloses the premise's live standing, the grade being governed by its
condition; a refutation of L329 or L325 would make L335 stale; L330's and
L327's standing do not bear on the acceptance. The reviewer disclosed one
exposure -- the assignment note quoted the statement fields of L327 and L93,
marked as undeclared citations -- and the grade ruled it immaterial by the
content test (both are cited in the frozen statement itself; nothing in the
report could only have come from the quotations; no attack direction follows
from them); the record page carries the ruling in full. The earlier graded
review is retained under
[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]]
(subject as of 2026-09-18T14:25:53Z; twelve attacks; verdict refuted-as-stated,
narrowly, on the (f) closing sentence, whose exponent j^{1+eps} was false as
worded; grade PASS, no tier): the repair the grade specified -- the (f)
closing sentence to "terms growing linearly" and "j^{2+eps}", with the
matching (f) sentence and the uniform-in-j comparison argument in
`_proof.md` -- was made at that filing and is declared in the statement notes,
so that under the frozen-statement rule (`docs/verification.md`, Grading and
claim standing) the repaired statement was a new frozen statement the earlier
record did not warrant at any tier; the record above is the fresh review of
that repaired text. The repair was made on 2026-09-18, the day both records
were filed, and the earlier record read the unrepaired text, whose (f) closing
sentence read j^{1+eps} and "linear divergence". The earlier fresh-context
harness retained under
[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/_index|evidence/verify/]]
(`main.py`; its lone probe failure was its verifier's own unconditional
misreading of the in-block dichotomy fence, corrected on its side) is a leg
without a report and confers no tier. No Lean declaration exists for this
claim; tier 2 is not in question.

## Roadmap

- [x] Tier 1: filed at `evidence/verify/refutation_review_2/` -- the subject
  by date and paths, the fresh-context reviewer's report with its
  restatement, thirteen attacks and verdict refutation-failed, the reviewer's
  two legs with their recorded outputs, five planted controls as unified
  diffs with their outputs, the grader's arc-by-arc spot-check, and the grade
  PASS by a grader distinct from author and reviewer, the tier-1 acceptance of
  the statement as repaired after 2026-09-18T14:25:53Z (clauses (a)-(f), the
  GUARD and the FENCES; clause (g) carried under its label, uncertified). The
  graded review under `evidence/verify/refutation_review/` (verdict
  refuted-as-stated on the (f) closing sentence; grade PASS, no tier) covers
  the text before the repair; the retained reviewer harness under
  `evidence/verify/` is a leg, not a report.
- [ ] The graded reviews' remaining repair items, not applied at the
  `refutation_review/` or the `refutation_review_2/` filing (the
  `refutation_review_2/` grade's condition 5: non-binding, affecting no tier):
  (i) raise `evidence/main.py`'s full-mode arc ranges to the stated sharpness
  census j <= 16, m <= 20, so the retained evidence recomputes the datum it
  quotes "as recorded" (`refutation_review/` Finding 3; `refutation_review_2/`
  Finding 1; seconds of runtime); (ii) either declare L327 as a
  cited-context row or reword the (f) proof's parenthetical "(every
  dwell <= 2^j/3 + 3)", L327(b)'s capacity figure, to the elementary cap
  dwell <= 2^{j-1} (`refutation_review/` Finding 5; `refutation_review_2/`
  Finding 4); (iii) decide whether the EXPLORATORY clause (g) stays in the
  statement field under its label, uncertified by the acceptance, or moves to
  the research collection, and if it stays consider budget phrasing for its
  forcing sentence "mass mu_j forces non-hover dwells <= c log(1/mu_j)"
  (`refutation_review/` Finding 4; `refutation_review_2/` Finding 2); (iv)
  name the `typer` dependency that `import tools` pulls in
  through `tools.cli` on the evidence page, or avoid that import path
  (`refutation_review_2/` Finding 8). Items (i), (ii) and (iv) edit reviewed
  bytes outside the statement field and are disclosed in Standing and
  `evidence/_index.md` when made; item (iii), if (g) moves or its sentence
  changes, refreezes the statement under the frozen-statement rule
  (`docs/verification.md`, Grading and claim standing) and needs its own
  review. The `refutation_review_2/` review's other findings -- "exactly" in
  (b) outrunning the containment the proof shows (Finding 3), dwell_j possibly
  infinite in an open edge case the clauses tolerate (Finding 5), two census
  legs with no failing input on their range (Finding 6), the overloaded H_j
  (Finding 7) -- are recorded on the record page as wording and
  evidence-quality notes; none affects the verdict.
- [ ]
  [[research/g2_divergence/div/circle_pinning_run_count_law_l335/doors/saturation_occupancy_route/_index|saturation_occupancy_route]]
  (open): close the hover/occupancy channel from the depth dial; two named gaps
  (Cesaro-to-density; the seam-collapse pinch) fenced by two proved no-gos.
- [ ]
  [[research/g2_divergence/div/circle_pinning_run_count_law_l335/doors/eim_direct_hover_cap/_index|eim_direct_hover_cap]]
  (dormant): waiting on an archimedean-2-adic coupling lemma at depth
  E ~ (3/2)L.
- [ ]
  [[research/g2_divergence/div/circle_pinning_run_count_law_l335/doors/realizability_miss_rate/_index|realizability_miss_rate]]
  (dormant, demoted to sharpening-only after L343 closed the hover target).

**Next:**
1. Push
   [[research/g2_divergence/div/circle_pinning_run_count_law_l335/doors/saturation_occupancy_route/_index|saturation_occupancy_route]]
   at its two named gaps -- the conditional (B+1)-bonacci caps already land
   exactly in criterion (f)'s shape (beta = log2 phi < 1).
2. Run
   [[research/g2_divergence/div/circle_pinning_run_count_law_l335/doors/realizability_miss_rate/_index|realizability_miss_rate]]
   as an independent-route probe if a second route to the hover closure is ever
   wanted.
3. Reopen
   [[research/g2_divergence/div/circle_pinning_run_count_law_l335/doors/eim_direct_hover_cap/_index|eim_direct_hover_cap]]
   only on its stated opt-in, a proved coupling lemma.

## Research

Approaches and exploratory work concerning L335 are collected in
[[research/g2_divergence/div/circle_pinning_run_count_law_l335/_index|its research collection]].
