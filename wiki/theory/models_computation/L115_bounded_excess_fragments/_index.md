---
name: theory/models_computation/L115_bounded_excess_fragments
desc: |
  L115 (bounded-excess fragments): the height-E truncations of the
  survival cocycle, with exact shed/escape ledgers. Per-E all-k
  window rate brackets (m = 3, L = 512; m = 5, L = 256); a corrected
  anti-coverage theorem for the certified set E in {2,4,5,6} along a
  dyadic subsequence (J1 = 18409), uniform-in-E form blocked for
  this window mechanism by the crossing E0 = 12; balanced-ray and
  all-ones witnesses. b-blind coefficient layer. Proved; map:
  shortcut T.
tags: []
sources: []
id: L115
statement: |
  Fix m in {3, 5} under the shortcut map T(n) = n/2 for even n,
  (m n + b)/2 for odd n; every object below is b-blind (part v).
  Objects from the survival cocycle
  ([[theory/models_computation/L47_survival_sturmian_cocycle/_index|L47]]):
  nu_m(j) = least a with m^a > 2^j; driving word s_j = 1 iff
  nu_m(j) = nu_m(j-1) + 1 (level j is a jump); excess of a parity
  word w_1..w_j is e_j = a_j - nu_m(j) with a_j = #{i <= j :
  w_i = 1}; N_m(k) = number of length-k never-dip words (e_i >= 0
  for all i). For a height E >= 0, the E-fragment truncation acts on
  vectors indexed by excess 0..E from the base g_1 = [1] at excess 0:
  at non-jump levels g'(e) = g(e) + g(e-1) with the flow from e = E
  to E+1 dropped (escape mass Esc_E); at jump levels g'(e) = g(e) +
  g(e+1) with the down-child of e = 0 dropped (shed mass Shed_E).
  S_E(k) is the total mass at level k. THEOREM.
  (i) Encoding, ledger, nesting: S_E(k) equals the number of parity
  words w_1..w_k with 0 <= e_i <= E for every i <= k and (by the
  local Terras bijection, one residue class mod 2^k per word,
  instance-verified) the number of residue classes mod 2^k with that
  excess history; exact per-level ledger S_E(j) = 2 S_E(j-1) -
  Shed_E(j) - Esc_E(j) with Shed_E(j) = 0 at non-jump and
  Esc_E(j) = 0 at jump levels; S_E(k) is nondecreasing in k and in
  E; S_E(k) <= N_m(k) with equality whenever E >= k - nu_m(k).
  (ii) Per-E all-k window rate theorems: with B the L+1 interval
  blocks of [[theory/models_computation/L497_m3_survival_growth_floor/_index|L497]](i)
  (an exact superset of all length-L windows of the driving word),
  W_E(w) the truncated window product of a block w, mincol_E and
  maxcol_E the min/max column sums over w in B and e in 0..E: for
  every k >= 1 and rational num/den > 1, mincol_E den^L > num^L
  implies S_E(k) >= (num/den)^(k-L), and, for 1 < num/den <= 2,
  maxcol_E den^L < num^L implies S_E(k) <= (2 den/num)^L (num/den)^k.
  Certified instances
  (m = 3, L = 512; recorded passing certificates from the evidence's
  threshold ladder):
  E = 2, 4, 5, 6, 7, 8, 12, 16, 24, 32, 48 with lower 5/3, 9/5,
  28/15, 15/8, 15/8, 17/9, 19/10, 19/10, 19/10, 19/10, 19/10 and
  upper 7/4, 28/15, 17/9, 243/128, 39/20, 39/20, 39/20, 39/20,
  63/32, 63/32, 255/128. m = 5 (L = 256): lower 7/4, 15/8, 19/10,
  19/10, 19/10 and upper 9/5, 39/20, 63/32, 255/128, 2/1 at
  E = 2, 4, 8, 16, 32 (the E = 32 upper is vacuous: no rung of the
  threshold ladder below 2 passes at L = 256).
  (iii) Anti-coverage along a dyadic subsequence (m = 3 only; conditional
  on the two inputs named below): write
  c = (10/19)^512, u = 19/20, vhat = 483/500. Inputs:
  [[theory/models_computation/L497_m3_survival_growth_floor/_index|L497]]
  gives N_3(k) >= (19/10)^(k-512);
  [[theory/models_computation/L498_m3_survival_upper_bound/_index|L498]]
  gives N_3(k)^65 <= R^k with R < (1932/1000)^65, so
  N_3(k)/2^k <= vhat^k. The predicate P(J): c u^J >= 2 vhat^(2J)
  (integer form 19^J 10^512 500^(2J) >= 2 * 20^J 19^512 483^(2J))
  is monotone in J and holds exactly for J >= J1 = 18409. For every
  J >= J1 there is a jump level j in (J, 2J] with g_(j-1)(0), the excess-0
  entry of the untruncated cocycle's vector at level j - 1, satisfying
  g_(j-1)(0)/2^j >=
  (c/2) u^J / J, and for every E in the certified set {2, 4, 5, 6}
  (upper certificate num/den < 19/10) the fragment share satisfies
  Shed_E(j)/g_(j-1)(0) <= (2 den/num)^512 (19/10)^512 J
  (10 num/(19 den))^J -> 0 exponentially: along an explicit infinite
  subsequence of jump levels, every certified-set fragment covers a
  vanishing share of first-dips. Uniformity failure, witnessed: at
  E0 = 12 the lower certificate already gives S_12(k) >=
  (19/10)^(k-512) — the full family's certified lower rate — so no
  upper certificate at any L can place S_12 strictly below 19/10,
  and this window mechanism cannot extend the certified set to
  E >= 12 against the current full-family constant. The
  uniform-in-E anti-coverage statement (anti-coverage for every
  E >= 0, with E-dependent constants; a bound with E-independent
  constants fails by part (i)) is OPEN (blocked for this
  mechanism, not refuted; a certified full-family lower rate
  strictly above sup_E of the fragment rates would reopen it).
  No anti-coverage is asserted for E in {7,...,11}. No
  anti-coverage claim is made for m = 5.
  (iv) Witnesses: the balanced ray w_1 = 1, w_j = s_j (j >= 2) has
  excess exactly 0 at every level, never dips, and lies in the
  E-fragment for every E >= 0, realized at each level k by exactly
  one residue class mod 2^k in each of the four rigs (m, b) — so
  "every class in the fragment dips" is false already at E = 0. The
  all-ones word has excess j - nu_m(j) -> infinity (from
  3^12 > 2^19 resp. 5^7 > 2^16): it exits every fragment and never
  dips — fragment coverage of survivors fails absolutely.
  (v) b-blindness: b enters no defining object; every statement
  holds verbatim for b = -1 (semantically re-verified from raw
  orbits at k <= 14 for (3,+1), (3,-1) and k <= 12 for (5,+1),
  (5,-1)). All parts are coefficient-layer structure facts about
  the survival DP, not convergence mechanisms. [map: shortcut T;
  cousin rigs b-blind with semantic re-verification as stated]
status: proved
tier: 0
depends_on:
  - L47
  - L497
  - L498
created: 2026-07-23T19:40:00Z
updated: 2026-10-07T22:41:37Z
---

# theory/models_computation/L115_bounded_excess_fragments

[[theory/models_computation/_index|..]]

[[theory/models_computation/L115_bounded_excess_fragments/_proof|_proof]]: Proof of L115 (bounded-excess fragments): the excess move table
and truncation exactness, the ledger as conservation of doubling,
the gate argument, window column-sum bracketing and the two-sided
chaining, the telescoped death ledger with the exact integer
crossing J1 = 18409 and per-E share collapse, the E0 = 12
crossing logic, and the witness inductions.

[[theory/models_computation/L115_bounded_excess_fragments/evidence/_index|evidence/]]: Machine evidence for L115: the ceiling-E truncation rebuilt from
claim-local code and cross-checked by brute-force word enumeration
and raw-orbit recounts in all four rigs, the ledger and gate
laws with the binding threshold, the window certificates
re-derived with threshold extremality (certified set {2,4,5,6},
crossing E0 = 12), the anti-coverage integer crossing at
J1 = 18409, the k = 40 death ledger, both witnesses with
2-adic realizations, and mutation probes. Quick ~0.2 s, full ~3 s.

***

**Significance.** The fragment family is the rate-side answer to
"how much of the survival DP does a bounded window of excess see?"
Each height E carries a genuine two-sided growth bracket certified
by one integer inequality per side, and the brackets separate
sharply from the full family below the crossing: for E in
{2, 4, 5, 6} the fragment's share of first-dips collapses along an
explicit dyadic subsequence of jump levels. The crossing E0 = 12 is
the honest boundary of the mechanism — the E = 12 fragment already
certifies the full family's lower rate 19/10, so no window
certificate at any L can separate it, and the uniform-in-E form is
exactly as open as the sup_E question (doors). The witnesses pin
the shape of what is provable: rate statements are the strongest
true uniform form over fragments (the balanced ray kills uniform
dip claims at E = 0 already), and no fixed fragment sees the
survivor spine (the all-ones word exits them all).

**Conventions.** The excess ceiling E is a coefficient-layer
parameter of the survival cocycle
([[theory/models_computation/L47_survival_sturmian_cocycle/_index|L47]]
objects; survivor-word counts N_m(k) as in
[[theory/models_computation/L497_m3_survival_growth_floor/_index|L497]]):
e_j = a_j - nu_m(j) on abstract LSB-first parity words. It is NOT
the carry bound C of the carry-bounded language W^(C)
([[theory/models_computation/L114_carry_language_nonregular/_index|L114]],
[[theory/models_computation/L128_carry_bounded_atoms/_index|L128]]), which
bounds the normalized additive accumulator max_i ceil(|rho_i|/2^i)
of the extension state. The two layers are distinct and no
identification is claimed; the correspondence is an open interface
question (doors). Ledger-base convention: the cocycle starts at
g_1 = [1] (the surviving word "1" at level 1), and the level-1
death (the word "0") is carried as the separate 1/2 term of the
death ledger, so Shed_E(1) = 0 by convention; the prose reading of
Shed_E(j) as "length-j words with fragment-confined excess through
j-1 that dip at j" is exact for j >= 2. The anti-coverage argument
uses only jump levels j > J1, where the convention is invisible.

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the survival-spectra lane this claim stratifies: the
bounded-excess windows into the cocycle, and their honest boundary
against the full family's rates]].

**How to verify.** `python3 evidence/main.py --quick` (0.2 s
measured) or `python3 evidence/main.py` (full, 3.2 s measured
niced under concurrent load). Quick mode: fragment tables S/Shed/Esc rebuilt
by an independent state DP and cross-checked by brute-force word
enumeration at k <= 12, ledger and gate laws on every row, the
anti-coverage integer chain (P(J1) holds, P(J1 - 1) fails, share
constants, certified-set membership), both witnesses with their
2-adic realizations at k <= 12, and mutation probes. Full mode
adds: semantic raw-orbit recounts in all four rigs (k <= 14 for
m = 3, k <= 12 for m = 5), the L = 512 / L = 256 window column-sum
recomputes at every threshold-claiming height with threshold
extremality (the recorded rationals are the extreme passing ones),
k <= 40 table extension, and the k = 40 full death ledger.

**Standing.** As of 2026-09-18T00:26:09Z the statement's clause (ii) was
**refuted-as-stated** on its upper implication over num/den > 2 by an
independent fresh-context refutation-charge review (reviewer:
fresh-context session, Claude Fable 5.1), graded **PASS** with no tier
asserted by a separately spawned fresh-context grader (Claude
Fable 5.1); the record is retained under
[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]].
That reviewer disclosed that printing the card displayed its then Significance,
How-to-verify, Standing and Roadmap prose beyond the statement and convention
block, the Standing paragraph then describing an earlier unretained pass; the
grader found no independence breach — the prose "is committed subject material
(the card is the claim, and 'verifier quotations are claims' makes that prose an
audit surface), not private advocacy under the exclusion list. The reviewer
disclosed the exposure and did not use that prose in any attack"; the one
overlap, a factor-scan route the described pass also used, was weighed ("Factor
scanning is the natural structurally distinct route for a Sturmian block family,
the reviewer ran its own computation, and nothing else in the report (no
L = 1024 probe, no k = 1500/j = 200000 horizons) tracks that prose"); "Nothing
in the report could only have come from excluded material" — and the record's
filing page states the ruling.
The exact witness is m = 3, L = 512, E = 2, num/den = 3, k = 1: the
hypothesis maxcol_2 den^512 < num^512 holds (every column sum of a
512-step product is at most 2^512), while S_2(1) = 1 > 3 (2/3)^512;
the proof's chaining step silently needed 2 den/num >= 1. The clause
is repaired here to quantify the upper implication over
1 < num/den <= 2, which every certified cell satisfies (the vacuous
m = 5, E = 32 cell sits at exactly 2), and the proof's chaining step
states that hypothesis; clause (v)'s re-verification horizons now
read what the evidence runs (k <= 14 for m = 3, k <= 12 for m = 5).
Every other clause and every certified cell survived the review:
(i) in full; (ii) for 1 < num/den <= 2 with all sixteen cells; (iii)
as an argument from its two inputs, the crossing J1 = 18409 and the
E0 = 12 incompatibility confirmed; (iv) and (v) in full. The repaired
statement is a new frozen statement that the record does not warrant
at any tier: it is author-recorded (tier 0), and the fresh
refutation-charge review it called for is the second record, next.

The repaired statement was reviewed afresh as of 2026-09-18T02:48:12Z by a
second independent fresh-context refutation-charge review (reviewer:
fresh-context session, Claude Fable 5.1), verdict **refutation-failed**: every
clause survived, with six findings, none a counterexample or an unsupported
load-bearing step; the record is retained under
[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_2/_index|evidence/verify/refutation_review_2/]].
That reviewer disclosed that the card was read as one file, so its then Standing
and Roadmap prose (card lines 181-297 as of 2026-09-18T02:48:12Z, carrying the
first review's verdict and witness and the account of an earlier unretained
pass) entered context although the assignment excluded it, as did the
one-sentence `verify/` link line of `evidence/_index.md`; the record's grader
ruled the exposure "**non-contaminating**" — "the prior-cycle content it carries
(the clause (ii) witness num/den = 3, k = 1) was, by the report's account,
already in the assignment, which is the explicit prior-cycle exception";
"nothing in the report could only have come from that prose"; "the report's
outcome runs against the author's interest on standing ((e) failed, five defects
filed), showing no steering toward agreement" — while recording that "A later
grader who reads the exclusion more strictly would need a fresh reviewer"; the
record's filing page states the ruling. The separately spawned fresh-context
grader (Claude Fable 5.1) graded it **WITHHELD** on contract part (e) alone,
because the premises the proof consumes — L47, L497 and L498 — read tier 0, and
required three statement-surface repairs before any tier (Findings 1 to 3), made
on 2026-09-18: clause (ii)'s parenthetical now names the evidence's threshold
ladder, clause (iii) defines g_(j-1)(0) as the excess-0 entry of the
untruncated cocycle's vector at level j - 1, and L47 joins `depends_on`.
Clause (iii) also now opens as explicitly conditional on its two inputs, the
presentation Finding 4 asked for. The grade asserts no tier. Tier 1 needed
L47, L497 and L498 at tier 1 and a fresh review of the statement as it now
stands; that review is the third record, next.

The statement as it now stands was reviewed as of 2026-09-18T04:19:12Z by a
third independent fresh-context refutation-charge review (reviewer:
fresh-context session, Claude Fable 5.1), verdict **refutation-failed**: every
clause survived nine attacks structurally disjoint from the first two cycles —
the block family derived from the two-sided mechanical word, all sixteen
certificate cells by explicit matrix products with ladder extremality, the
class-level semantics recounted from raw orbits to k = 22 (m = 3) and k = 20
(m = 5), the crossing J1 = 18409 and the E0 = 12 incompatibility as an all-k
contradiction, the (iii) existence clause instantiated exactly at J = J1 from
the cocycle to level 36,818, both (ii) conclusions on the actual word to
k = 6000, and eight planted controls — with seven findings, none a
counterexample or an unsupported load-bearing step; the record is retained
under
[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_3/_index|evidence/verify/refutation_review_3/]].
The separately spawned fresh-context grader (Claude Fable 5.1) graded it
**PASS**, the tier-1 acceptance, asserting tier 1 for L115 as of
2026-09-18T04:19:12Z effective only once L47, L497 and L498 stand at tier at
least 1 with no stale mark in the live ledger, each promoted before L115. That
condition was met on 2026-09-18, when the graded records of L47, L48, L498
and L497 were filed and their tiers moved in that order before this card's: L115
stood at tier 1 from then until 2026-10-07, fifth in the order L47, L48, L498,
L497, L115, citing the grade and the report. The reviewer
disclosed, and the grader ruled immaterial to independence, that the
commissioning extraction carried the card body's Area frame, How to verify,
Standing, Roadmap and Research paragraphs beyond the statement field and the
Conventions paragraph — a defect in the commissioning extraction, since repaired
(the extraction now ends at the Conventions paragraph). Four findings do not
affect the verdict and are not acted on here: the frozen evidence has no leg
comparing clause (ii)'s conclusions with S_E(k), which the review's own leg
supplies to k = 6000 (Finding 1); clause (iii)'s sentence "Nothing is asserted
for E in {7,...,11}" is literally contradicted by clause (ii)'s E = 7 and E = 8
cells and means that no anti-coverage is asserted there (Finding 2); the proof's
m = 5 paragraph asserts positive limiting survivor mass without proof, in
support of a non-claim (Finding 3); the symbol R in clause (iii) is L498's
constant 65^65/(24^24 41^41) and is not defined inside the statement field
(Finding 4); three further notes are informational. The acceptance covered the
statement field, the Conventions paragraph, [_proof.md](_proof.md),
`evidence/_index.md`, `evidence/main.py` and `evidence/util/fragments.py`
exactly as they stood on 2026-09-18T04:19:12Z. On 2026-10-07 the statement's
clause (iii) scope sentence was corrected from "Nothing is asserted for E in
{7,...,11}" to "No anti-coverage is asserted for E in {7,...,11}", the wording
Finding 2 of the third review's report suggests. That is a change to the
`statement:` field, so the corrected statement is a new frozen subject: this
record warrants the statement as it stood before 2026-10-07 and none of its
later text. Reassessed on 2026-10-07 under `docs/verification.md` "Grading and
claim standing", as the fourth record's grade asks, this record's acceptance
also does not extend to clause (ii)'s parenthetical "L = 256 is too short to
separate from 2", which stood verbatim in the text it accepted. Its report read
that clause at the threshold ladder's resolution ("maxcol·256^256 ≥ 511^256, so
2/1 passes and 511/256 fails — 'vacuous: too short to separate from 2' is
exact"), the neighboring-quantity check that the audit checklist's pattern
"Extremal claims are audited in the claim's own units" rules out, and the fourth
record's exact witness, below, refutes the clause in that text too. Its findings
on the theorems of parts (i) to (v) are unaffected.

As of 2026-10-07 L115 is author-recorded (tier 0), because the fourth review's
governing grade asserts no tier and no record warrants the statement as it now
stands. The statement as frozen on 2026-10-07 (the `statement:` field with its
in-statement convention and [_proof.md](_proof.md), with `evidence/main.py`,
`evidence/util/fragments.py` and the statement fields and standing rows of L47,
L497 and L498) was reviewed by a fourth independent fresh-context
refutation-charge review (reviewer: fresh-context session, Opus 5.5), verdict
**refutation-failed** with five findings, F1 to F5; the record is retained under
[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_4/_index|evidence/verify/refutation_review_4/]].
The reviewer wrote the report inside the blind cycle and returned it as text;
the commissioner filed it verbatim on 2026-10-07 at 20:31 UTC, after a first grade
by a separately spawned fresh-context grader (Claude Opus 5.5) had recorded
**VOID** for the then-absent report (`grade.md`, which stays filed as its own
judgment). The governing grade is
[grade_2.md](evidence/verify/refutation_review_4/grade_2.md), by a second
separately spawned fresh-context grader (Claude Opus 5.5): **PASS** on the
report contract, the late verbatim filing ruled to meet it, and the verdict as
graded **refuted-as-stated**, scoped to one clause; the reviewer's
refutation-failed is not accepted, and no tier is asserted. The defect is clause
(ii)'s parenthetical as frozen, "the E = 32 upper is vacuous: L = 256 is too
short to separate from 2", which is false in the claim's own units. The exact
witness is m = 5, L = 256, E = 32: maxcol_32 · 1000^256 < 1999^256, so part
(ii)'s own upper theorem gives S_32(k) <= (2000/1999)^256 (1999/1000)^k for
every k >= 1, a window certificate at L = 256 with rate strictly below 2
(`r4_vacuity.py`, `grader_2_check.py`); only the threshold ladder's next rung,
511/256, fails. Every theorem of parts (i) to (v) survives, as do every
recorded certificate, the certified set {2, 4, 5, 6}, the crossing E0 = 12,
J1 = 18409, the share bound and both witnesses; no proof step uses the false
sentence. On 2026-10-07 the clause was repaired as the grade states, to "the
E = 32 upper is vacuous: no rung of the threshold ladder below 2 passes at
L = 256", and the same repair defines part (iii)'s uniform-in-E anti-coverage
statement as anti-coverage for every E >= 0 with E-dependent constants, a bound
with E-independent constants failing by part (i) (Finding F1: the share is
exactly 1 at every jump level j <= 400 for E = (j-1) - nu_m(j-1), which the
grade rules not a refutation under the statement's own context but requires
defined in any repair). The repaired statement is a new frozen subject that
holds no tier: it stays author-recorded until a fresh blind refutation-charge
review of it and a fresh grade. The reviewer disclosed four exposures, all ruled
immaterial by the grade's content test; the one in which excluded text reached
the reviewer is L115's own `wiki/standing.md` row (proved, tier 1), printed
beside the premise rows, ruled immaterial because it "is the card's tier, which
is outside the subject. It has no mathematical content. Nothing in the report
follows it". The report read L47, L497 and L498 each proved, tier 1, with no
stale mark at 2026-10-07T19:58Z, and the grade read the same. Later on
2026-10-07 the m = 5 paragraph of [_proof.md](_proof.md) was corrected to stop
asserting that lim N_5(k)/2^k is positive, which is unproved (the third
review's Finding 3); that paragraph supports a non-claim, and no theorem
changes.

Proved (see [_proof.md](_proof.md)): the truncation
implements exactly the allowed excess moves, the ledger is
conservation of doubling, the window brackets chain from block
column sums over the L497 superset, the anti-coverage chain
telescopes the death ledger against the L497 floor and
[[theory/models_computation/L498_m3_survival_upper_bound/_index|the L498
decay bound that supplies the vhat^k input of part (iii)]] with
an exact integer crossing at J1 = 18409, and the witnesses are
two-line inductions. The certified set {2, 4, 5, 6} and the
crossing E0 = 12 are finite explicit data; the zone E in {7,...,11}
is undecided at the shipped window lengths (neither certificate
reaches 19/10 at L = 512 — larger L may move this boundary), and
sup_E of the fragment rates versus the full-family rate is open
(doors). An earlier sketch of a uniform-in-E anti-coverage via
polynomially-decaying jump terms was wrong (death terms decay
exponentially); part (iii) is the corrected form, and the
uniformity failure at the crossing is a witnessed mathematical
fact, not a write-up compromise. Anti-coverage does not bound the
fragment share at every jump level (only along the constructed
subsequence) and does not cover E >= 7. For m = 5 the inputs
supply no lower bound on late death terms, so no anti-coverage
statement is claimed; that the survivor mass N_5(k)/2^k stays
positive in the limit is not proved here (numerically it is
0.176026... at k = 1000, 2000 and 3000, per the third review's
Finding 3).
Part (iii) is conditional on its two rate inputs at the standings on
their own cards: L497's floor and L498's decay bound both read tier 1
in the live ledger, each on its own graded record (before those
records were filed on 2026-09-18, L498 read tier 0 when the first
review read it as of 2026-09-18T00:26:09Z — its Finding 2, a tier-0 load-bearing citation for
(iii); L497 read tier 1 then and was lowered on 2026-09-18T01:58:31Z;
the second review of 2026-09-18T02:48:12Z and the third as of
2026-09-18T04:19:12Z read both, and L47, at tier 0), and part (ii)'s
block superset is L497(i). Tier 0 as of 2026-10-07, as the Standing
paragraphs above say. An independent fresh-context verification pass
(exact arithmetic throughout) is described here as having reproduced the
fragment ladder from the statement text alone with the exact ledger
identity at every level to k = 1500 for eight E values at both
multipliers, rebuilt the block family by an independent factor-scan
construction (513 and 257 blocks exactly), re-derived all sixteen quoted
rate certificate cells as single integer inequalities, verified the
anti-coverage chain's endpoints P(18409)/P(18408) and the k = 40
death ledger directly, confirmed both witness families (the
balanced ray to j = 200,000, realized by exactly one residue class
mod 2^k in all four rigs), checked b-blindness at the horizons the
statement then stated, and probed the undecided zone at window lengths
beyond the shipped L = 512: at L = 1024 the E = 8 LOWER certificate
passes the 19/10 frontier exactly, so by the certified-set nesting
the window mechanism can never place any E >= 8 below 19/10 — the
genuinely undecided zone is exactly E = 7, whose exact bracket
still straddles 19/10 at L = 1024. That probe strengthens and never
contradicts the statement: nothing here asserts anti-coverage for
E in {7,...,11},
and the uniformity failure at E0 = 12 stands. No report, grade or
verification record of that pass is retained in this repository, so
it warrants no tier and carries no standing; the four records under
`evidence/verify/` are the reviews above, the first, second and fourth
asserting no tier and the third the acceptance of the statement as it
stood before 2026-10-07. No Lean
declaration is planned for this claim; kernel status: none.

## Roadmap

- [x] Proved with the corrected anti-coverage form (iii) and the
  witnessed uniformity failure at E0 = 12.
- [ ] Tier 1 for the statement as repaired on 2026-10-07: needs a fresh
  blind refutation-charge review of the repaired statement and a fresh
  grade. The fourth record, `evidence/verify/refutation_review_4/`, graded
  the statement as frozen on 2026-10-07 refuted-as-stated on clause (ii)'s
  E = 32 vacuity sentence, which the repair replaces, and asserts no tier.
  The third record, `evidence/verify/refutation_review_3/`, was the tier-1
  acceptance of the statement as it stood before 2026-10-07 — the
  fresh-context reviewer's report with its restatement, nine attacks and
  verdict refutation-failed, the reviewer's eight legs and eight planted
  controls with recorded outputs, and the grade PASS by a grader distinct
  from author and reviewer, whose acceptance took effect once every premise
  the proof consumes (the block superset L497(i), the rate inputs L497(iii)
  and L498(b), the Terras bridge L47(iii)) stood at tier 1 without a stale
  mark, in the order L47, L48, L498, L497, L115; it does not extend to the
  vacuity sentence, which stood verbatim in that text. The first two
  records assert no tier: the first reviewed the pre-repair
  statement, the second the statement as of 2026-09-18T02:48:12Z before the
  surface repairs; the earlier pass this card describes (exact arithmetic,
  ledger identity to k = 1500, all sixteen certificate cells re-derived) left
  none.
- [x] Evidence green in quick and full modes: truncation recounts in
  all four rigs, window certificates with threshold extremality, the
  J1 = 18409 integer crossing, both witnesses, mutation probes.
- [x] Refutation program walled at
  [[research/models_computation/bounded_excess_fragments_l115/doors/refute_the_fragments/_index|refute_the_fragments]]
  (every prong a re-derivation; the one delta is the recorded j = 1 ledger-base
  convention; the program missed the clause (ii) defect over num/den > 2
  refuted on 2026-09-18, since repaired).
- [ ] sup_E of the fragment rates versus the full-family rate, and the
  uniform-in-E anti-coverage form blocked at the crossing:
  [[research/models_computation/bounded_excess_fragments_l115/doors/sup_e_uniform_anti_coverage/_index|sup_e_uniform_anti_coverage]]
  (an unretained probe at L = 1024, carrying no standing, leaves E = 7 the only
  genuinely undecided value).
- [ ] The excess-vs-carry correspondence (ceiling E versus carry bound C of
  W^(C)) — distinct layers, no identification claimed:
  [[research/models_computation/bounded_excess_fragments_l115/doors/excess_vs_carry_interface/_index|excess_vs_carry_interface]].
- [ ] No anti-coverage statement for m = 5 (the inputs give no lower
  bound on late death terms) and none for E in {7,...,11}.
- [ ] Kernel: no Lean declaration exists for this claim, and the
  blocker is the dependency chain plus scale — every object is
  defined over L47's cocycle, part (iii)'s rate inputs are L497 and
  L498's theorems, none in the kernel, and the window-certificate
  legs are executed computations over the 513-block family at
  L = 512 whose kernel replay needs a verified-reflection layer.
  The self-contained small pieces (the J1 = 18409 integer crossing,
  the witness inductions) are not separable from those inputs in
  any faithful rendering of the statement.

**Next:**

1. Push
   [[research/models_computation/bounded_excess_fragments_l115/doors/sup_e_uniform_anti_coverage/_index|sup_e_uniform_anti_coverage]]:
   decide E = 7 (its exact bracket still straddles 19/10 at L = 1024 in the
   unretained probe, which carries no standing), and
   pursue the reopening input the door names — a stronger certified full-family
   lower constant.
2. Work the interface question at
   [[research/models_computation/bounded_excess_fragments_l115/doors/excess_vs_carry_interface/_index|excess_vs_carry_interface]]:
   relate the excess ceiling to the carry bound of the bounded-carry hierarchy.

## Research

Approaches and exploratory work concerning L115 are collected in
[[research/models_computation/bounded_excess_fragments_l115/_index|its research collection]].
