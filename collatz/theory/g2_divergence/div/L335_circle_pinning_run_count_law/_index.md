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
  linear divergence -- the hover residual gap is one factor of
  j^{1+eps} below capacity. (g) ROUTE LEDGER (EXPLORATORY --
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
tier: 0
depends_on:
  - L325
  - L329
  - L330
created: 2026-07-24T00:20:00Z
updated: 2026-09-05T00:54:50Z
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
multiplicatively (W(m) ~ (4/3)^m); this claim shows the in-block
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
minimum.

**Standing after the lane's later motion.** Two later claims touch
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
is now filed in this lane. Neither claim is consumed by this one.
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

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L335 as the geometric upgrade of its floor lane's rigidity engine: the
circle gluing that makes itinerary complexity Sturmian-linear and
widens the hover-kill criterion to any beta < 1]].

**Standing.** Proved. The argument
is re-derived here in full; the statement matches the registry row
of record for L335 with its riders kept.

Author-recorded (tier 0): this card describes a fresh-context refutation
review -- the statement compared clause-for-clause against the row AND the
canonical source section (all display constants exact: the gap, the seven
exception points, the tail closed forms, all four delta' values, the 13/12
certificate, the L*(j) bound), with all three row riders kept and the
later-motion prose verified plain-text and consumed nowhere; every load-bearing
step re-derived by hand (branch endpoints and the 1/4 gap, the unique seam
preimage, gamma integrality with its v_2 = j+2 successor, the S_m collapse, the
Lemma-T assembly, the exact Abel layer sum, the delta' recomputations, and the
threshold at j + 1 >= 9), with no circularity (deps upstream; (f) supersedes
L330(e) by improvement without consuming it); both evidence modes green with
the census provenance honest and three mutation probes convicting red and fast;
both doors honestly labeled (the EIM door a judgment kill with its reopen
condition, not an overstated wall); and an original attack recounting by
different methods -- an independent arc-endpoint itinerary census in exact
rationals at j = 2..12, the law brute-forced on blocks outside the filed scan
(j = 13, 14), a fresh 18-digit-seed orbit form, and boundary probes at every
even j <= 18 -- with zero true witnesses (the attack's lone probe failure was
the verifier's own unconditional misreading of the in-block dichotomy fence,
corrected on its side and recorded as confirmation that the fence is
load-bearing) -- that failed to refute the claim, with zero precision findings.
No report of that review (subject revision, paths, scope, verdict, independence
section) and no grade by a distinct grader is retained, so the description
confers no tier. The review's harness is retained verbatim under
[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, not a report; the standing rests on the proof and evidence
named here and on that leg.

## Roadmap

- [ ] Tier 1: an independent fresh-context refutation review under the
  verification contract, with its report (subject revision, paths, scope,
  verdict, independence section, parts (a)-(e)) and a distinct grader's grade
  retained under `evidence/verify/`; the retained reviewer harness there is a
  leg, not a report.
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
