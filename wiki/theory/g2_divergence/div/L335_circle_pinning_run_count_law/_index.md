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
  before an odd point of its Syracuse sequence first falls outside
  B_j -- a function of x alone, equal to the dwell of any run
  entering at x. Claims (a)-(f) are about ALL odd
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
created: 2026-07-24T00:20:00Z
updated: 2026-11-11T03:04:35Z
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

[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/_index|evidence/]]: Machine evidence for L335: exact-rational circle-lemma sweeps, an
itinerary census by forward cylinder refinement over the whole
sharpness range, the subadditive law against exhaustive block dwell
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
cap is stated as a clause here: (d) with the suffix argument recorded
under Standing gives dwell_j(x) <= 2 L*(j) - 1 for every odd x in B_j
of finite dwell, and through (f) an unconditional hover-mass bound on
divergent orbits, but that cap is the separate claim
[[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343]](a),
with its own standing, and this claim's acceptance does not certify
it. No cross-scale coupling: (c) is per-block counting, and
the occupancy ceiling
[[theory/g2_divergence/div/L327_occupancy_criterion_capacity/_index|L327]](c)
applies to it as to every packing/counting argument -- it cannot by
itself produce the summable-over-j bound the floor needs. Census
legs (the j = 2..16 sharpness census, the 0-hovers fence) are finite
verification on their exact scanned ranges, never coverage beyond
them.

**Proof shape.** [_proof.md](_proof.md) is self-contained given L329's
letter dichotomy and Lemma T: (a) is exact rational bracketing at
the cut; (b) is the cutting-sequence argument on the circle (one cut
orbit, injectivity, right-continuity); (c) assembles (b) with Lemma
T and the residue-class-in-interval count; (d) is (c) at L = L*(j);
(e) is Abel summation of (c) with the exact geometric tails; (f) is
(d) times a dwell cap, summed. Evidence: exact-rational circle-lemma
sweeps, an itinerary census by forward cylinder refinement that
recomputes the whole sharpness range in full mode, the law against
exhaustive block dwell censuses and the four reference orbits, the
law-comparison grid, and exact certificates for every display
constant ([evidence/](evidence/)).

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter lists
L335 among its tier-1 claims, its graded review of the statement as frozen at
2026-11-11T00:28:46Z retained as refutation_review_4/, and records that the
floor lane's kernel law L348 proves the Sturmian complexity bound in integers
only, eliminating the circle-pinning machinery from the law]].

**Standing.** Proved by the self-contained argument in [_proof.md](_proof.md).
L335 stands at tier 1 on the acceptance at
`evidence/verify/refutation_review_4/grade.md`, a PASS grade by a
fresh-context grader (Claude Opus 5.5) on the refutation-charge whole-claim
review at `evidence/verify/refutation_review_4/report.md` by a fresh-context
reviewer (Claude Opus 5.5), verdict **refutation-failed**: "No
counterexample, invalid step or unproved load-bearing step was found." The
grader is distinct from the author, the preparer, the commissioner and the
reviewer, and the card asserts no tier of its own. The subject is the
`statement:` field, [_proof.md](_proof.md), `evidence/main.py` and
`evidence/_index.md` (less its `verify/` link and final sentence) as frozen
at 2026-11-11T00:28:46Z, with the premise statement fields and standing rows
the proof consumes and the `tools/core` modules the evidence imports,
preserved at `evidence/assets/frozen_subject/`; the record is filed under
[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_4/_index|evidence/verify/refutation_review_4/]].

The acceptance covers clauses (a)-(f) with every consequence sentence, the
GUARD and the FENCES; the SHARPNESS sentence of (b) as what it says it is, a
finite datum on its stated range, which the grade reproduced by a third
route; and p_2(m) = 3 for all m >= 2, proved for every m. It does not cover
clause (g), the EXPLORATORY route ledger. The forcing parenthetical of (g),
"mass mu_j forces non-hover dwells <= c log(1/mu_j) with c =
(2/3)(1+o(1))", holds only in the budget form of the grade's ruling R2: if
the block-j odd-point mass at dwell >= L_0 below L*(j) is at least mu_j,
then by (e) mu_j <= delta'(L_0) + Q_j(L_0) 2^{-j}, so once mu_j is well
above Q_j(L_0) 2^{-j}, L_0 <= (2/3)(1 + o(1)) log2(1/mu_j) as mu_j -> 0.
Read literally as a cap on each non-hover dwell with c = 2/3 it is false:
x = 825 in B_9 has the run 825, 619, 929, 697, 523, 785, 589, of dwell 7
below L*(9) = 8, while (2/3) log2(512/7) < 4.2. The `statement:` field is
not edited for this (the grade's condition 4); rewording (g) is a
statement-field item on the Roadmap.

The proof's load-bearing premises are L329(a), L329(b)'s no-11 clause,
L329(c)'s Lemma T and L325(a). The grade reads part (e) by the rule for
separate reports accepted together: L325 and L329 each have a fresh PASS
grade, each that claim's tier-1 acceptance
([[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_3/grade|L325's]]
and
[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/refutation_review_2/grade|L329's]]),
and each accepts exactly the statement text that L335 consumed. So the order
of promotion is L325 and L329 first, each on its own grade with that grade's
conditions met, and L335 last (the grade's condition 1): this acceptance
takes effect only with both premises at tier 1 and no stale mark when L335
is promoted, and otherwise L335 stays author-recorded. A refutation or
failed proof of L325(a) or of a consumed L329 clause would make L335 stale.
L327 (tier 0) is cited only in comparison and in a FENCES parenthetical, and
L330 only in comparison; neither is load-bearing.

The `statement:` field is the frozen field byte for byte, as the grade's
condition 2 requires; any other change to it makes a new frozen subject,
which this record does not warrant. `evidence/main.py` and the reviewed part
of `evidence/_index.md` are the reviewed text. [_proof.md](_proof.md)
differs from the reviewed text in three places, each a correction outside
the statement field made exactly as the grade words it, which leaves the
acceptance in force (`docs/verification.md`, Grading and claim standing):
(f) Display 1 cites the 13/12 certificate as "(evidence check 8, exact
rationals)", where the reviewed text named check 7 (R1, required); (c)
calls the comparison grid "(evidence check 5, exact rationals, j = 2..60,
L = 2..40)", where the reviewed text said "exact integers" (R4, optional,
its `_proof.md` half); and (c) adds, after "(The boundary exception gamma
has dwell 1 < L and never enters the count.)", the sentence reading
dwell_j(x) as infinite if the Syracuse orbit of x never left B_j (R3,
optional). The other half of R4, a docstring change in `evidence/main.py`,
is not made, so `evidence/main.py` is the reviewed program byte for byte.
The reviewer returned the report as text and the commissioner
filed it verbatim, which the grade verified byte for byte; an earlier
grade of the same record, made before the report was filed, is VOID and is
kept beside it. The grader disclosed that its first live-standing lookup
printed L335's default-branch ledger row (proved, tier 1), which described
the statement text the default branch then carried, and two lesser
exposures; the grade ruled each immaterial, and the record page carries the
rulings.

Finding F1 of the earlier review under `refutation_review_3/` showed that
the claim's own (d) yields, by a suffix argument (the i-th point of a run of
finite dwell D has dwell D - i, and these points are distinct),
dwell_j(x) <= 2 L*(j) - 1 for every odd x in B_j of finite dwell, and on a
divergent orbit an unconditional hover-mass bound sum_j L*(j)^2 2^{-j} plus
a finite prefix; that grade certified the FENCES sentence "no dwell cap of
any shape is proved here", the closing sentence of (f) and (g)'s hover
sentence only in their literal readings. Those sentences read the same in
the frozen text, and the grade of this acceptance makes no ruling on F1.
The cap is a new claim needing its own verification, which no record here
certifies; it is stated as clause (a) of
[[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343]], a separate
claim with its own standing.

The earlier records under `evidence/verify/` examined earlier statement
wording and are not reviews of this statement.
[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_3/_index|evidence/verify/refutation_review_3/]]
reviewed the statement as frozen on 2026-10-07, whose dwell_j definition
counted odd points "before first leaving it" (its F2; reviewer and grader
fresh-context, Claude Opus 5.5; verdict refutation-failed; six findings, F1
major, none a disproof; grade PASS, tier 1 for that text).
[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_2/_index|evidence/verify/refutation_review_2/]]
reviewed the subject as of 2026-09-18T23:06:10Z, whose (b) comparison
clause read "W(m) ~ (4/3)^m" where the statement reads "W(m) <= 2 (4/3)^m
(L329(c))" (reviewer and grader fresh-context sessions, Claude Fable 5.1;
verdict refutation-failed; eight findings, none load-bearing; grade PASS,
tier 1 for that text, clause (g) uncertified).
[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]]
reviewed the subject as of 2026-09-18T14:25:53Z (twelve attacks; verdict
refuted-as-stated, narrowly, on the (f) closing sentence, whose exponent
j^{1+eps} was false as worded; grade PASS, no tier), before the (f) repair
declared in the statement notes. The fresh-context harness retained as
`evidence/verify/main.py` (its lone probe failure was its verifier's own
unconditional misreading of the in-block dichotomy fence, corrected on its
side) is a leg without a report and confers no tier. No Lean declaration
exists for this claim; tier 2 is not in question.

## Roadmap

- [x] Tier 1 for the statement as frozen at 2026-11-11T00:28:46Z: filed at
  `evidence/verify/refutation_review_4/` -- the subject preserved at
  `evidence/assets/frozen_subject/`, the fresh-context reviewer's report
  with its restatement, checklist, three re-derived weakest steps, strongest
  attack and verdict refutation-failed (no counterexample, invalid step or
  unproved load-bearing step; two defects outside theorem content), the
  reviewer's three legs with their recorded outputs, the grader's checks,
  and the grade PASS by a grader distinct from author and reviewer, the
  tier-1 acceptance of clauses (a)-(f), the GUARD and the FENCES (clause (g)
  not covered), taking effect after L325 and L329 stand at tier 1 on their
  fresh grades; an earlier VOID grade of the same record is kept beside it.
- [x] The grade's required correction R1 and its optional corrections R3
  and the `_proof.md` half of R4 are made in [_proof.md](_proof.md), each as
  the grade words it (disclosed under Standing).
- [x] Tier 1 for the statement as frozen on 2026-10-07: filed at
  `evidence/verify/refutation_review_3/` (verdict refutation-failed; six
  findings, F1 major framing, none a disproof; grade PASS, tier 1 for that
  text). The graded review under `evidence/verify/refutation_review_2/`
  warranted the statement as it stood on 2026-09-18; the graded review
  under `evidence/verify/refutation_review/` (verdict refuted-as-stated on
  the (f) closing sentence; grade PASS, no tier) covers the text before the
  (f) repair; the retained reviewer harness under `evidence/verify/` is a
  leg, not a report. None of these covers the current statement.
- [x] The dwell_j definition counts odd points "before an odd point of its
  Syracuse sequence first falls outside B_j" (`refutation_review_3/` F2, the
  grade's condition 6).
- [ ] The other half of the `refutation_review_4/` grade's optional R4: in
  the docstring of `evidence/main.py`, change "Law-comparison grid, exact
  integers," to "Law-comparison grid, exact rationals,". A program change,
  disclosed in Standing when made; it leaves the acceptance in force.
- [ ] Finding F1 of `refutation_review_3/`: the FENCES sentence "no dwell cap
  of any shape is proved here", the closing sentence of (f) and (g)'s hover
  sentence present the hover channel as open, although (d) with the suffix
  argument gives dwell_j(x) <= 2 L*(j) - 1 and an unconditional hover-mass
  bound. Correcting them changes the statement field, a new frozen subject
  needing its own review. The cap itself is a separate claim needing its
  own verification
  ([[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343]](a)).
- [ ] The graded reviews' remaining repair items, none applied and none
  affecting the tier (the `refutation_review_2/` grade's condition 5 and the
  `refutation_review_3/` grade's condition 6, both non-binding): (i) either
  declare L327 as a cited-context row or reword the (f) proof's parenthetical
  "(every dwell <= 2^j/3 + 3)", L327(b)'s capacity figure, to the elementary
  cap dwell <= 2^{j-1} (`refutation_review/` Finding 5; `refutation_review_2/`
  Finding 4); (ii) decide whether the EXPLORATORY clause
  (g) stays in the statement field under its label, uncertified by the
  acceptance, or moves to the research collection, and if it stays use
  budget phrasing for its forcing sentence "mass mu_j forces non-hover
  dwells <= c log(1/mu_j)" (`refutation_review/` Finding 4;
  `refutation_review_2/` Finding 2; `refutation_review_3/` F6;
  `refutation_review_4/` R2, which states the budget form). Item (i) edits
  reviewed bytes outside the statement field and is disclosed in Standing when
  made; item (ii) changes the statement field, which
  refreezes it under the frozen-statement rule (`docs/verification.md`,
  Grading and claim standing) and needs its own review. The
  `refutation_review_2/` Finding 8 (the `typer` dependency that
  `import tools` pulls in) is resolved by the evidence page's rerun line,
  which runs in the repository environment. The `refutation_review_2/`
  review's other findings -- "exactly" in (b) outrunning the containment
  the proof shows (Finding 3), dwell_j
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
  (dormant and sharpening-only, since L343 closes the hover target).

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
