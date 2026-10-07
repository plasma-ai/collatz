---
name: theory/wall/drift/L259_packing_consumption_cadence
desc: |
  L259 (packing consumption at the corrected cadence): L63's
  packing cap, consumed against the factor-6 mark schedule.
  Reciprocal-R ledger and dwell-count ledger; the R-path-cap floor
  2000/1649, exactly 6x the demand coefficient 1000/4947; the
  at-or-below-standing-peak dwell reading excluded at M* = 2 and
  every M in [2, 60]; certified overshoot norm g(6) > 3 > g(10):
  packing binds tighter at factor-6 spacing. Schedule only -- no
  orbit realizability claimed. Proved; map: Syracuse.
tags: []
sources: []
id: L259
statement: |
  Map: Syracuse (odd-to-odd blocks; the shared tools package fixes
  the definition). For an odd positive orbit (x_j)_{j>=0} with
  halving totals S_j (S_0 = 0), write R_j = 3^j/2^{S_j} and
  y_j = x_j/R_j (exact rationals), so P_p = y_p/x_0 is the packing
  product of L63(ii) with all p block steps odd; on a DIVERGENT
  positive Syracuse orbit the values are distinct (L29 terrain)
  and P_p <= e^{1/2} p^{1/6}. THE SCHEDULE (a schedule, not an
  orbit; no realizability is claimed and none is used): c =
  4947/1000, base depth 30, q_0 = max{q : (2^30 c)^6 >= (6q)^5}
  = 78007953752, marks q_m = q_0 6^m, depths u_m = min{u >= 30 :
  (2^u c)^6 >= q_{m+1}^5} -- the one-mark-ahead cadence: the depth
  at mark m is sized to the NEXT mark's demand. All legs constrain
  realizations of this schedule by divergent orbits. (i)
  RECIPROCAL-R LEDGER: y_{j+1} = y_j + 1/(3 R_j) exactly, so
  sum_{j<p} 1/R_j = 3 (y_p - x_0) = 3 x_0 (P_p - 1) <=
  3 x_0 (e^{1/2} p^{1/6} - 1); hence the DWELL-COUNT LEDGER
  #{j < p : R_j <= 6^V} <= 3 x_0 6^V (e^{1/2} p^{1/6} - 1). (ii)
  R-PATH-CAP FLOOR, the 6x sharpening: if R_j <= (A/x_0) j^{5/6}
  on [j_0, p) then sum_{j<p} 1/R_j >= (x_0/A) sum j^{-5/6} ~
  (6/A) x_0 p^{1/6}, so every rational A < 2000/1649 is
  contradicted at an explicit p*(A, j_0); EXACT IDENTITY
  2000 * 4947 = 6 * 1000 * 1649: the floor threshold 2000/1649 is
  exactly SIX TIMES the demand coefficient 1000/4947
  (6 = 1/(1 - 5/6), the demand exponent's own constant). Kill
  instances: A = 1000/4947 dies at p* = 2 (j_0 = 1) and 225
  (j_0 = 100); A = 9/10, a certified cover of the one-mark-ahead
  dwell level (6^{5/6}/c < 9/10, certificate 6^5 1000^6 10^6 <
  4947^6 9^6), dies at p* = 73 and 84372. (iii) BAND EXCLUSION,
  stretch-resolved: the at-or-below-the-standing-peak dwell
  reading (R_j <= 2^{u_m}/x_0 on stretch (q_m, q_{m+1}])
  over-consumes the packing budget at explicit M* = 2, and the
  kill inequality holds at EVERY M in [2, 60] (exact rational
  stretch sums): realizations of the schedule must overshoot its
  standing peaks. Two marks ahead the test does NOT fire at any
  M <= 60, with certified asymptotic margin 6^{5/6} > 445/100 >
  326/100 > g(6) -- not a horizon artifact. (iv) OVERSHOOT NORM,
  the cadence comparison: dwell at Lambda x (demand at stretch
  start) with mark spacing lambda over-consumes by
  lambda^{5/6} g(lambda)/Lambda, g(lambda) = sum_{i=0..5}
  lambda^{-i/6}; one-mark-ahead has Lambda = r lambda^{5/6} with
  r in [1, 2) bit-rounding, so it dies at BOTH cadences (the
  hypothetical one-decade-ahead band also fires, at its own
  explicit K* = 2; the exclusion is stretch-resolved, not a
  spacing threshold). The cadence-sensitive quantity is the forced
  overshoot factor g(lambda), decreasing in spacing: CERTIFIED
  BRACKETS g(6) > 3 > g(10) (per-term 6th-power rational brackets
  6^{-i/6} > (74, 55, 40, 30, 22)/100 summing > 2; 10^{-i/6} <
  (69, 47, 32, 22, 15)/100 summing < 2). Packing binds strictly
  tighter at the factor-6 cadence than at decade spacing, in the
  overshoot norm. (v) DIVISION OF LABOR: value space is
  counting's -- distinct values alone kill value-band peak-dwell
  at every mark (10 q_m > 2^{u_m} + 1, all m <= 60), and the
  smallest-odds harmonic bound is strictly tighter than the
  packing shadow 3 (e^{1/2} p^{1/6} - 1) at every tested p in
  {10, 100, 10^4, 10^6} (certified via e^{1/2} > 1648/1000,
  1648^2 = 2715904 < 2718281). R-space is packing's: counting is
  silent on R-bands (exhibit: a dwell set R <= 1 of 12 steps with
  all-distinct values spanning a factor > 100) while the ledger
  (i) bounds them. Every leg only EXCLUDES readings or reports
  test-not-fired; a not-fired test admits nothing
status: proved
tier: 1
depends_on: [L63]
created: 2026-07-23T21:00:00Z
updated: 2026-10-07T20:18:47Z
---

# theory/wall/drift/L259_packing_consumption_cadence

[[theory/wall/drift/_index|..]]

[[theory/wall/drift/L259_packing_consumption_cadence/_proof|_proof]]: Proof of L259 (packing consumption at the corrected cadence):
(i) by one-line telescoping of y_{j+1} = y_j + 1/(3 R_j) under
L63's cap; (ii) by lower-summing j^{-5/6} against the budget;
(iii)-(iv) by exact rational stretch sums and the geometric
identity behind g(lambda), with per-term 6th-power brackets;
(v) by distinct-value counting. Order/positivity atoms only.

[[theory/wall/drift/L259_packing_consumption_cadence/evidence/_index|evidence/]]: Machine evidence for L259: the schedule base q_0 and e-enclosures
re-derived and certified, the reciprocal-R and dwell-count
ledgers at every prefix of long rides (full mode adds a
2^181-scale anchor), the 6x identity with all four path-cap
kills at their explicit p*, the band exclusion at M* = 2 and
every M in [2, 60], the decade comparison with K* = 2, the
overshoot brackets g(6) > 3 > g(10), and the division-of-labor
legs.

***

**Significance.** This is
[[theory/wall/drift/L63_quantified_drift_floor/_index|L63]](ii) consumed: the
packing cap, idle as a bound, priced against a concrete deep-arrival
schedule at its corrected one-mark-ahead cadence. Three objects come
out. The reciprocal-R ledger (i) converts the cap into a budget on
time-at-low-R — the currency in which dwell readings are priced. The
6x identity (ii) locates the path-cap floor exactly six times above
the demand coefficient: a demand bar forces the running maximum to
cross its curve once per prefix, while packing forces the path above
the six-fold-higher curve somewhere in every long enough window. And
the overshoot norm (iv) makes the cadence question — does
packing bind tighter at the corrected cadence? — exact: the forced
overshoot factor g(lambda) decreases in mark spacing, with certified
brackets g(6) > 3 > g(10), so the factor-6 cadence forces a strictly
larger overshoot above its standing peaks than decade spacing would.
Tighter binding kills neither the schedule nor its candidate: the
newly excluded object is the at-or-below-standing-peak dwell
READING (iii), which the schedule — a peak schedule — never claimed.

**Conventions.** Everything is Syracuse-side: block index p, all
steps odd, so L63(ii)'s odd-step count is the block count itself and
the cap reads P_p <= e^{1/2} p^{1/6}. R_j and y_j are exact
rationals; no real number appears in any certified comparison — the
e-enclosures are the rational brackets 2718281/10^6 < e <
2719201/10^6 = (1649/1000)^2, giving 1648/1000 < e^{1/2} <
1649/1000, each direction used only where its sign certifies. The
telescoping identity behind (i) is L92 terrain, re-derived in one
line in the proof; the sibling span accounting on the charter side
is [[theory/wall/drift/L134_depth_capacity_ledger/_index|L134]] (informative
here; nothing below consumes it).

**Scope.** The profile is a SCHEDULE: a mark/depth table, not an
orbit. No realizability is claimed, and every leg is one-directional
— it excludes readings of the schedule by divergent orbits (under
L29-terrain distinctness) or reports that a test did not fire, and a
not-fired test admits nothing. The exclusions are R-space objects
only: by (v), every value-space shadow of the packing cap is
dominated by plain counting of distinct values, so the claim's new
content lives exactly where counting is silent. The two-marks-ahead
reading survives (iii) at both cadences — that is a fence, not an
endorsement.

**Area frame.** [[theory/wall/_index|The wall chapter frames this claim as
the drift family's consumption exercise: the packing cap priced
against the factor-6 cadence, exclusion-shaped with nothing
reopenable behind it]].

**Standing.** Proved at tier 1 (see [_proof.md](_proof.md)), consuming
[[theory/wall/drift/L63_quantified_drift_floor/_index|L63]](ii) with
k_p = p as its one premise. Machine evidence green in quick and full modes:
the ledger identity at every prefix of long rides including a deep
2^181-scale anchor, the cap and dwell-count ledgers on data, the 6x
identity and the path-cap kills at their explicit p*, the band exclusion at
M* = 2 and every M in [2, 60], the two-marks-ahead not-fired sweep with its
asymptotic margin, the decade comparison including the K* = 2 firing, the
g-brackets, and the division-of-labor legs. The whole statement survived an
independent fresh-context refutation-charge review as of 2026-09-18
(reviewer: fresh-context session, Claude Fable 5.1; verdict
**refutation-failed**), graded **PASS** with tier 1 asserted by a
separately spawned fresh-context grader (Claude Fable 5.1), distinct from
author and reviewer; the record -- report, grade, the reviewer's leg and
twelve planted controls with their transcripts, and the grader's spot-check
with its output -- is retained under
[[theory/wall/drift/L259_packing_consumption_cadence/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]],
whose filing page names the subject by date and paths, the reviewer and
the grader by role and model, and the dependency rows read; this card
records the tier citing that grade (`grade.md`) and the report
(`report.md`) and asserts none of its own. The review re-derived the ledger
(i) in sum and product form, matched the product to L63's at the cut with
exactly p odd steps, and checked both exactly on five rides; reproduced
every path-cap kill two-sidedly in exact arithmetic (floor and ceiling
sums over Newton integer roots) with the threshold direction
2000/1649 < 2 e^{-1/2}; recomputed the band exclusion by its own exact
stretch sums (first firing at M* = 2, every M in [2, 60], the two-ahead
test silent through M = 61) and bounded the two-ahead ratio analytically
for every M (at most 0.730); derived the finite-M form of the overshoot
ratio and verified all ten per-term brackets as exact sixth-power
comparisons; checked the counting legs, the e-enclosures and the p = 0
edge; reran the author evidence in both modes and planted twelve controls
on it, nine exiting 1 on the check named and three green by design; the
grader re-derived the ledger from the classical closed form, the M* = 2
firing from a hand-written two-stretch sum and the kills with exact
fractions, confirmed the extraction against the frozen revision, reran the
evidence, the reviewer's leg and the controls, and ran the content test for
independence. Eight findings, none load-bearing, recorded on the record
page and none applied: the statement omits p >= 1, so its cap and ledger
display fail read at p = 0 (Finding 1, low); the stated p* = 73, 225,
84372 are the first firings of the certified lower sums, the true first
violations being 33, 224, 82464 -- any of these is a valid kill point
(Finding 2, low to medium); A = 9/10 covers only the unrounded dwell level,
the bit-rounded band's path-cap coefficient reaching 1.795 on 37 of 61
stretches, so the actual schedule reading is excluded by (iii), not by
(ii)'s A = 9/10 kill (Finding 3, low to medium); the evidence's two-ahead
scan stops at M = 59 while its label and the statement say M <= 60, M = 60
and 61 verified silent independently (Finding 4, low); (iv)'s
over-consumption factor is an asymptotic normal form against the certified
budget, worded as exact (Finding 5, low); "dies at both cadences"
asymptotically needs g(10) > 2, true but not certified in the frozen
evidence (Finding 6, low); the aggregate 75 + 56 + 41 + 31 + 23 < 245
certifies g(6) < 3.45, not the 3.26 named, though the per-term brackets sum
to exactly 226 so 326/100 > g(6) is true (Finding 7, low); the 703
exhibit's span > 100 relies on including j = 0 (Finding 8, observation).
The acceptance applies to the statement field with its Conventions and
Scope paragraphs, [_proof.md](_proof.md), `evidence/_index.md` and
`evidence/main.py` as they stood on 2026-09-18, which are the current
text: since that date this folder has changed only in this card's tier
line, `updated:` stamp and body (Significance, Standing and Roadmap;
on 2026-10-07 the Significance paragraph's window reading of (ii) and
the first consumer note's A = 23/20 kill point were corrected in
wording), the `verify/` row and `updated:` stamp in `evidence/_index.md`,
and the added
`evidence/verify/` record; when any finding's repair is made (the grade's
fourth condition names adding p >= 1, extending the two-ahead scan to M =
60 and replacing < 245 by <= 226), it is an edit to a reviewed byte
disclosed here. Dependency reading: L63 proved, tier 1, no
`standing: stale` mark as of 2026-09-18 and in the live ledger at this
filing, the reading the grade's second condition requires; L63 was accepted
first, on its own record at `evidence/verify/refutation_review/` filed at
the landing of 2026-09-18, and L259 second, at this landing; L63 consumes
nothing, so there is no cycle. An accepted review is read at its filing,
and a grade written conditional on a premise's tier is governed by its
condition: the condition is met at this filing; should L63 later fall to
tier 0 for want of a retained record, this acceptance stays in force and
this card discloses L63's live standing; should L63 be refuted or return to
open, this claim becomes stale under the standing rules. L29 (distinct
values on a divergent orbit) and L92 (the telescoping identity) are cited
as terrain and are not in `depends_on`: the direction of L29 used is the
hypothesis clause L63(ii) itself names, and the L92 identity is re-derived
in one line in the proof and again by the reviewer and the grader; neither
is load-bearing, as the grade resolved, and `depends_on` is unchanged. An
earlier fresh-context refutation review described on this card through
2026-09-18 -- re-deriving the telescoping and 6x identities by hand,
auditing the enclosure direction at every consumption site, re-running the
evidence with two risk-direction mutations caught, and pressing three
attack legs (a blind schedule and ledger re-derivation, a kill audit with a
sub-threshold ladder and the threshold 2000/1649 silent to 2 x 10^4, and an
exponent-seam leg moving the floor to k x 1000/4947 at cap exponent
1 - 1/k for k = 4, 5, 8) -- left no retained record and conferred no tier.
Two consumer notes stand: near-threshold path-cap kills fire at p* growing
like the sixth power of the inverse margin (A = 23/20 at j_0 = 1 first
fires at p* = 232359 in the certified lower sums, the true first violation
lying near 6.6 x 10^4) -- explicit and finite exactly as claimed, but not
small, so a consumer wanting early kills must price its A well below the
floor; and the
on-data dwell-count check uses the upper enclosure, weaker than the
display's exact-e form, the exact form following from the cap, which is
checked on data in the stronger lower-enclosure shape. Doors judged: none
-- every leg is exclusion-shaped or test-not-fired, and nothing reopenable
stands behind the page. No Lean declaration exists for this claim, so tier
2 is not in question.

## Roadmap

- [x] Tier 1: filed at `evidence/verify/refutation_review/` --
  the subject revision and paths, the fresh-context reviewer's report with
  its restatement, eleven attacks and verdict refutation-failed, the
  reviewer's leg and twelve planted controls with their transcripts, the
  grader's spot-check with its output, and the grade PASS by a grader
  distinct from author and reviewer.
- [ ] The review's non-blocking repairs, each an edit to a reviewed byte to
  be disclosed on the standing line when made (the grade's fourth
  condition): add p >= 1 to the statement's cap and ledger display
  (Finding 1); extend the evidence's two-ahead scan to M = 60 so that the
  check label and the statement's M <= 60 match the range scanned
  (Finding 4); replace the aggregate `< 245` by `<= 226` in
  `evidence/main.py` so that the check certifies the 326/100 it names
  (Finding 7); and the wording notes -- the statement's p* are
  certificate-relative (Finding 2), A = 9/10 covers the unrounded level
  only (Finding 3), (iv)'s factor is asymptotic (Finding 5), and g(10) > 2
  has no certificate (Finding 6). Adding L29 to `depends_on` is the
  grade's optional editorial disclosure, not made here.
- [x] Machine evidence green in quick and full modes, exact arithmetic
  in every certificate (full mode adds the 2^181-scale anchor).
- [x] Consumer note stands: near-threshold path-cap kills fire at p*
  growing like the sixth power of the inverse margin — a consumer
  wanting early kills must price its A well below the floor.

Nothing mathematical is open; every leg is exclusion-shaped or
test-not-fired, and nothing reopenable stands behind the page (doors
judged: none).
