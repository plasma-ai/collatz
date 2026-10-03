---
name: theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_2/grade
title: Grade of the L330 refutation-charge whole-claim review as of 2026-09-18T14:25:53Z
desc: |
  Grade of the L330 refutation-charge review as of 2026-09-18T14:25:53Z by
  a separately spawned fresh-context session (Claude Fable 5.1): contract
  and independence checks, the disclosed exposure ruled immaterial, reruns
  of the author evidence and the reviewer's legs and planted controls,
  third-route re-derivations of clauses (a) to (e); grade PASS, the tier-1
  acceptance of L330 as frozen, with five filing conditions.
tags: []
sources: []
created: 2026-09-18T21:00:00Z
updated: 2026-09-18T21:00:00Z
---

# Grade of the L330 refutation-charge whole-claim review as of 2026-09-18T14:25:53Z

***

Grader: separately spawned fresh-context session, Claude Fable 5.1. Distinct
from the author and from the reviewer; given only this assignment, the
reviewer's report, the frozen subject, the extraction and the two law pages.

- **Report graded:** `report.md` in this folder
  (`evidence/verify/refutation_review_2/`; reviewer: fresh-context
  session, Claude Fable 5.1; verdict **refutation-failed**, seven findings,
  none load-bearing).
- **Subject:** the paths below as of 2026-09-18T14:25:53Z (read in a
  read-only worktree of the repository as it stood on that date). Paths under
  `collatz/theory/g2_divergence/div/L330_entry_crossing_run_ledger/`: the
  `statement:` field of `_index.md`, `_proof.md`, `evidence/_index.md` and
  `evidence/main.py`; premise statement fields of L325 and L329 (and L343,
  supplied for non-consumption only); `collatz/standing.md` rows for L325 and
  L329.
- **Grader's checks:** `grader_check.py` in this folder
  (exit 0, ten legs, ~4 s); reruns listed under (3).

## (1) Contract

Every required part is present and identifiable:

- Subject block: reviewer role and independence facts, frozen commit (short and
  full), repository-relative paths for every extraction file, exact claim scope
  and convention (map, Syracuse form, blocks, runs, the trailing `[map: ...]`
  bracket), reviewer code location with rerun lines, author-evidence rerun
  line with exit codes and check counts.
- Independence section: separation from authorship, allowed and read material,
  frozen-subject check (commit resolves; `_proof.md` and `main.py` byte-identical
  to the commit), one disclosed exposure (ruled below).
- (a) Restatement in the reviewer's words, all five clauses, quantifiers and
  scope conditions kept (distinct values for (b)'s corollary, divergent for
  (c) and (e), the (e) antecedent as a hypothesis, B_0/B_1 handling).
- Attacks: fourteen, named with outcomes.
- (b) Checklist: every canonical failure mode (seven) and every named pattern
  (twelve) carries an explicit verdict; the Collatz-specific 2-adic conjugacy
  mode is marked inapplicable; the two neighboring disciplines are addressed.
  "Verifier quotations" is correctly deferred to the grader, whose check is
  under (3) below.
- (c) Weakest steps: three, re-derived.
- (d) Strongest attack: the (a) strictness on infinite totals, with why it
  does not refute the mathematics.
- (e) Dependencies: L325 and L329 read from the frozen rows (tier 1, no stale
  mark), consumed clauses named, non-consumption of L343 verified, the
  conditional antecedent of (e) recorded as assumed not certified.
- Findings: seven, numbered, each with severity, load-bearing status,
  witness and repair.
- Verdict: refutation-failed, written in full.
- Limitations: present.
- Independence facts: present in the subject block and the Independence
  section.

Contract met.

## (2) Independence

- **Read set.** The eight extraction files, the two law pages, and four
  `tools/` files (the harness `Checker`, `evidence_parser`, `syr_step`,
  `t_step`, `v2`). The `tools/` reading is the shared package `main.py`
  imports: a required input of the evidence, not excluded material (no
  narrative, no review content). The card `_index.md`, `evidence/verify/`,
  every other card and research page, and the live ledger were not read. No
  tree search, no delegation, no messages.
- **Extraction fidelity (checked by me).** The extraction's `statement.md`
  equals the `statement:` field of the card as of 2026-09-18T14:25:53Z
  character for character (parsed from `git show`). `_proof.md` and
  `evidence/main.py` are byte-identical to the commit. `evidence/_index.md`
  differs from the commit by exactly the eight-line `verify/` paragraph the
  law requires cut. The premise files carry the statement fields of L325,
  L329 and L343; the standing rows match `collatz/standing.md` as of
  2026-09-18T14:25:53Z. No assignment defect: `depends_on` is `[L325,
  L329]`, both supplied; L343 is the only other row the proof names and it
  is named as not consumed.
- **Exposure ruling (materiality by the content test).** The reviewer's
  byte-comparison `diff` of `evidence/_index.md` printed the cut paragraph:
  the existence of an earlier harness leg without a report and of a graded
  refutation-charge review as of 2026-09-18T12:20:51Z with its verdict word,
  grade word, a tier remark conditional on the (e) display repair, and "the
  repaired statement stays author-recorded". Test 1: nothing in the report
  could only have come from those lines. The paragraph names no attack, no
  finding and no mathematical content; each of the report's seven findings is
  tied to a retained attack script (`legs.py`, `planted.py`,
  `probe_bracket.py`) that I ran, and the report mentions that earlier review
  only inside the disclosure. Test 2: neither the direction of any attack nor
  the strength of the refutation charge followed the exposure. The attack set
  is broad (closed forms to j = 400, synthetic divergent-shape sequences, an
  exact band maximum, eight planted or probe mutants) and produced a literal
  display falsity (Finding 1) and six further findings; the reviewer states
  the diff was the last repository command, and the work-file timestamps
  (attack scripts 14:04 to 14:06, report 14:11) are consistent with that
  order. **Ruling: immaterial.** The record's index page and the card's
  Standing paragraph must state the exposure and this ruling.

Independence facts met.

## (3) Mathematical core (not taken on trust)

**Reruns.** Author evidence from the extraction with
`PYTHONPATH=<worktree>`: `--quick` and full both exit 0, `ALL CHECKS PASS (9
checks)`, full mode labels the up-entry sweep `j = 2..12`. The committed copy
as of 2026-09-18T14:25:53Z gives the same result. Reviewer's `legs.py`: 18
legs, exit 0. Reviewer's `planted.py`: the six planted falsehoods each exit 1
with the named leg failing; the two probes (`bracket_left_3_4`,
`excursion_line_removed`) exit 0 as the report says. `probe_bracket.py`:
minimum S/M over odd seeds below 2^16 is 0.85664 at seed 57, and a single
top-of-block point has S/M -> 1/2, as reported.

**Re-derivations (own route, `grader_check.py`).**

1. *(b) corollary, the most load-bearing count.* An entry-from-below is
   x_1 = (3x_0+1)/2 with odd x_0 <= 2^j - 1, so 2^j <= x_1 <= 3 2^{j-1} - 1:
   an odd integer in the band [2^j, 3 2^{j-1}] of N = 2^{j-1} + 1 integers.
   With pairwise distinct values, distinct entries are distinct integers. By
   inclusion-exclusion (odd count minus odd-multiple-of-3 count, closed form,
   brute-force cross-checked for j <= 14) the band's odd coprime-to-3 count
   is <= N/3 + 5/3 = 2^{j-1}/3 + 2 <= (2^j+1)/6 + 2 (the proof's
   intermediate), and adding the at-most-one multiple of 3 (L325(b)) gives
   <= 2^{j-1}/3 + 19/6 <= 2^{j-1}/3 + 4, for j = 2..64. The forced v = 1
   (3(2^j-1)+1 < 2^{j+2}) and the bottom-band landing
   (2(3 2^{j-1}-1) < 3 2^j + 1) hold symbolically. The reviewer's Finding 5
   (the supply is in fact the residue-5-mod-6 members, about 2^{j-1}/6, so
   the +1 is never needed) is confirmed; it only loosens a valid bound.
2. *(e) geometric tail.* Hover mass in B_j <= H_j 2^{beta j} 2^{-j} <
   6 2^{(7/25)(j+1)} 2^{(beta-1) j} by L329(e), which the L329 statement
   states strictly for distinct-values orbits (divergent orbits have distinct
   values by L325(a)); the ratio 2^{7/25+beta-1} is < 1 iff beta < 18/25
   (checked on the 1/1000 grid). By a third primitive (60-digit Decimal,
   after the author's integer product and the reviewer's Fraction powering)
   1/(1 - 2^{-1/50}) = 72.64 < 80, so the beta = 7/10 tail constant 80 is
   valid; the displayed series from j_1 = 2 sums to about 514.69, below the
   bound 6 2^{7/25} 80 2^{-2/50} = 566.88. Blocks j < j_1 hold finitely many
   odd points on a divergent orbit and every run is finite (an infinite run
   would bound the orbit), so their mass is finite; B_0 and B_1 are empty on
   a divergent orbit (1 and 3 fall into the cycle). The conditional holds as
   a conditional, and the statement exposes it as one.
3. *(c) crossing calculus, by run segmentation rather than pair scanning.*
   U_j counted as j-run entries whose previous odd point is below 2^j equals
   the pair-scan count of upward crossings and equals #excursions - [end
   below], with #up - #down = [start below] - [end below], on 45 orbits at
   every threshold; every such entry has v = 1, lands in the bottom band and
   is == 2 (mod 3). On the divergent shape (end below = 0) this is the
   statement's dichotomy and U_j = #excursions exactly, confirming Finding 4
   that "up to the initial position" is misplaced (the correction relates
   #up to #down, not U_j to #excursions).
4. *(a) bracket.* The per-point bracket 2^{-(j+1)} < 1/x <= 2^{-j} is exact
   for x in B_j, so (1/2) M_n < S_n <= M_n on every finite prefix (200
   orbits checked), strictness holds for finite totals (M - 2S is a sum of
   positive terms), and the "hence ... iff" holds in both directions. On any
   orbit reaching 1 the partial sums S_n = M_n = n are unbounded, so the
   displayed strict "(1/2) M < S" is false for the totals read in the
   extended reals: Finding 1 is real and is a display-precision defect, not
   a defect of the mathematical content or of any consequence sentence.
5. *(d)* 2^v x == 1 (mod 3) iff (-1)^v x == 1 (mod 3), never for x == 0
   (mod 3): confirmed for all v <= 39; exactly two of the four (residue in
   {1, 2}, parity) pairs are impossible.

**Findings, my reading.** Findings 1 to 4 are statement wording and display
defects; none changes a consequence sentence or a consumer's use. Finding 5
is informational. Finding 6 (the bracket leg on four finite orbits cannot
detect a wrong left constant such as 3/4, and the excursion assertion is the
alternation assertion restated) is correct; the harness's other six
assertions are live, and the universal content rests on the proof. Finding 7
is correct that the `evidence/_index.md` rerun line assumes the repository
environment, but overstates "undeclared dependency": `typer` is a declared
runtime dependency of `collatz-tools` in the root `pyproject.toml`; only the
harness docstring omits it. The repository's stated environment is the local
`.venv`, under which the line works. Low severity, not load-bearing.

**Dependencies at grading.** In the live ledger as of 2026-09-18T14:25:53Z
(the checkout HEAD) L325 and L329 read `proved`, tier 1, with no `standing:
stale` mark on either row or card. L330 reads tier 0. The integrator
confirms the same reading at filing.

**Verifier quotations (grader's check, outside the reviewer's subject).** The
card's Standing paragraph characterizes the earlier review as of
2026-09-18T12:20:51Z (refutation-failed; grade PASS; tier 1 for the reviewed
text conditional on the (e) display repair; the repaired statement
author-recorded). The retained record
`evidence/verify/refutation_review/_index.md` carries those
verdict and grade words and that condition; the card's `tier: 0` and "asserts
no tier of its own" agree with the record. No absent or reversed ruling.

## (4) Grade

**PASS.** The report meets the whole contract and its independence facts; the
one exposure is ruled immaterial above. The verdict refutation-failed is
warranted by what I checked: the two most load-bearing steps ((b)'s supply
count and (e)'s geometric tail) re-derive by independent routes, the
crossing calculus and the bracket re-derive, the author evidence and the
reviewer's legs and planted controls rerun as reported, and no finding
refutes any clause or leaves a proof step unsupported.

## (5) Tier

Under the tier law (`wiki/anatomy.md`, Tiers) and the verification contract
(`wiki/verification.md`, Independence and the assignment; Grading and claim
standing), this PASS on a refutation-charge whole-claim review with verdict
refutation-failed **is the tier-1 acceptance** of L330 as frozen on
2026-09-18T14:25:53Z: the statement field, `_proof.md`,
`evidence/_index.md` and `evidence/main.py` at that revision. The card
records tier 1 citing this grade and asserts none of its own.

Conditions and notes for the filing:

1. The acceptance covers the frozen text exactly. Findings 1 to 4 (the
   strict "<" on infinite totals in (a); the "of block odds" unit in (b)'s
   gloss; the "<" that is an equality at v = 1 in (c); the undefined
   "crossing" and the misplaced "up to the initial position" in (c)) stand as
   wording findings on the record page and are disclosed in the card's
   Standing paragraph. This acceptance does not require an in-place statement
   repair. If the integrator chooses to repair the wording, that is a
   disclosed change to the statement whose standing follows the repository's
   frozen-statement rule as the card already applies it; the choice is the
   integrator's, not a condition of this grade.
2. L325 and L329 read tier 1 with no stale mark in the live ledger at
   filing (true as of 2026-09-18T14:25:53Z).
3. The record under `evidence/verify/` retains the report, this grade, the
   reviewer's independent legs (`legs.py`, `planted.py`, `probe_bracket.py`;
   the `mutant_*.py` copies are regenerated by `planted.py` and need not be
   retained) and the grader's `grader_check.py`, with the absolute scratch
   paths in `planted.py` (the extraction `SRC` and `PYPATH`) made
   repository-relative before filing (self-contained corpus, convention 8).
4. The record's index page and the card's Standing paragraph state the
   exposure and the immateriality ruling under (2).
5. Names of people, seats, sessions and harnesses stay out of the filed
   record; reviewer and grader are identified by role and model only.

Process note for future assignments (not a condition): this is the second
consecutive L330 review in which the reviewer's byte-comparison of
`evidence/_index.md` re-exposed the paragraph the extraction cuts. The
assignment should say that `evidence/_index.md` is cut by design and ask the
reviewer to confirm bytes only for `_proof.md` and `evidence/main.py`, or the
extraction should name the cut line range so no diff is needed.
