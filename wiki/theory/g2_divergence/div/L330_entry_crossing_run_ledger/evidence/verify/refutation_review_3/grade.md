---
name: theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_3/grade
title: Grade of the third L330 refutation-charge review
desc: |
  Grade by a separately spawned fresh-context grader (Claude Opus 5.5) of
  the L330 refutation-charge review of the repaired statement frozen on
  2026-10-07: assignment, contract and independence checks, the verbatim
  filing confirmed, the listing exposure ruled immaterial, reruns of the
  evidence and the reviewer's legs, a third-route check of (a) to (e).
  Grade PASS; tier 1 asserted, in force once L325's pending grade lands.
tags: []
sources: []
created: 2026-10-07T21:45:31Z
updated: 2026-10-07T21:45:31Z
---

# Grade of the third L330 refutation-charge review

***

Grader: separately spawned fresh-context grader, Claude Opus 5.5. The grader
is distinct from the author of L330 and from the reviewer, and was given only
the grading assignment.

- **Report graded:** `report.md` in this folder
  (`wiki/theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_3/report.md`;
  reviewer: independent fresh-context reviewer, Claude Opus 5.5; verdict
  **refutation-failed**, five findings, none demoting), with its legs
  `checks.py` and `checks.out`.
- **Filing facts:** the tool harness of the review did not let the reviewer
  write report files, so the reviewer returned the report's full text and the
  commissioner filed that text verbatim as `report.md` on
  2026-10-07T21:38Z, after the verdict and before this grade. The reviewer
  wrote `checks.py` and `checks.out` into this folder itself during the
  review.
- **Subject:** as frozen on 2026-10-07, under
  `wiki/theory/g2_divergence/div/L330_entry_crossing_run_ledger/`: the
  `statement:` field of `_index.md` (the card has no Conventions or Scope
  paragraphs), `_proof.md`, and `evidence/main.py`; the statement fields of
  L325 and L329 and their rows in `wiki/standing.md`; no library sources. The
  commissioner's extraction was `tmp/review_L330/subject.md`, in the ignored
  scratch tree and not retained; its premise and proof sections are checked
  against the live files under (1).
- **Grader's checks:** `grader_check.py` in this folder (exit 0, about 7 s;
  output in `grader_check.out`), and the reruns listed under (3).

## (1) Assignment

The assignment numbers the seven parts that `docs/verification.md`
"Independence and the assignment" requires.

1. **Refutation charge.** Present.
2. **Statement and consumed premises.** The whole statement field with its
   convention, carried in the extraction. The premises are L325 and L329. I
   derived the consumed list again from the frozen bytes. The statement and
   proof name L325, L329, L343 and (inside L329's statement) L320. L343 is
   named in the proof's consumption ledger as not consumed, and nothing in
   the proof uses it. L320 appears only in L329's guard. The list L325, L329
   is complete; no consumed row is omitted.
3. **Exact subject.** Paths and freeze date are named, and the extraction is
   named by path. The card's Standing, Status, History, Roadmap, tier, the
   evidence index and every earlier review or grade are excluded, as the
   contract's cut requires.
4. **Law pages.** `docs/verification.md` whole and `docs/anatomy.md` "Tiers".
5. **Durable home.** This folder.
6. **Dependency standing at verdict filing.** Present, but terse: it did not
   tell the reviewer that L325's statement was repaired on 2026-10-07 with
   its fresh review still ungraded. The contract assigns that case to the
   grader, who identifies the applicable reading; see (3) "Dependencies".
7. **Cycle.** A single claim, a fresh blind cycle on a repaired statement.
   Under `docs/verification.md` "Grading and claim standing", a changed
   `statement:` field is a new frozen subject that takes a tier only from a
   fresh blind review. This cycle is therefore a first review of a new
   subject, not a second cycle of the old one, so no prior-cycle attacks were
   owed or supplied.

**Exclusions.** I checked the extraction against the live files. Its
statement section equals the live `statement:` field of `_index.md` line for
line. Its proof section equals the live `_proof.md` apart from the front
matter and blank lines. Its L325 and L329 statement sections equal those
cards' live `statement:` fields. It carries no standing, tier, status,
history, roadmap, evidence-index or review text of L330. The one sentence
that names a later result, the proof's consumption-ledger line on L343, is
part of the frozen proof bytes, says that nothing consumes L343, and carries
no verdict on L330. The assignment carries no plans, advocacy or sibling
verdicts. **Assignment sound.**

## (2) Report contract and independence

**Contract parts.** Every part of `docs/verification.md` "Report contract" is
present under an identifiable heading.

- **Subject block.** Reviewer role, model and independence facts; the frozen
  paths and the freeze date; scope and convention, including which clauses
  need distinct values, divergence or the (e) antecedent; code location,
  rerun line, run time and exit rule.
- **Independence section.** Material allowed and read; the live `_proof.md`
  compared with the extraction; no broad search, git, network, gate or Lean;
  no excluded communication; one disclosed exposure, ruled below.
- **(a) Restatement.** All five clauses in the reviewer's own words, with
  quantifiers and scope conditions kept.
- **(b) Checklist.** All seven canonical modes, the Collatz-specific 2-adic
  mode and all twelve named patterns carry explicit verdicts. Inapplicable
  modes are marked so. "Verifier quotations" is correctly left to the grader.
- **(c) Weakest steps.** Three, re-derived: the supply-cap constant, the
  crossing alternation with the excursion count, and the (e) series with the
  low blocks.
- **(d) Strongest attack.** The run convention of (a), with an exact witness
  for the rejected reading, and the "at most half" gloss of (b). Further
  failed attacks are listed.
- **(e) Dependencies.** L325 and L329, each with its consumed clauses and the
  standing reading used (both tier 1, no stale mark, read on 2026-10-07).
- **Findings and verdict.** Five findings, each with its reason, and the
  verdict written in full.

**Verbatim filing.** `report.md` in this folder is byte-identical (`cmp`) to
the reviewer's returned text, which the commissioner kept outside the
repository for this comparison, and to the review's scratch draft. Its `created` stamp,
2026-10-07T21:26:59Z, precedes the filing time. **Ruling:** a report written
by the reviewer during the blind cycle and transcribed byte for byte by the
commissioner meets the contract. The contract governs the report's content,
its subject and the reviewer's independence, not who writes the file. The
commissioner added nothing, and the filing came after the verdict, so no
content flowed into the blind review.

**Exposure ruling (content test).** The reviewer disclosed that a directory
listing showed it the names of the earlier record folders
`refutation_review` and `refutation_review_2` and the file names in them. It
opened none of them. I rule on the worst case, the full set of names in both
folders. Some of those names label earlier planted mutants of the author's
evidence program, such as `mutant_bracket_left_3_4.py` and
`mutant_supply_cap_too_tight.py`. Nothing in the report could only have come
from those names.

- The strongest attack (runs over j >= 0 against the j >= 2 setting of L329)
  matches no name.
- The other attacks follow the statement's five clauses and the checklist.
- The report plants no mutants.
- Its failing-input list for the author's legs is what the checklist item "A
  harness leg with no failing input is decoration" requires.

The names carry no verdict and no finding, and they did not weaken the
refutation charge. **The exposure is immaterial.** The index page of this
record and the card's Standing paragraph must state it with this ruling
(condition 4).

The report names no person, session or harness. It carries no commit or
hash. **Independence record sufficient.**

## (3) Mathematical core

**Reruns, on 2026-10-07, from the repository root.**

- `uv run --no-sync python wiki/theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/main.py`:
  "ALL CHECKS PASS (9 checks)", exit 0. With `--quick`: the same, exit 0.
- `uv run --no-sync python wiki/theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_3/checks.py`:
  exit 0. Its output is byte-identical to the filed `checks.out`.
- `python3 wiki/theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_3/grader_check.py`:
  exit 0, every leg ok.

**Third route (`grader_check.py`).** The odd points are read off the full
T-clock orbit, one T step at a time, not by a Syracuse step. The seeds are
ones neither earlier program used: every seed in 30001..40000 and 300 fixed
pseudo-random odd seeds of 64 to 256 bits. Blocks are B_j for every j >= 0.

- **Leg P.** The bracket of (a) holds.
- **Leg Q.** Every realised entry from below has v = 1, lies in the source
  and landing bands, and is == 5 (mod 6). U_j <= 2^{j-1}/3 + 4 on every
  orbit. The largest observed U_j / (2^j/6) for j >= 6 is 0.1875.
- **Leg R.** The crossing calculus holds at every threshold (215425
  orbit-thresholds). A control applies the divergent-orbit form to these
  finite orbits, and it fails as it should.
- **Leg S.** Every realised drop v >= 2 obeys the landing parity of (d).
- **Leg U.** The (e) tail constant is checked, with a failing control.

**Re-derivations, by hand.**

- **(a).** For odd x in B_j, 2^{-(j+1)} < 1/x <= 2^{-j}. The runs partition
  the odd points when blocks run over every j >= 0. Summing gives
  M/2 <= S <= M. When M is finite, both series converge and the termwise
  strict inequality gives M/2 < S. M > 0, since every positive orbit has an
  odd value.

  I agree with the reviewer on the convention. L330 restates
  B_j = [2^j, 2^{j+1}) with no lower limit, and its scope "universal on
  positive orbits" reaches orbits that L329's run setting (distinct values,
  j >= 2) does not define. So the statement itself extends the run
  definition to every block and every orbit. On an orbit that repeats, a run
  may have infinite dwell, and the bracket holds in the extended reals. The
  reading that imports L329's j >= 2 cannot be meant: it leaves the odd
  point 1 outside every run, and the right inequality then fails at once
  (5 -> 1: S = 6/5 > M = 1/4, the reviewer's leg A2). Finding F1 is a
  wording risk, not a defect of the statement.

- **(b).** For x_0 < 2^j with v >= 2, the next odd point is at most
  (3x_0 + 1)/4 <= (3 2^j - 2)/4 < 2^j. So v = 1, and x_1 = (3x_0 + 1)/2
  >= 2^j exactly when x_0 >= (2^{j+1} - 1)/3. Also
  x_1 <= (3 2^j - 2)/2 < (3 2^j + 1)/2.

  v = 1 forces x_0 == 3 (mod 4), so x_1 == 5 (mod 6). The band holds the
  N = 2^{j-1} + 1 integers 2^j..3 2^{j-1}. At most ceil(N/6) of them are
  == 5 (mod 6). With distinct values, distinct entries are distinct
  integers, so U_j <= N/6 + 1, which is far inside 2^{j-1}/3 + 4.

  The proof's own count also holds: with N = 6q + r, the integers == 1 or 5
  (mod 6) number at most 2q + min(r, 2) <= N/3 + 4/3, which is below
  (2^j + 1)/6 + 2. The "at most half" gloss holds as the asymptotic density
  comparison it states, and literally by the 5 (mod 6) fact. For j >= 5,
  ceil(N/6) <= (2^{j-1} + 6)/6 <= (2^j - 5)/6 <= floor(2^j/6), which is at
  most half the block's coprime-3 odd count; the reviewer's leg C4 covers
  j <= 200. Finding F2 is a precision point.

- **(c).** A divergent orbit has distinct values, since a repeat makes it
  periodic and so bounded. So finitely many odd points lie below 2^j, each
  is an endpoint of at most two crossings, and the counts are finite. The
  orbit is eventually above 2^j, and crossings alternate, so
  up - down = [start below]. From x < 2^j the next odd point is
  <= (3x + 1)/2 <= (3 2^j - 2)/2 < 2^{j+1}: no ascent skips B_j. Its
  predecessor lies below B_j, so it starts a j-run entered from below.
  Conversely, an entry from below is an upward crossing. Each maximal
  segment below 2^j is finite and is followed by exactly one upward
  crossing, and each upward crossing follows exactly one such segment. So
  U_j = #excursions, the initial one included. The descent witness
  (4^k - 1)/3 -> 1 shows that a single step can skip blocks.
- **(d).** (2^v x_1 - 1)/3 is an integer iff 2^v x_1 == 1 (mod 3), that is
  (-1)^v x_1 == 1 (mod 3), since 2 == -1. The table follows. A multiple of 3
  has no odd predecessor, so it can only be the initial odd point. When x_0
  exists, it is odd, and v_2(3x_0 + 1) = v exactly. "Half of all (landing
  residue, drop parity) pairs" is exact over the landing residues {1, 2},
  the only residues a landing can have. Finding F3 is a wording point.
- **(e).** A divergent orbit has distinct values, so L329(e) applies:
  H_j < 6 2^{(7/25)(j+1)}. Under the antecedent, block j >= j_1 carries
  hover mass at most H_j 2^{beta j} 2^{-j}. The sum is geometric with ratio
  2^{7/25 + beta - 1}, which is < 1 for beta < 18/25. For beta = 7/10 the
  ratio is r = 2^{-1/50}. Since r^50 = 1/2, 1/(1 - r) = 2 sum_{s<50} r^s,
  which is < 80 once r < 79/80, that is once 2 79^50 > 80^50 (leg U). Each
  block j < j_1 holds at most 2^j distinct values, so the low blocks add a
  finite amount. The antecedent is assumed, and the statement fences it.

**Findings, my reading.**

- **F1 to F4** are wording or labelling points. None changes what is
  proved, and none is a counterexample or an unproved load-bearing step.
  F4 is the label "DIV-CLOSE": L325(e) uses it for the global implication,
  while L330(a) attaches it to the per-orbit floor, which it names
  explicitly.
- **F5** is a real overstatement in the evidence program's docstring. Item 4
  says "every threshold j", but line 132 sets
  `top = points[0].bit_length() + 1`, so the loop visits only
  j = 2..bit_length(seed). It is non-demoting, because (c) is proved
  analytically and the reviewer's leg D and my leg R cover every threshold.
  A copy with that line changed to `top = max(points).bit_length() + 1` runs
  "ALL CHECKS PASS (9 checks)", exit 0 (run in scratch, not retained).

**Dependencies at grading (2026-10-07T21:45Z).** `wiki/standing.md` reads
L325 at proved, tier 1, and L329 at proved, tier 1, with no stale mark on
either card or ledger row. Consumed clauses:

- L325(b), the mod-3 lemma, for (b)'s "+1" and (d)'s at-most-once clause.
- L325(a), divergence implies distinct values, in (c) and (e).
- The term "reciprocal-sum floor (DIV-CLOSE)" in (a).
- L329's run setting, L329(e)'s hover count cap, and L329(f), cited in (e).

The readings differ for the two premises.

- **L329.** Its card states that its statement field is the bytes reviewed
  on 2026-09-18, under a tier-1 PASS grade. The current reading applies.
- **L325.** Its card discloses that its `statement:` field was changed on
  2026-10-07, when the (c) dyadic bracket became non-strict. Under
  `docs/verification.md` "Grading and claim standing", the 2026-09-18 grade
  therefore warrants no tier for the current L325 statement. A fresh review
  of the repaired statement is filed at
  `wiki/theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_2/report.md`
  with no grade yet. So L325's grade is pending, and the ledger's "1" is
  not yet warranted for its current text.

The report's sentence "No dependency's grade is pending" is therefore wrong
in fact. The reviewer could not see this: L325's card was outside its read
set, and the assignment did not say. The report did record the reading it
used, as the contract asks, so this is not a contract failure. The contract
lets the grader identify the applicable reading but not grant the
prospective tier. I therefore make the tier assertion conditional on L325's
grade (condition 1). The clauses L330 consumes, L325(a) and (b), are
byte-unchanged by the 2026-10-07 repair. Their content is elementary, and the
reviewer and I re-derived it in place. That makes a mathematical failure
through L325 very unlikely, but it does not waive the rule.

**Verifier quotations (the grader's check).** The card's current Standing
describes the 2026-10-07 statement repair as four changes. Each appears in
the frozen statement: "<=" with strictness for finite run mass in (a); "1/6
of block integers" in (b); "<= (3x+1)/2" in (c); and crossings between
consecutive odd points, with excursions defined, in (c). The card does not
yet cite this review. The front matter still reads tier 1 on the strength of
the 2026-09-18 record, which warrants no tier for the repaired statement;
see condition 5.

## (4) Grade

**PASS.** The assignment is sound. The report meets every part of the
contract and its independence record, and the verbatim filing is confirmed.
The one exposure is immaterial. The verdict is **refutation-failed**: every
clause (a) to (e) survived serious attacks, and I re-derived each
load-bearing step and reran it by a third route. No finding demotes the
claim.

## (5) Tier

Under `docs/anatomy.md` "Tiers" and `docs/verification.md` "Independence and
the assignment" and "Grading and claim standing", this PASS on a
refutation-charge whole-claim review with verdict refutation-failed asserts
**tier 1 for L330 as frozen on 2026-10-07**: the `statement:` field of
`_index.md`, `_proof.md`, and `evidence/main.py`. The card records the tier
citing this grade and asserts none of its own. The assertion is in force
only as condition 1 states.

Conditions for the filing:

1. **Premise order.** This assertion takes effect only when L325 stands at
   tier at least 1 with no stale mark, on a filed PASS grade of a fresh
   review covering L325's current `statement:` field (its pending
   `evidence/verify/refutation_review_2/`, or a later one). Promote L325
   first, then L330, and record that order on both cards. L329 must also
   stand at tier at least 1 with no stale mark at filing; it does at
   grading.
   - Until L325's grade lands as a PASS, L330 stays author-recorded under
     this record.
   - If L325 later falls to tier 0 only for want of a retained record, this
     acceptance stays in force and the card discloses L325's live standing.
   - If L325 or L329 is refuted, or its proof fails on a clause consumed
     here, L330 becomes stale.
2. **No statement repair.** Findings F1 to F4 stand as wording findings on
   this record's index page and in the card's Standing. This acceptance
   does not require a repair to the statement. Any edit to the `statement:`
   field, including F1's suggested setting line, is a new subject that
   needs its own review.
3. **Optional evidence correction (F5).** The integrator may correct
   `evidence/main.py` in exactly one of two ways:
   - change line 132 from `top = points[0].bit_length() + 1` to
     `top = max(points).bit_length() + 1`; or
   - change docstring item 4's "every threshold j" to
     "every threshold j = 2..bit_length(seed)".

   Either change is disclosed on the card as the place where the current
   text differs from the reviewed text, and leaves this acceptance in force.
   Any other change to the reviewed bytes is read under "Grading and claim
   standing".
4. **Record.** Retain `report.md`, `checks.py`, `checks.out`, this grade,
   `grader_check.py` and `grader_check.out` in this folder, and write this
   folder's index page. The index page and the card's Standing state the
   verbatim filing, the listing exposure and the immateriality ruling under
   (2).
5. **Reconciliation.** In the same change:
   - reconcile the card's `tier:` field and Standing with this record and
     condition 1;
   - regenerate the ledger (`collatz ledger`), since `wiki/lemmas.md`'s L330
     row still carries the pre-repair statement;
   - keep names of people, sessions and harnesses out of the filed record;
     the reviewer and the grader are named by role and model only.
