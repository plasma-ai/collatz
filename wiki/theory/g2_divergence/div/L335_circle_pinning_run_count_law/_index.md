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
  Against the multiplicative subword count W(m) <= 2 (4/3)^m
  (L329(c)), p_j(m) = m+1 wins from m = 5 on (W(5) = 7 > 6), by
  an exponential margin in the hover regime. (c) UNIVERSAL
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
updated: 2026-10-07T22:41:51Z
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
(c) here is not the smaller bound at every j -- at j = 122, L = 78 it
gives 206 against L348's cover of 156 -- so consumers cite the minimum)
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
L335 among its fourteen tier-1 claims, its graded review of the statement
as frozen on 2026-10-07 retained as refutation_review_3/, and records that
the floor lane's kernel law L348 proves the Sturmian complexity bound in
integers only, eliminating the circle-pinning machinery from the law]].

**Standing.** Proved by the self-contained argument in [_proof.md](_proof.md).
Tier 1 on a filed record: the `statement:` field, [_proof.md](_proof.md) and
`evidence/main.py` as frozen on 2026-10-07, after the statement repair of
2026-10-07T21:09:10Z, survived an independent refutation-charge whole-claim
review (reviewer: fresh-context reviewer, Claude Opus 5.5; `report.md`; four
legs; verdict **refutation-failed**; six findings, F1 major, none a disproof),
graded **PASS** with tier 1 asserted by a separately spawned fresh-context
grader (Claude Opus 5.5; `grade.md`), distinct from author and reviewer: "Tier
asserted: 1, for the statement field of L335 as frozen on 2026-10-07, under
the conditions below." The record is retained under
[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_3/_index|evidence/verify/refutation_review_3/]];
this card records the tier citing that grade and report and asserts none of
its own. The reviewer wrote the report during the blind cycle and returned it
as text, and the commissioner filed it verbatim on 2026-10-07T21:38Z, before
the grade, which rules that this filing meets the contract. What the
acceptance covers: clauses (a)-(f) as theorem content; the GUARD; the FENCES
in their literal reading; and the SHARPNESS rider of (b) as a measured-range
datum, true on its stated range by the record's leg A rather than by
`evidence/main.py`, whose check 2 cannot fail and which quotes the range
instead of recomputing it (Findings F3 and F4). Clause (g) (ROUTE LEDGER,
EXPLORATORY) is carried under its own label and is not certified. The
claim's own (d) yields, by the suffix argument of Finding F1 (the i-th point
of a run of finite dwell D has dwell D - i, and these points are distinct),
dwell_j(x) <= 2 L*(j) - 1 for every odd x in B_j of finite dwell, and on a
divergent orbit an unconditional hover-mass bound sum_j L*(j)^2 2^{-j} plus a
finite prefix. So the FENCES sentence "no dwell cap of any shape is proved
here", the closing sentence of (f) and (g)'s hover sentence are certified only
in their literal readings, never as asserting that the hover channel stays
open; any correction to those sentences changes the `statement:` field and is
a new frozen subject; and the cap is a new claim needing its own
verification, which this record does not certify (it is stated as clause (a)
of
[[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343]], a separate
claim with its own standing). L327 (tier 0) is a limitation citation only
(the FENCES parenthetical and the proof's closing Remark), ruled not
consumed: the fence holds directly, since (c) constrains only L >= 2. L330 is
only compared ((f)'s "supersedes-by-improvement L330(e), which remains true",
which follows from (f) itself, and "widening L330(e)'s beta < 18/25"),
consumed by no proof step, and its standing does not bear on the acceptance.
L93 is context only. The premises: L329 (the setting, (a), (b) and Lemma T
with W and its recurrence in (c)) and L325(a) are load-bearing and read
proved, tier 1, no stale mark in `wiki/standing.md` at the grading of
2026-10-07. L325's statement was repaired on 2026-10-07 in clause (c) only,
so its tier for the repaired text rests on its fresh review, whose
[[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_2/grade|grade]],
filed on 2026-10-07T21:44:01Z, is PASS with tier 1 asserted. The acceptance
here is conditional on that grade (the grade's condition 1): L325 is accepted
first, then L335. Were L325's grade VOID or without a tier, this acceptance
would be held until L325 regained tier 1 on a valid record; a refutation or
failed proof of L325(a) or of any L329 clause consumed here would make L335
stale. The reviewer disclosed two exposures -- a directory listing that showed
the file names, not the contents, of the earlier records under
`evidence/verify/`, and L335's own row (proved, tier 1), printed by a search
of `wiki/standing.md` for the premises -- and the grade ruled both immaterial
by the content test (nothing in the report could only have come from them,
and the main attack F1 uses no evidence material); the record page carries
the ruling. The current statement field, [_proof.md](_proof.md) and
`evidence/main.py` are the reviewed text of 2026-10-07; since the freeze this
folder has changed only in this card's `updated:` stamp, Standing and
Roadmap, the description and standing prose of `evidence/verify/_index.md`,
and the added record. The earlier graded review under
[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_2/_index|evidence/verify/refutation_review_2/]]
(subject as of 2026-09-18T23:06:10Z; reviewer and grader fresh-context
sessions, Claude Fable 5.1; verdict refutation-failed; grade PASS, tier 1
asserted, clause (g) uncertified; eight findings, none load-bearing, whose
open items stand on the Roadmap) warranted the statement as it stood before
2026-10-07, and it does not warrant the corrected statement. On 2026-10-07
the statement's (b) comparison clause was corrected from "W(m) ~ (4/3)^m" to
"W(m) <= 2 (4/3)^m (L329(c))", the bound L329(c) states: by L329(c)'s
recurrence W(m) = W(m-2) + W(m-3), W grows like rho^m with rho ~ 1.3247 the
real root of x^3 = x + 1, not like (4/3)^m; the comparison m + 1 < W(m) from
m = 5 on is unchanged. The graded review under
[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]]
(subject as of 2026-09-18T14:25:53Z; twelve attacks; verdict
refuted-as-stated, narrowly, on the (f) closing sentence, whose exponent
j^{1+eps} was false as worded; grade PASS, no tier) preceded the (f) repair
declared in the statement notes -- the (f) closing sentence to "terms growing
linearly" and "j^{2+eps}", with the matching (f) sentence and the uniform-in-j
comparison argument in `_proof.md` -- made at that filing on 2026-09-18, so
that under the frozen-statement rule (`docs/verification.md`, Grading and
claim standing) it warranted the repaired statement at no tier. The earlier
fresh-context harness retained under
[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/_index|evidence/verify/]]
(`main.py`; its lone probe failure was its verifier's own unconditional
misreading of the in-block dichotomy fence, corrected on its side) is a leg
without a report and confers no tier. No Lean declaration exists for this
claim; tier 2 is not in question.

## Roadmap

- [x] Tier 1: filed at `evidence/verify/refutation_review_3/` -- the subject
  as frozen on 2026-10-07 by date and paths, the fresh-context reviewer's
  report with its restatement, attacks and verdict refutation-failed (six
  findings, F1 major framing, none a disproof), the reviewer's four legs with
  their recorded outputs, the grader's word-class census, and the grade PASS
  by a grader distinct from author and reviewer, the tier-1 acceptance of the
  statement as frozen on 2026-10-07 (clauses (a)-(f), the GUARD, the FENCES
  in their literal reading and the SHARPNESS datum; clause (g) carried under
  its label, uncertified), taking effect after L325's fresh grade (PASS, tier
  1). The graded review under `evidence/verify/refutation_review_2/`
  warranted the statement as it stood before 2026-10-07; the graded review
  under `evidence/verify/refutation_review/` (verdict refuted-as-stated on
  the (f) closing sentence; grade PASS, no tier) covers the text before the
  (f) repair; the retained reviewer harness under `evidence/verify/` is a
  leg, not a report.
- [ ] Finding F1 of `refutation_review_3/`: the FENCES sentence "no dwell cap
  of any shape is proved here", the closing sentence of (f) and (g)'s hover
  sentence present the hover channel as open, although (d) with the suffix
  argument gives dwell_j(x) <= 2 L*(j) - 1 and an unconditional hover-mass
  bound. Correcting them changes the statement field, a new frozen subject
  needing its own review. The scope paragraph's "No dwell cap: the hover
  channel is unbounded by this package alone" carries the same framing
  outside the statement field. The cap itself is a separate claim needing its
  own verification
  ([[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343]](a)).
- [ ] The graded reviews' remaining repair items, none applied and none
  affecting the tier (the `refutation_review_2/` grade's condition 5 and the
  `refutation_review_3/` grade's condition 6, both non-binding): (i) raise
  `evidence/main.py`'s full-mode arc ranges to the stated sharpness census
  j <= 16, m <= 20, or relabel the check, so the retained evidence no longer
  quotes the datum "as recorded" (`refutation_review/` Finding 3;
  `refutation_review_2/` Finding 1; `refutation_review_3/` F4); (ii) replace
  check 2 of `evidence/main.py`, which cannot fail, with a count of realized
  itineraries as in leg A (`refutation_review_3/` F3); (iii) add to
  `_proof.md` the monotonicity line that gives p_2(m) >= 3 (p_j(m) is
  nondecreasing in m, and the arcs [4, 5), [5, 19/3), [19/3, 8) carry the
  words 12, 21, 22) (`refutation_review_3/` F5); (iv) either declare L327 as
  a cited-context row or reword the (f) proof's parenthetical "(every
  dwell <= 2^j/3 + 3)", L327(b)'s capacity figure, to the elementary cap
  dwell <= 2^{j-1} (`refutation_review/` Finding 5; `refutation_review_2/`
  Finding 4); (v) name the `typer` dependency that `import tools` pulls in
  through `tools.cli` on the evidence page, or avoid that import path
  (`refutation_review_2/` Finding 8); (vi) reword the dwell_j definition to
  "before an odd point of its Syracuse sequence first falls outside B_j"
  (`refutation_review_3/` F2); (vii) decide whether the EXPLORATORY clause
  (g) stays in the statement field under its label, uncertified by the
  acceptance, or moves to the research collection, and if it stays use
  budget phrasing for its forcing sentence "mass mu_j forces non-hover
  dwells <= c log(1/mu_j)" (`refutation_review/` Finding 4;
  `refutation_review_2/` Finding 2; `refutation_review_3/` F6). Items (i) to
  (v) edit reviewed bytes outside the statement field and are disclosed in
  Standing and `evidence/_index.md` when made; items (vi) and (vii) change
  the statement field, which refreezes it under the frozen-statement rule
  (`docs/verification.md`, Grading and claim standing) and needs its own
  review. The `refutation_review_2/` review's other findings -- "exactly" in
  (b) outrunning the containment the proof shows (Finding 3), dwell_j
  possibly infinite in an open edge case the clauses tolerate (Finding 5),
  two census legs with no failing input on their range (Finding 6), the
  overloaded H_j (Finding 7) -- are recorded on that record page as wording
  and evidence-quality notes; none affects the verdict.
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
