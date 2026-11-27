---
name: theory/g2_divergence/div/L330_entry_crossing_run_ledger
desc: |
  L330 (entry/crossing ledger + run reformulation): the run-mass
  identity makes the DIV floor EQUIVALENT to run-mass convergence
  sum_runs dwell 2^{-j}; up-entry lemma (entry from below forces
  v = 1, bottom-band landing, supply half a block); crossing
  calculus (ascents never skip); mod-3 landing parity (half of all
  landing/drop pairs impossible); conditional hover kill (any dwell
  cap 2^{beta j}, beta < 18/25, closes the hover channel). Proved;
  map: T / Syracuse odd points.
tags: []
sources: []
id: L330
statement: |
  Setting as in L329: T(x) = (3x+1)/2 for odd x, x/2 for even x; odd
  points in Syracuse form with step x -> (3x+1)/2^v, v = v_2(3x+1);
  B_j = [2^j, 2^{j+1}); j-runs, dwell, and j(run) per L329's setting.
  (a) RUN-MASS IDENTITY, universal on positive orbits (the dyadic
  bracket needs no value floor):
  (1/2) sum_runs dwell(run) 2^{-j(run)} <= sum_{odd points} 1/x
  <= sum_runs dwell(run) 2^{-j(run)}, the left strict when the run
  mass is finite; hence the reciprocal-sum floor
  (DIV-CLOSE) holds on an orbit iff its run mass
  sum_runs dwell 2^{-j(run)} converges. (b) UP-ENTRY LEMMA (exact):
  if a j-run's entry x_1 has previous odd point x_0 < 2^j ("entry
  from below"), then v(x_0) = 1, x_0 in [(2^{j+1}-1)/3, 2^j), and
  x_1 lands in the bottom band [2^j, (3 2^j + 1)/2) (a v >= 2 step
  from below 2^j stays below 2^j, since 3x_0 + 1 < 2^{j+2}).
  Corollary (band capacity + distinctness + the mod-3 lemma
  L325(b)): on a positive orbit with pairwise distinct values the
  number of entries-from-below into B_j over the whole orbit is
  U_j <= 2^{j-1}/3 + 4 -- density about 1/6 of block integers
  against block capacity about 1/3: up-entries carry at most half of
  a full block. (c) CROSSING CALCULUS: on a divergent orbit (distinct
  values, hence finitely many odd points below every threshold), for
  every j both crossing counts of 2^j (crossings between consecutive
  odd points) are finite and #upward crossings = #downward crossings
  + 1 when the initial odd point is below 2^j (equal otherwise); an
  upward crossing never skips: from odd x < 2^j the next odd point is
  <= (3x+1)/2 < (3 2^j + 1)/2 < 2^{j+1}, so every upward crossing of
  2^j lands in B_j and IS an entry-from-below (U_j = #excursions
  below 2^j, an excursion a maximal segment of odd points below 2^j,
  the initial one included when the initial odd point is below 2^j);
  descents CAN skip blocks. (d) LANDING PARITY RIGIDITY
  (mod 3): an entry-from-above x_1 in B_j with drop v >= 2 has odd
  predecessor x_0 = (2^v x_1 - 1)/3, which requires
  2^v x_1 == 1 (mod 3), i.e. (-1)^v x_1 == 1 (mod 3): x_1 == 1
  (mod 3) admits only EVEN drops v and x_1 == 2 (mod 3) only ODD
  drops (x_1 == 0 (mod 3) is never a landing; multiples of 3 occur
  only as the initial odd point, at most once, by L325(b)). Half of
  all (landing residue, drop parity) pairs are arithmetically
  impossible. (e) CONDITIONAL HOVER KILL (exact exponent gap): if a
  divergent orbit's hover runs (L329(e)) satisfy the sub-capacity
  dwell cap dwell <= 2^{beta j} in B_j for all j >= some j_1, with
  any fixed beta < 18/25, then the hover mass of the blocks j >= j_1
  is at most
  sum_{j >= j_1} 6 2^{(7/25)(j+1)} 2^{beta j} 2^{-j} < infinity
  (exponent 7/25 + beta - 1 < 0; e.g. beta = 7/10 is certified by
  7/25 + 7/10 = 49/50 < 1), the finitely many blocks j < j_1
  contribute finitely, and so the total hover mass
  sum_{hover runs} dwell 2^{-j} is finite. No such cap is proved
  WITHIN THIS CLAIM; L329(f) shows it cannot come from word
  combinatorics alone.
  [map: T; odd points in Syracuse form; runs, dwell, and hover runs
  per L329's setting]
status: proved
tier: 1
lean: Collatz.L330.claim
depends_on:
  - L325
  - L329
created: 2026-07-23T23:30:00Z
updated: 2026-11-23T20:33:20Z
---

# theory/g2_divergence/div/L330_entry_crossing_run_ledger

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/_proof|_proof]]: Proof of L330: the dyadic bracket summed run by run, the up-entry
lemma by exact integer bracketing plus a band count with the mod-3
lemma, crossing finiteness and never-skip ascents from distinct
values, landing parity mod 3, and the conditional hover kill as a
geometric sum with the 49/50 < 1 exponent certificate.

[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/_index|evidence/]]: Machine evidence for L330: the run-mass bracket in exact Fractions
on the four reference orbits, the up-entry lemma exhaustively on
full blocks, supply-cap arithmetic, crossing and excursion
identities, the landing-parity sweep, and the hover-kill exponent
certificates. Exact integer/Fraction arithmetic; exit 0 = green.

***

**Significance.** The accounting reformulation of the program:
clause (a) converts the DIV reciprocal-sum floor of
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]]
(consumed for the floor's five-way equivalence and, in (b)/(d), the
mod-3 lemma) into a statement about RUNS -- dwell mass per block --
which is the currency every later mechanism trades in. Clauses
(b)-(d) are the ledger: entries into a block arrive either from
below (forced v = 1, bottom band, supply capped at half a block) or
from above (mod-3 drop-parity rigidity kills half of all
landing/drop pairs), and ascents never skip while descents can.
Clause (e) spends
[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/_index|L329]]'s
hover count cap (consumed) to make the hover channel's death
CONDITIONAL on a single exponent: any per-run dwell cap
2^{beta j} with beta < 18/25 finishes it. The criterion is
widened (any beta < 1, one polylog below capacity) by the
circle-pinning claim
[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/_index|L335]]
(its (f) supersedes-by-improvement clause (e) here, which remains
true), and the required cap itself was then proved as the
dwell-cap theorem
[[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343]]
(dwell_j <= 2 L*(j) - 1 off eventual periodicity), CLOSING the
hover channel on distinct-values orbits. The spray channel -- entry counts,
clause (b)-(d) terrain -- is the program's sole remaining residual,
carried as the spray_chain_pinning program door on L325.

**What this claim does NOT assert.** No dwell cap is proved here:
(e) is a conditional, and its antecedent is supplied by nothing in
this claim. No entry-count summability: (b) caps up-entry supply at
HALF capacity per block -- a per-block constant-density cap, exactly
the shape the localization of
[[theory/g2_divergence/div/L327_occupancy_criterion_capacity/_index|L327]](c)
proves can never close the floor by itself. The crossing identity
(c) is exact bookkeeping, not a bound; the parity rigidity (d)
halves a pair count without bounding either factor.

**Walled routes.** Three pricing routes are walled with graded bricks --
[[research/g2_divergence/div/entry_crossing_run_ledger_l330/doors/single_step_transport/_index|single_step_transport]]
(exactly conservative: every single-step-financed channel measure is a
constant-factor sub-sum of the reciprocal sum itself),
[[research/g2_divergence/div/entry_crossing_run_ledger_l330/doors/capacity_composition_lp/_index|capacity_composition_lp]]
(pigeonhole-only binding, with an explicit 1.78x-headroom flow), and
[[research/g2_divergence/div/entry_crossing_run_ledger_l330/doors/dwell_blind_pricing/_index|dwell_blind_pricing]]
(judgment on the kill pair, graded reopen opt-ins in its body) -- and
[[research/g2_divergence/div/entry_crossing_run_ledger_l330/doors/drift_dwell_cap/_index|drift_dwell_cap]]
is dormant, mooted by the residue-side closure.

**Statement notes (fidelity).** The statement is the source row's
canonical content with clause labels (a)-(e) kept. Three precision
repairs are stated explicitly rather than silently: (1) the source's
crossing-count sentence "#upward = #downward + 1" carried its
initial-position caveat only parenthetically; here the dichotomy
(+1 when the initial odd point is below 2^j, equal otherwise) is in
the statement. (2) The source's (d) recorded "x_1 == 0 mod 3 occurs
at most once"; the sharper true reading, kept here, is that a
multiple of 3 is never a LANDING at all (2^v x_1 == 0 (mod 3) has no
odd predecessor of the descent form) -- it can only be the orbit's
initial odd point, which is the mod-3 lemma's "at most once". (3) The
(e) display as reviewed on 2026-09-18T12:20:51Z summed over all j
while the dwell cap is hypothesized only for j >= j_1; the display
here sums over j >= j_1 and carries the finitely many blocks j < j_1
as a finite prefix, the form the proof proves (the repair the review's
grade required; see Standing). The first two repairs preserve the
proved content and nothing weakens; the third weakens an intermediate
display to exactly what the proof proves, the clause's conclusion (a
finite total hover mass) unchanged.

**Proof shape.** [_proof.md](_proof.md): (a) is the two-sided dyadic
bracket summed run by run; (b) is exact integer bracketing plus a
band count; (c) is finiteness from distinct values plus the
never-skip inequality; (d) is arithmetic mod 3; (e) is L329(e)'s
count times the capped dwell, summed geometrically with the
49/50 < 1 certificate. Evidence: the bracket, ledger, parity, and
crossing identities exactly on the four reference orbits, the
up-entry lemma exhaustively on full blocks, and the exponent
certificates in exact rationals ([evidence/](evidence/)).

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L330 as the run-mass ledger of its floor lane: the reciprocal sum
rewritten over block runs, splitting the residual into the hover
channel (since closed) and the spray channel that remains the
program's obstruction]].

**Standing.** Proved by the self-contained argument in [_proof.md](_proof.md),
with the three declared statement repairs (the crossing-count dichotomy; the
landing-congruence sharpening; the (e) display in the proof's form) named in
the statement notes and the four corrections described below.
Tier 1 on a filed record: the statement field, [_proof.md](_proof.md) and
`evidence/main.py` as frozen on 2026-10-07, after that day's correction,
survived an independent fresh-context refutation-charge review (reviewer:
independent fresh-context reviewer, Claude Opus 5.5; verdict
**refutation-failed**), graded **PASS** by a separately spawned fresh-context
grader (Claude Opus 5.5), distinct from author and reviewer, whose grade
asserts tier 1 for L330 as so frozen, in force as its condition 1 states
(below); the record -- the report, the reviewer's legs `checks.py` with
`checks.out`, the grade, and the grader's third-route check `grader_check.py`
with `grader_check.out` -- is retained under
[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_3/_index|evidence/verify/refutation_review_3/]],
whose filing page names the subject by date and paths, the reviewer and the
grader by role and model, and the dependency reading; this card records the
tier citing that grade (`grade.md`) and the report (`report.md`) and asserts
none of its own. The acceptance covers the statement field,
[_proof.md](_proof.md) and `evidence/main.py`; `evidence/_index.md` is not
part of that subject. The reviewer wrote the report during the blind cycle
and returned its text, and the commissioner filed that text verbatim as
`report.md` on 2026-10-07 at 21:38Z, after the verdict and before the grade;
the grader confirmed the filing byte for byte. The reviewer disclosed one
exposure: a directory listing of `evidence/` showed it the names of the
earlier record folders `refutation_review/` and `refutation_review_2/` and of
their files, none of which it opened; the grade ruled the exposure immaterial
by the content test (nothing in the report could only have come from those
names, some of which label the earlier review's planted mutants, and the
names carry no verdict or finding). The review re-derived every clause and
attacked the run convention of (a), the supply-cap constant and "at most
half" gloss of (b), the crossing alternation and excursion count of (c), the
mod-3 table of (d) and the series of (e), with exact legs over every seed up
to 30000; the grader reran the evidence and the legs, re-derived (a) to (e)
by hand, and checked them by a third route on seeds neither program used.
Five findings, none demoting, none applied at filing: F1, (a) imports runs
"per L329's setting", where blocks start at j = 2, while this statement's B_j
and the proof's "every odd point lies in exactly one run" fix runs over every
j >= 0, under which (a) holds (the j >= 2 reading fails on 5 -> 1, where
S = 6/5 > M = 1/4) -- a wording risk, not a defect; F2, (b)'s "at most half
of a full block" holds as the density comparison it states, and literally
because the landings from below are exactly the band's n == 5 (mod 6); F3,
(d)'s "half of all pairs" is exact over the landing residues 1 and 2 (four of
the six pairs are impossible when residue 0 is counted); F4, (a) attaches the
label DIV-CLOSE, which L325(e) uses for a global implication, to the
per-orbit floor, which it names explicitly; F5, docstring item 4 of
`evidence/main.py` says the crossing calculus is checked at "every threshold
j", while the reviewed code visits only j = 2..bit_length(seed) ((c) is proved
analytically, and the reviewer's leg D and the grader's leg R cover every
threshold). The grade requires no repair; any edit to the statement field,
F1's suggested setting line included, is a new subject needing its own
review. F5's correction is made in the first of the two exact forms the
grade's condition 3 permits: line 132 of `evidence/main.py` reads
`top = max(points).bit_length() + 1`, so check 4 visits every threshold up
to the bit length of the orbit's largest odd point. That line is the one
place where the current text differs from the reviewed text, and the
acceptance stays in force. The grade's condition 1: the premises are
L325 (its (a) distinct values and its (b) mod-3 lemma, with the term
"reciprocal-sum floor (DIV-CLOSE)") and L329 (its setting, its (e) hover
count cap, and its (f), cited in (e)'s fence). At grading, on
2026-10-07T21:45Z, the ledger read both proved, tier 1, with no stale mark.
L329's statement field was then the text its tier-1 grade of 2026-09-18
reviewed.
L325's statement field was corrected after its grade of 2026-09-18, so that
grade warrants no tier for its current text, and its fresh review was
then ungraded; the grade therefore asserts L330's tier 1 only once L325
stands at tier at least 1 with no stale mark on a filed PASS grade of a
fresh review of its current statement, promoted first. That review's grade,
`wiki/theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_2/grade.md`,
was filed on 2026-10-07 as a PASS asserting tier 1, and the order is L325,
then L330, recorded on both cards. If L325 later falls to tier 0 only for
want of a retained record, this acceptance stays in force and this card
discloses L325's live standing; if L325 or L329 is refuted, or its proof
fails on a clause consumed here, L330 becomes stale. Both premises' statement
fields were repaired after this grade: L325's clause (e) gained a base-time
phrase, which L330 does not consume, and L329's (f) parenthetical states the
rotation coding with its per-step correction, a precision that changes nothing
that the fence in L330's (e) cites. Each reads tier 1 on a graded review of its
repaired statement, dated 2026-11-11 and filed under its card (L325's as
`evidence/verify/refutation_review_3/`, L329's as
`evidence/verify/refutation_review_2/`), so this acceptance stays in force.
L343 is named in the proof as consumed nowhere, and the review and the grade
confirmed it.
After the earlier review, the statement field was corrected at Findings 1 to
4 of its `report.md` under `evidence/verify/refutation_review_2/`:
(a)'s left inequality from "<" to "<=", strict when the run mass is finite
([_proof.md](_proof.md) (a) derives strictness termwise, which survives a
finite run mass and fails when both totals are infinite); (b)'s gloss from
"1/6 of block odds" to "1/6 of block integers", the unit of the proof's (b);
(c)'s "the next odd point is < (3x+1)/2" to "<= (3x+1)/2", the proof's (c)
relation, an equality at v = 1; and (c)'s crossings defined as between
consecutive odd points, with "up to the initial position" replaced by the
definition of an excursion (a maximal segment of odd points below 2^j, the
initial one included), under which [_proof.md](_proof.md) (c) derives
U_j = #excursions. The change to (a) weakens the display to what the proof
proves; the other three are precisions. The corrected statement is the
subject of the record above.
The earlier graded review of the statement as repaired on
2026-09-18T14:25:53Z, before that correction, is retained under
[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_2/_index|evidence/verify/refutation_review_2/]]
(reviewer: fresh-context session, Claude Fable 5.1; verdict
**refutation-failed**; graded **PASS** by a separately spawned fresh-context
grader, Claude Fable 5.1, distinct from author and reviewer); its grade
states that this PASS is the tier-1 acceptance of L330 as frozen on
2026-09-18T14:25:53Z (the statement field, `_proof.md`, `evidence/_index.md`
and `evidence/main.py`), and its filing page names the subject by date and
paths, the reviewer and the grader by role and model, the grade's five
conditions and the dependency rows as read and as live. Under the
frozen-statement rule (`docs/verification.md`, Grading and claim standing)
that record warranted the statement as it then stood and
warrants no tier for the corrected statement. The review ran fourteen
attacks -- the run mass by block histogram and the bracket on 200 random
seeds, the infinite-total edge of (a), the up-entry inequalities in closed
form to j = 400 and on random x_0 to j = 200, the band count against the
exact maximum, the gloss units, U_j on 67 orbits, the crossing calculus on
synthetic divergent-shape sequences and on real orbits cut after their last
upward crossing, never-skip strictness, the mod-3 residue table for v <= 60,
the exponent and tail certificates, premise fidelity, and the author
evidence with six planted falsehoods (each caught) and two probes -- by a
route structurally distinct from the author's; the grader reran the
evidence, the legs and the planted controls and re-derived the (b)
corollary, the (e) tail, the (c) crossing calculus, the (a) bracket and (d)
by its own routes. Seven findings, none load-bearing, none applied at that
filing. Findings 1 to 4 were statement wording and display defects: (a)'s
strict "(1/2) M < S" fails for whole-orbit totals when both are infinite, as
on every eventually periodic orbit (the non-strict bracket, the strict form
for finite M and the "iff" hold); (b)'s gloss "1/6 of block odds" had the
wrong unit (2^{j-1}/3 is about 1/6 of the block's 2^j integers and 1/3 of
its odd integers; the bound and the "half" ratio are correct); (c)'s
"< (3x+1)/2" should be "<=" (equality at v = 1; the conclusion
x_1 < 2^{j+1} survives); and (c) left "crossing" undefined (the
consecutive-odd-point reading is the one consistent reading) and misplaced
"up to the initial position" (the correction relates #excursions and U_j
to #downward crossings); they are the corrections above. Finding
5 is informational ((b)'s "+1 for a multiple of 3" is never needed, an
entry-from-below being == 2 (mod 3)), and Findings 6 and 7 concern the
evidence (two assertions that cannot fail; the `evidence/_index.md` rerun
line assuming the repository environment). That acceptance covered the
statement field, [_proof.md](_proof.md), `evidence/_index.md` and
`evidence/main.py` as they stood on 2026-09-18T14:25:53Z, which were the
current bytes until the correction above: until then this folder changed only
in this card's `tier:` line, `updated:` stamp, Standing and Roadmap, the
description and standing prose of `evidence/verify/_index.md`, the generated
`verify/` row and `updated:` stamp of `evidence/_index.md`, the added record
and the leaf-page delimiter carried into `_proof.md`. Its
grade's condition 2 read L325 and L329, consumed as that record reads them,
at tier 1 with no stale mark at its landing, as on 2026-09-18T14:25:53Z, in
the order L325, L329, then L330. Its reviewer disclosed one exposure: after
every attack and finding was fixed, a diff of the extraction's
`evidence/_index.md` against the frozen file printed the cut
`evidence/verify/` paragraph, which
recounts the earlier harness leg and the graded review as of
2026-09-18T12:20:51Z with its verdict and grade words and its tier remark;
the grade ruled it immaterial by the content test (nothing in the report
could only have come from those lines, and neither the direction of any
attack nor the strength of the refutation charge followed them), and the
record page states the exposure and the ruling. The earliest graded review,
of the text before the (e) display repair, is retained under
[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]]
(subject as of 2026-09-18T12:20:51Z; verdict refutation-failed; grade PASS
with tier 1 asserted for the reviewed text conditional on the display repair,
which is declared in the statement notes); under the frozen-statement rule
that record left this card author-recorded until the repaired statement was
reviewed afresh, which `refutation_review_2/` did. The earlier fresh-context
harness retained under
[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/_index|evidence/verify/]]
(`main.py`) is a leg without a report and confers no tier. The
declaration named in the `lean:` field, `Collatz.L330.claim`, exists in the
Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound;
no sorry, no native_decide); its proof imports the Lean modules of L325 and L329.
No `Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, and the tier stays as recorded (tier 1).

## Roadmap

- [x] Tier 1: filed at `evidence/verify/refutation_review_3/` -- the
  subject by date and paths (the statement field as frozen on
  2026-10-07, `_proof.md` and `evidence/main.py`), the fresh-context
  reviewer's report with its restatement, attacks and verdict
  refutation-failed, the reviewer's legs with their output, the grader's
  third-route check with its output, and the grade PASS by a grader
  distinct from author and reviewer, asserting tier 1 in force once L325
  is promoted on its own fresh grade, in the order L325, then L330. The
  graded review under `evidence/verify/refutation_review_2/` covers the
  statement as it stood on 2026-09-18T14:25:53Z, before the correction;
  the one under `evidence/verify/refutation_review/` covers
  the text before the (e) display repair; the retained reviewer harness
  under `evidence/verify/` is a leg, not a report.
- [ ] The third review's open findings: F1 to F4 are wording findings, and
  any edit to the statement field for them, F1's setting line included, is
  a new subject needing its own review.
- [ ] The second review's remaining findings: Finding 5's sharper supply
  (about 2^{j-1}/6) is unclaimed; Finding 6 (two evidence assertions that
  cannot fail) is an evidence note; Finding 7 is resolved, the
  `evidence/_index.md` rerun line running from the repository root through
  `uv run --no-sync python`. None affects the verdict. Its wording Findings 1 to 4
  were applied to the statement field (Standing).
- [ ] Mint both bands' entry caps: the walled LP door's positive
  residue is a harness that closes the moment BOTH are minted
  (either band alone leaves the LP unbounded).

**Next:**
1. Attack the spray residual through
   [[research/g2_divergence/div/divclose_equivalence_package_l325/doors/spray_chain_pinning/_index|spray_chain_pinning]]
   on L325 -- the ledger's entry/crossing/parity clauses are that door's working
   currency.
2. Mint the two band entry caps as claims and fire the LP harness left as
   [[research/g2_divergence/div/entry_crossing_run_ledger_l330/doors/capacity_composition_lp/_index|capacity_composition_lp]]'s
   positive residue.
3. Reopen a walled door only by its stated condition (genuinely
   multi-step mechanisms for transport; the graded opt-ins on
   dwell-blind pricing).

## Research

Approaches and exploratory work concerning L330 are collected in
[[research/g2_divergence/div/entry_crossing_run_ledger_l330/_index|its research collection]].
