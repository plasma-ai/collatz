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
  (1/2) sum_runs dwell(run) 2^{-j(run)} < sum_{odd points} 1/x
  <= sum_runs dwell(run) 2^{-j(run)}; hence the reciprocal-sum floor
  (DIV-CLOSE) holds on an orbit iff its run mass
  sum_runs dwell 2^{-j(run)} converges. (b) UP-ENTRY LEMMA (exact):
  if a j-run's entry x_1 has previous odd point x_0 < 2^j ("entry
  from below"), then v(x_0) = 1, x_0 in [(2^{j+1}-1)/3, 2^j), and
  x_1 lands in the bottom band [2^j, (3 2^j + 1)/2) (a v >= 2 step
  from below 2^j stays below 2^j, since 3x_0 + 1 < 2^{j+2}).
  Corollary (band capacity + distinctness + the mod-3 lemma
  L325(b)): on a positive orbit with pairwise distinct values the
  number of entries-from-below into B_j over the whole orbit is
  U_j <= 2^{j-1}/3 + 4 -- density about 1/6 of block odds against
  block capacity about 1/3: up-entries carry at most half of a full
  block. (c) CROSSING CALCULUS: on a divergent orbit (distinct
  values, hence finitely many odd points below every threshold), for
  every j both crossing counts of 2^j are finite and #upward
  crossings = #downward crossings + 1 when the initial odd point is
  below 2^j (equal otherwise); an upward crossing never skips: from
  odd x < 2^j the next odd point is < (3x+1)/2 < (3 2^j + 1)/2
  < 2^{j+1}, so every upward crossing of 2^j lands in B_j and IS an
  entry-from-below (U_j = #excursions below 2^j, up to the initial
  position); descents CAN skip blocks. (d) LANDING PARITY RIGIDITY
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
tier: 0
depends_on:
  - L325
  - L329
created: 2026-07-23T23:30:00Z
updated: 2026-09-18T13:45:00Z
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
CONDITIONAL on a single exponent: any per-run dwell cap below
18/25 of capacity finishes it. The criterion is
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
(e) display as reviewed at c4f6a0b77 summed over all j while the
dwell cap is hypothesized only for j >= j_1; the display here sums
over j >= j_1 and carries the finitely many blocks j < j_1 as a finite
prefix, the form the proof proves (the repair the review's grade
required; see Standing). The first two repairs preserve the proved
content and nothing weakens; the third weakens an intermediate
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
the statement notes. Author-recorded (tier 0). An independent
refutation-charge whole-claim review of this claim is retained under
[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_c4f6a0b77/_index|evidence/verify/refutation_review_c4f6a0b77/]]:
at subject revision c4f6a0b77 (the statement field, `_proof.md`,
`evidence/_index.md` and `evidence/main.py`, with the statement fields of
L325, L329 and the proof-cited L327 and the four standing rows) the reviewer
(fresh-context session, Claude Fable 5.1; `report.md`) ran twelve attacks --
the bracket regrouped by block counts on every prefix, the bracket's
independence from distinct values, the up-entry lemma by landing-set
construction to j = 22, the corollary's integer bracketing, the block capacity
recounted, the crossing calculus by run detection on every odd seed below
20000 at every threshold, the mod-3 congruence for all v <= 64, the exponent
arithmetic in exact rationals and the (e) display's index range, the premise
use, the consumption ledger, the author evidence with seven planted controls,
and the checklist -- and returned **refutation-failed** with six findings,
none a disproof, the one of substance a precision defect in the statement's
(e) display, which summed over all j while the dwell cap is hypothesized only
for j >= j_1; the grader (separately spawned fresh-context session,
Claude Fable 5.1; `grade.md`) verified the extraction against the frozen
bytes, reran both evidence modes, the reviewer's checks and the planted
controls, re-derived the (b) corollary and the (c) crossing calculus, sized
the (e) gap exactly with its own third-route spot-check (`grader_check.py`),
graded the report **PASS**, and asserted tier 1 for L330 as frozen at
c4f6a0b77 with the (e) display read in the reviewed proof's form, conditional
on that display being repaired in place and disclosed. The repair is made at
this landing: the statement field differs from the reviewed text at c4f6a0b77
by exactly the (e) display repair (the hover mass of the blocks j >= j_1 is at
most sum_{j >= j_1} 6 2^{(7/25)(j+1)} 2^{beta j} 2^{-j} < infinity, the
finitely many blocks j < j_1 contribute finitely, so the total hover mass is
finite), and `_proof.md` differs from the reviewed text by exactly the
corrections the grade names -- the bottom band's count 2^{j-1} + 1 (Finding
2), the block's coprime-3 odd capacity derived inline with the L327(b)
citation dropped (Finding 4, the grade's condition 4), and the comparison
sentence's normalization (Finding 3); the reviewed mathematics is unchanged,
and `evidence/_index.md` and `evidence/main.py` are the reviewed bytes. Under
the frozen-statement rule (a repaired statement is a new frozen statement that
the record of the reviewed text does not warrant at any tier, as on L115's
first record) this card stays author-recorded until a fresh blind
refutation-charge review of the repaired statement is filed; the grade's
tier-1 assertion is recorded on the record page and is not adopted here, and
this card asserts no tier of its own. Findings 1 ((a)'s strict left inequality
when both sums are infinite), 3 in its statement half ((b)'s comparison
sentence's "of block odds" normalization, repaired in the proof only) and 5
((c)'s "<" where "<=" holds at v = 1) are statement wording defects left as
reviewed and stand as findings on the record page. The reviewer disclosed one
exposure: after every attack had run, a diff of the extraction's
`evidence/_index.md` against the frozen file showed the removed
`evidence/verify/` paragraph describing the earlier retained harness; the
grade ruled it immaterial by the content test (nothing in the report could
only have come from it, and neither the direction of any attack nor the
strength of the refutation charge followed it), and the record page states the
exposure and the ruling. L325 and L329 are consumed as the record reads them
(the mod-3 lemma in (b) and (d); the hover count cap in (e)) and read tier 1
with no stale mark in the live ledger at this landing; L327 is not consumed.
The earlier fresh-context harness retained under
[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/_index|evidence/verify/]]
(`main.py`) is a leg without a report and confers no tier; the standing rests
on the proof, the evidence, and the filed record.

## Roadmap

- [ ] Tier 1: a fresh blind refutation-charge review of the statement
  as it now stands (the (e) display in the proof's form), under the
  verification contract, with its report (subject revision, paths,
  scope, verdict, independence section, parts (a)-(e)) and a distinct
  grader's grade retained under `evidence/verify/`. The graded review
  at c4f6a0b77 under `evidence/verify/refutation_review_c4f6a0b77/`
  (verdict refutation-failed; grade PASS, tier 1 conditional on the
  repair made at that filing) covers the reviewed text, not the
  repaired statement; the retained reviewer harness under
  `evidence/verify/` is a leg, not a report.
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
