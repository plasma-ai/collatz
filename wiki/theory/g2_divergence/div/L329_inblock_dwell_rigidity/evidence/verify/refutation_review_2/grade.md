---
name: theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/refutation_review_2/grade
title: Grade of the refutation review of L329 (in-block dwell rigidity)
desc: |
  Grade of the L329 refutation-charge whole-claim review by a
  fresh-context session (Claude Opus 5.5): filing, assignment, contract and
  independence checks, reruns of the reviewer's seven legs and the author
  evidence, a forward census of every odd start to j = 25, a source-side
  2-adic word tree to j = 300, exact certificates and one mutation per
  evidence check; grade PASS, verdict refutation-failed, the tier-1
  acceptance of the frozen statement under two conditions.
tags: []
sources: []
created: 2026-11-11T02:55:00Z
updated: 2026-11-11T02:55:00Z
---

# Grade of the refutation review of L329 (in-block dwell rigidity)

## Grade

**PASS.** The graded verdict is **refutation-failed**, written in full.

This is a whole-claim review under a refutation charge, the report meets the
whole report contract, and its verdict is refutation-failed. Under
`docs/verification.md` ("Independence and the assignment"), this PASS grade is
therefore itself the **tier-1 acceptance of L329**. It covers the frozen
statement only, under the two conditions in section 9. The card records the
tier, cites this grade, and asserts no tier of its own.

The grade rests on four findings:

- The report is complete under the contract, and its independence record shows
  no exposure.
- The filed `report.md` is the reviewer's own text, byte for byte.
- Every leg of the reviewer reruns green.
- This grader's own tests reach the same verdict. They used two further exact
  routes, forward iteration over every odd start up to j = 25 and a source-side
  2-adic word tree up to j = 300. No attack broke a step of the proof.

## Grader and independence

- **Role.** The grader: a fresh-context session (Claude Opus 5.5). It is
  distinct from the author, the preparer of the extraction, the commissioner
  and the reviewer. It had no part in writing the claim, its proof, its
  evidence, the extraction or the review. It had no contact with any of them
  beyond receiving this grading assignment.
- **Read.** The assignment file; every file of the extraction (`subject/`)
  and the preparer's import shim; the reviewer's whole record (`report.md`,
  `_index.md`, the seven legs, `assets/dwell_census.tsv`, `filing_note.md`,
  `reviewer_return.json`); and `docs/verification.md` and `docs/anatomy.md`
  at the pinned revision. Beyond these, it read only what the checks below
  print from the repository:
  - the two live rows of L320 and L325;
  - for the cut and drift checks of the L329 card, its front-matter key
    names, the value of `depends_on`, its heading lines, and the diffs of
    the `statement:` field and of `_proof.md` against the default branch;
  - the pinned `tools/` tree.
- **Not read.** The card's standing text and any other card body text, the
  earlier grading folder beside this one (its name is the only thing seen),
  `prep/`, any earlier review, report, grade or leg for L329, and any sibling
  review.
- **Repository access.** `git fetch -q origin`, then reads through
  `git show <rev>:<path>` only. One deviation: a single read-only
  `git rev-parse` of the pinned revision, which printed only the full id
  already given in the assignment. Nothing in any checkout was edited,
  staged, checked out or switched.
- **Writes and runs.** All writes are inside this `grade/` folder, with
  scratch copies under `grade/tmp/`. Every run used nice 10.
- **Exposure.** None. The session's standing environment instructions were
  in context: organization-wide coding and writing conventions with no
  mathematical content and nothing about this claim.

**Date of this grade:** 2026-11-11 (UTC). The live ledger rows were read at
2026-11-11T02:23:53Z.

## What was graded

- **The report.** `report.md`, filed in the commissioning folder's `review/`.
  It is to be filed with its legs as
  `wiki/theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/refutation_review_2/report.md`.
- **Its subject.** The paths listed in its subject block, as frozen on
  2026-11-11 at 00:27:37Z (UTC) and examined on 2026-11-11 (UTC):
  - `wiki/theory/g2_divergence/div/L329_inblock_dwell_rigidity/_index.md` (the
    `statement:` field and the scope paragraph);
  - `_proof.md`, `evidence/_index.md` (excerpt) and `evidence/main.py` in the
    same folder;
  - `tools/core/harness.py`, `tools/core/maps.py`, `tools/core/dyadic.py`;
  - the `statement:` fields of L320 and L325, and their two standing rows.

## 1. The filing of `report.md`

The reviewer could not write `report.md`. The environment refused the write,
and the reviewer did not work around the refusal. The commissioner filed the
report from the reviewer's returned text. g1 checks the result:

- `report.md` equals the text of the `summary` field of `reviewer_return.json`,
  from the title line "# Refutation review of L329 (in-block dwell rigidity)"
  to the end, plus one final newline. The match is byte-exact.
- The title occurs once in the returned text.
- The returned `verdict` field is "refutation-failed", and so is the report's
  verdict section.
- The 1,929 characters before the title are the reviewer's short summary and
  its request to save the report. They agree with the report and add nothing
  to it.

**Ruling: the filing does not affect the record's validity.**

- The report's every word is the reviewer's. The transcription is mechanical
  and exact, and `filing_note.md` discloses it.
- The commissioner received the report only after the verdict, and nothing
  flowed back to the reviewer.

Two process facts in the returned record are also immaterial:

- **A write outside the write set.** The reviewer briefly wrote transient
  timing files to the system temp directory and deleted them. This was a
  write slip, not a read exposure. No verdict input lives there, and process
  logs do not belong in the durable record.
- **A broader permission in the commissioning message.** The message allowed
  `git show` reads of the pinned revision, which the assignment's exclusions
  forbid. The reviewer followed the assignment, ran only the two section-6
  commands, and says so in its independence section. Future commissioning
  messages should match their assignment.

## 2. The assignment

Checked against the seven items of `docs/verification.md` and against the
exclusions (g1, g2):

- **Items 1 to 7 are all present.** These are the refutation charge; the exact
  statement with its convention; the ledger rows; the exact subject with paths,
  freeze date and pinned revision; the full checklist and contract; the durable
  home; and the dependency-standing procedure. Item 7 is correctly marked not
  applicable.
- **The quoted contract is verbatim.** Each of the eight blocks the assignment
  quotes from `docs/verification.md`, `docs/anatomy.md` and
  `docs/approach_vetting.md` equals the named line ranges at the pinned
  revision.
- **The extraction is exact.** Each of the five verbatim files has its listed
  blob id and equals the pinned bytes. Each of the five excerpts equals exactly
  its listed kept lines.
- **The cut is right.** The statement field matches the pinned card. The card
  has no separate Conventions or Scope paragraph that the cut dropped; its body
  headings are only the title, "Roadmap" and "Research". The cut left out the
  front-matter tier and the standing text.
- **The ledger list is complete.** The only claim ids cited in the frozen
  statement, scope paragraph, proof and evidence are L320 and L325, which are
  exactly the rows listed. The card's own `depends_on` is empty.
- **No excluded material was supplied.** The subject carries no author plans,
  narrative, sibling verdicts or earlier reviews. The proof's one-line link to a
  research door is part of the frozen proof bytes.

## 3. The report contract

| Contract part | Present | Grader's assessment |
| --- | --- | --- |
| Subject block | Yes | It gives role and independence facts, repository-relative paths, the freeze date and UTC time, the examination date, scope and convention, and code location with rerun lines. It quotes no commit, blob or hash (g1). |
| Independence section | Yes | It covers separation, the material allowed and read, the blob-id check of the frozen subject, repository access, and exposure (none). It records facts, not a transcript. |
| (a) Restatement | Yes | Faithful. It keeps every quantifier ("every j >= 2 and every L >= 2", per orbit, uniformly in j), the distinct-values hypothesis, the GUARD and the scope paragraph. |
| (b) Checklist verdicts | Yes | All 7 canonical modes, the Collatz-specific item and all 12 named patterns get a verdict line (g1), with inapplicable ones marked. Both neighboring disciplines are reported. |
| (c) Weakest steps | Yes | Three steps, re-derived in the reviewer's own words (section 6 re-derives them again). |
| (d) Strongest attack | Yes | Exact global counts by a backward 3-adic word route; why it failed; other attacks listed. |
| (e) Dependencies | Yes | It gives frozen and live rows with the read time, a load-bearing analysis for each row, and both readings. |
| Verdict | Yes | **refutation-failed**, in full. |
| Independent code | Yes | Seven legs plus one asset, all filed in `review/` (none scratch-only). They use only the standard library, use exact arithmetic on every verdict path, fail loudly, and have rerun lines. Leg 5 takes the author's `main.py` path as an argument. |

Two small inaccuracies in the record's text are not material:

- **The leg 5 citation.** Part (b) says every check of `main.py` other than F2
  and F3 "fails under a planted mutation (leg 5)". Leg 5 plants nine mutations,
  which reach about seven of the 22 checks. The claim is true in substance:
  g6 gives each of the other 20 checks a failing input.
- **An example in leg 7's docstring.** It gives "delta(15) < 1/410" as an
  instance that would fail. That bound holds, since delta(15) · 410 = 0.993.
  The threshold lies between 1/413 and 1/412 (g5). The leg's actual checks are
  correct.

## 4. Independence record of the review

The record qualifies:

- The reviewer worked in fresh context with no contact with the author,
  preparer, grader or any other reviewer.
- It read exactly the read set.
- It accessed the repository only through the two section-6 commands.
- The file times are consistent with this. The extraction was written at
  01:06Z, the assignment at 01:11Z, the live rows were read at 01:32:39Z, the
  legs were written between 01:25Z and 01:34Z, and the report was filed at
  01:58Z, all on 2026-11-11.
- The extraction is unchanged since it was written (g1).
- No excluded content reached the reviewer, so no materiality ruling is
  needed. The standing environment instructions it disclosed are not excluded
  material under the exclusions. Even if treated as exposure, they are
  immaterial by the content test: nothing in the report could only have come
  from them, and no attack follows them.

## 5. Reruns of the reviewer's code (g0)

All seven legs exit 0 with ALL CHECKS PASS: legs 1, 2, 4, 6 and 7; leg 3 at
j <= 80 against the filed asset and at `--top 200`; and leg 5 against the
frozen `main.py`, with its scratch copies kept under `grade/tmp/`.

The author's `main.py` was run unmodified through the shim. It exits 0 with
ALL CHECKS PASS (21 checks) in `--quick` mode and (22 checks) in full mode.
Best-of-three wall times are 0.03 s and 0.06 s, inside the docstring's ~0.1 s
and ~0.2 s.

Every figure the report quotes from leg output is reproduced:

- worst N_j(L)/cap 0.0833 and worst block-mass ratio 0.0663;
- at j = 200, L* = 135, maximum dwell 126, and no hover start;
- 165 prefix classes with two or more entries (leg 2);
- 37 same-word classes, none with modulus >= 4 (leg 6), and the worst
  reference-orbit law ratio of exactly 1/40;
- delta ratios 0.894, 0.969 and 0.740.

g8 confirms the report's other factual sentences:

- 26623 joins the orbit of 27 at 182, sharing 61 T-values.
- 82411 meets 26623 at 638.
- All four reference orbits pass through 20.
- 481 -> 361 -> 271 is an in-block 22 in B_8.
- b_2 = 4.

**The verbatim rerun line.** Neither the reviewer nor this grader may check
out the pinned revision, so `uv run --no-sync python ... --quick` was not run
verbatim. g7 rebuilds the pinned revision's whole `tools/` package (26 files)
and `main.py` from `git show` alone and runs `main.py` against it.

- The package exports `Checker`, `evidence_parser` and `syr_step` from
  `tools/core/harness.py` and `tools/core/maps.py`, the files the extraction
  supplies.
- Both modes exit 0 with transcripts identical to the shim runs.

Only the `uv` environment wrapper is unexercised. The integrator should run the
verbatim line once on the landed text.

## 6. The grader's own tests of the attacks and weakest steps

**Weakest step 1: the run-count law (c).** I re-derived it.

- An internal word v_1..v_m fixes the T-parity string
  1 0^{v_1-1} ... 1 0^{v_m-1} 1, of length E + 1.
- By Lemma T, all starts that realize the word lie in one class mod 2^{E+1}.
  Lemma T's induction checks: lifts x and x + 2^N have T-images that differ by
  3·2^{N-1} or 2^{N-1}.
- That class meets the 2^j integers of B_j in at most max(1, 2^{j-E}) points.
- Runs of a distinct-values orbit have distinct entries.

The argument bounds the global count N_j(L) of odd starts with forward dwell
>= L, and hence R_j(L) for every orbit at once. I tested it two ways:

- **g3, forward iteration.** Every odd start in every block j = 2..25, about
  33.5 million starts. Checks:
  - the forced letter and the exit blocks of (a), at every step;
  - letters in {1,2} with no 11 and no 222, and the E bracket;
  - pinning mod 2^{E+1} on 666 prefix classes where the pin modulus is >= 4;
  - the (c) cap, and the (d) block mass for L_0 = 1..40;
  - no hover start, and the census 8, 8, 9, 10, 11 at j = 12..16.

  The reviewer's asset rows equal these forward counts on all 24 shared blocks.
  The reviewer's own forward cross-check stopped at j = 18.

- **g4, source-side word tree.** This route is structurally different from
  both leg 3 (a 3-adic class of the end point) and the author's code (forward
  iteration). Each word carries the class of the *start* mod 2^{E+1}, lifted
  one letter at a time, plus exact integer bounds from the affine form
  x_m = (3^m x_0 + c)/2^E. Letters 1..6 are tried. Results for j = 2..300:
  - exactly one 2-adic lift per letter, which is Lemma T as (c) uses it;
  - no realized letter >= 3, 11 or 222;
  - counts equal to forward brute force for j <= 16 and to the reviewer's
    asset for j <= 80;
  - the (c) cap, the (d) geometric form, the (d) block mass (L_0 = 1..40) and
    the (e) hover cap all hold;
  - no block has any hover start;
  - at j = 200, L* = 135 with maximum dwell 126; at j = 300, L* = 202 with
    maximum dwell 190.

**Weakest step 2: the Abel summation of (d) and the range of L_0.** I
re-derived it. For L_0 <= k < L*(j), E_min(k) <= j, so the geometric form
applies. The total dwell is
L_0 R'(L_0) + sum_{k > L_0} R'(k) <= 2^{j+5/2} q^{L_0-1} (L_0 + q/(1-q)), and
q/(1-q) < 1 because q^2 = 2/9 < 1/4. g5 checks the following:

- The geometric form with j eliminated, W(m)^2 9^m <= 2^{3+m+2 E_min(m+1)},
  for m <= 3000. This is one inequality for every j, and it follows for all m
  from W(m) <= 2 (4/3)^m and floor(m/2) >= (m-1)/2.
- The delta closed forms, the three instances, and their sharp thresholds:
  1/413 < delta(15) < 1/412 and 1/13513 < delta(20) < 1/13512.

The proof applies (c) at L = L_0, which needs L_0 >= 2. L_0 = 1 holds
trivially, because R'(1) <= 2^{j-1}. The literal inequality fails at
L_0 = -1: delta(-1) = 0, while the orbit of 27 has the single block-2 run {5}
(g5). I agree with the reviewer that this is not a refutation. L_0 is a dwell
threshold, so its natural domain is the positive integers, where the bound
holds.

**Weakest step 3: "so not an exact rotation coding" in (f).** I re-derived it.

- Since x < 2^{j+1}, each step's correction exceeds
  e_j = log2(1 + 2^{-j-1}/3) > 0.
- So n in-block steps with b wraps satisfy b > n·beta + n·e_j - 1, where
  beta = log2 3 - 1.
- Any coding of the rotation by beta has at most n·beta + 1 wraps in n steps.
- The two conflict once n·e_j > 2.

g5 exhibits this exactly for j = 2..10: the real orbit of 2^j first exceeds
every beta-rotation coding at n = 15, 29, 58, 94, 200, 388, 759, 1518 and 2966.
The stronger reading, "not a coding of any rotation", is false, as F6 says. g5
confirms that 23/5 -> 37/5 -> 29/5 -> 23/5 has word 122 at j = 2.

**(f) fence.** g5 proves a stronger form for j = 1..2000 by exact endpoint
algebra: the region-forced map sends [2^j, 2^{j+1}) into itself. So every real
start has an infinite in-block word, and for every M the length-M cylinders
partition the block.

**GUARD.** Every T-value of an in-block run lies in [2^j, 3·2^j) (g5 endpoint
algebra, j <= 2000; leg 4 exhaustive, j <= 16). So the corridor has log2-width
exactly log2 3 in value coordinates. That is why sub-L3 strip results cannot
cap block dwells. Along in-block real orbits, L320's own coordinate delta_k
drifts down: at j = 2 the parity density is 3/5 < 1/log2 3, since 27 < 32. I
agree with the reviewer that the GUARD's conclusion stands and that its reason
clause is exact in value coordinates (F7). Nothing consumes L320.

**Evidence surfaces.**

- **F1 is confirmed.** In `main.py`'s own numbering, delta is check 7 and
  2^79 < 3^50 is check 8. The scope paragraph's "evidence check 10" uses that
  same numbering correctly.
- **F2 and F3 are confirmed and sharpened by g6.** Each of the 22 checks gets
  a mutation that makes its asserted fact false, with the outcome stated in
  advance:
  - 20 checks fail as they should.
  - The pin check (F2) still passes with its modulus raised 2^30-fold on
    every word of length >= 2.
  - The q/(1-q) check (F3) fails only together with the q^2 check.
  - The reference-orbit law check passes with a cap 40 times smaller and fails
    at 41 times smaller.
- **F4 is confirmed** by reading `main.py`.

## 7. Dependencies (part (e)) under the live ledger

Live rows read on the default branch at 2026-11-11T02:23:53Z, exactly as printed:

```
| L320 | [pinch width classification](theory/wall/strips/L320_pinch_width_classification/_index.md) | wall | proved | 0 |  |
| L325 | [divclose equivalence package](theory/g2_divergence/div/L325_divclose_equivalence_package/_index.md) | g2_divergence | proved | 1 | `Collatz.L325.claim` |
```

The rows are the same as the reviewer's live reading. L320 is unchanged from
the frozen row. L325 rose from tier 0 to tier 1. Neither row is stale.

**Neither row is consumed as a premise.**

- **L325.** It only says which orbits meet the explicit distinct-values
  hypothesis, a fact that is elementary in any case. The "block capacity" of
  (e) is descriptive. The rarity holds equally against the 2^{j-1} odd points
  of B_j.
- **L320.** It is the subject of the GUARD's negative statement and supplies
  only terminology. Its terms are defined by L320's map convention without its
  theorems. The GUARD's conclusion follows from the corridor's width, shown
  above.

Part (e) is met under both the frozen and the live reading. Since no premise
is consumed, there is no promotion order to record.

## 8. Rulings on the reviewer's findings

None of F1 to F9 breaks a statement clause or a proof step. Each is recorded as
the record warrants:

- **F1.** A refuted harness-coverage note in `_proof.md`, lines 174 and 197.
  Both evidence pointers are off by one. The certificates are complete inline
  in the proof and hold (leg 7, g5). The integrator corrects it as section 9
  specifies.
- **F2, F3.** Decoration in `evidence/main.py`. Neither check warrants
  anything. No clause rests on either check: pinning is proved by Lemma T and
  tested at scale by leg 2, g3 and g4, and q < 1/2 is the q^2 check.
- **F4.** Evidence text only: a garbled docstring and an unused `values` set.
- **F5, F6, F7.** Wording of the statement field. The natural readings hold;
  the stronger or literal readings named are false. These are not
  refutations. Do **not** edit the statement field to fix them. Any change to
  it makes a new frozen subject for which this record warrants no tier.
  Instead, the card's standing should quote the readings under which this
  acceptance holds:
  - (d): L_0 ranges over positive integers.
  - (f): "not an exact rotation coding" means not a coding of the rotation by
    log2 3 - 1.
  - GUARD: "width-L3" is the log2-width of the value corridor [2^j, 3·2^j).
- **F8, F9.** Cosmetic and informational. No action.

## 9. Acceptance and its conditions

**The acceptance.** This PASS grade, on a whole-claim review under a refutation
charge with the verdict refutation-failed, is the tier-1 acceptance of L329 for
the frozen statement.

**Condition 1: the acceptance binds the frozen statement.** The card may record
tier 1 only while its `statement:` field equals the frozen statement field, the
statement at the pinned revision (the extraction's `statement:`). The default
branch does not carry that text today (g2):

- **The statement field differs in clause (f).** The default branch has the older
  wording, "the letter sequence is the width-1 log2-corridor coding of
  rotation by log2(3) - 1". The frozen text says instead that the sequence is
  the coding of the perturbed circle map, "so not an exact rotation coding".
- **`_proof.md` differs in (f) correspondingly.** The default branch has an
  `updated:` stamp of 2026-10-31T21:28:12Z; the frozen copy has
  2026-11-11T00:25:16Z.
- **`evidence/main.py` and the three `tools` modules are unchanged.**

This record warrants no tier for the default branch's statement. The reviewer's
part (c) step 3, re-derived and witnessed exactly in g5, bears directly on the
older wording: read naturally, it is false. The integrator lands the frozen
statement and proof on the default branch, with only the corrections this
grade specifies, in the same change that records the tier.

**Condition 2: the record must resolve to the reviewed bytes.** The report
names its subject by path and by its freeze time, 2026-11-11 00:27:37Z. The
default branch now carries different text at those paths. Unless the integrator
confirms that the pinned revision was in the default branch's first-parent
history at that time, the filed record must name a preserved snapshot of the
frozen subject under the claim's `evidence/assets/`, per `docs/verification.md`.
The snapshot is the extraction's files at their repository paths, with a
manifest of paths, kinds and kept line ranges. It omits the extraction
manifest's revision and blob ids, which are hashes the identity rule does not
allow. The record's index page states how the snapshot relates to the report.
Leg 5 and g6 then take the snapshot's `main.py` as their argument.

**No premise condition.** No ledger row is consumed, so the acceptance does not
depend on any premise's tier.

**Required correction (F1).** In `_proof.md`, change line 174's
"(evidence check 6)" to "(evidence check 7)" and line 197's
"(evidence check 7)" to "(evidence check 8)". This edit is confined to reviewed
bytes outside the statement field. Made exactly as written and disclosed on the
card as the place where the current text differs from the reviewed text, it
leaves the acceptance in force.

**Optional corrections.** Each is outside the statement field. Made exactly as
written and disclosed on the card, each leaves the acceptance in force.
`main.py` is not a basis of this acceptance, so leaving it unchanged is also
acceptable.

- **`_proof.md` (d)** (F5). After "Dividing by 2^j:" and its display, add:
  "Here L_0 is a positive integer; for L_0 = 1 the first term uses
  R'(1) <= 2^{j-1} (B_j holds 2^{j-1} odd integers and runs have distinct
  entries) in place of (c), which is stated for L >= 2."
- **`_proof.md` (f)** (F6). After "The letter sequence is the width-1 corridor
  coding of this perturbed rotation.", add:
  "It is not a coding of the rotation by log2 3 - 1: since x < 2^{j+1}, each
  correction exceeds e_j = log2(1 + 2^{-j-1}/3) > 0, so n in-block steps with
  b wraps satisfy b > n(log2 3 - 1) + n e_j - 1, while a coding of that
  rotation has at most n(log2 3 - 1) + 1 wraps in n steps; the two conflict
  once n e_j > 2."
- **`_proof.md` guard remark** (F7). Change "classify log2-width-B strips by
  the representative-choice window B - (log2 3 - 1)" to "classify strips of
  log2-width w by the representative-choice window w - (log2 3 - 1)". This
  removes the clash with L320's half-width B.
- **`evidence/main.py`** (F2 to F4). Make three edits:
  - Delete the check "q/(1-q) < 1 via 8 < 9".
  - Delete the pin check "reference orbits: same-word entries pinned mod
    2^E_min", with its `by_class` loop and `pin_ok`.
  - Delete the unused `values = set()` and `values.add(entry)`.

  Then rewrite docstring item 7 as: "7. Exact-rational suppression
  certificates (d): q^2 = 2/9 < 1/4 (so q < 1/2 and q/(1-q) < 1);
  delta(10) = 1408/3^9 < 8/100 as 140800 < 8 3^9 (integer
  cross-multiplication); delta(15) < 1/400 by the squared integer comparison;
  delta(20) < 1/10000." Also drop "same-word same-block entries agree mod
  2^{E_min};" from item 6.

  The check counts become 19 (`--quick`) and 20 (full). A sampled replacement
  for the pin check, testing prefix classes over whole blocks, would be a new
  check. It would be welcome, and it would not touch this acceptance.

**Verifier-quotation check.** This check was not performed: the card's
standing text is outside this grader's read set. The integrator who writes the
standing must quote this grade's verdict-bearing content and the report's
verdict faithfully. That content is: PASS; refutation-failed; tier 1 for the
frozen statement; Conditions 1 and 2; and the readings in section 8.

## 10. Filing hygiene for the integrator

None of these items affects validity. Each edit made at filing is listed on the
record's index page.

- **Keep `reviewer_return.json` out of the filed record.** It is a message
  record holding absolute workspace paths and tool wording, and the durable
  record excludes message transcripts and identifiers. Keep it in the
  commissioning workspace. g1's equality check then becomes historical, dated
  2026-11-11.
- **Use role wording in `filing_note.md`.** It names the commissioner and
  the environment by agent and harness names; write "the commissioner" and
  "the environment" instead.
- **Update `review/_index.md`.** Add `filing_note.md` and the snapshot path.
  Record the transcription of `report.md` (verbatim plus a final newline).
  Remove the `tmp/` line, since `tmp/` is not filed. Record that the report's
  `runner/tools/__init__.py` and leg 5's workspace rerun line name
  commissioning-workspace files that were never in the repository.
- **Fix one comment in leg 7** as permitted maintenance: "1/410" becomes
  "1/413" in its docstring.

## Grade files

Each check below is runnable, uses only the Python standard library, exits
nonzero on failure, and has its output beside it as `<name>.out.txt`. Rerun
each from this folder. Below, `<L329>` is the commissioning folder, `<clone>`
is a repository clone, and `<rev>` is the pinned revision named in the
assignment.

- `g0_rerun_reviewer_record.py`: reruns all seven legs, including leg 3 at
  `--top 200`, and the author's `main.py` in both modes. It checks the report's
  quoted figures. Leg outputs are in `g0_outputs/`. Takes about 40 s.
  `python3 g0_rerun_reviewer_record.py --review ../review --main ../subject/wiki/theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/main.py --pythonpath ../runner --scratch tmp/leg5 --out g0_outputs`
- `g1_record_and_assignment.py`: checks the filing equality, report hygiene
  and contract sections, the assignment's quotations, extraction fidelity, and
  the live L320 and L325 rows. Takes about 2 s.
  `python3 g1_record_and_assignment.py --l329 <L329> --repo <clone> --rev <rev>`
- `g2_card_cut_and_drift.py`: checks the extraction cut of the card and the
  cited-row cross-check, and prints drift diffs against the default branch. Takes
  under 1 s. Same arguments as g1.
- `g3_forward_census.py`: forward census of every odd start, j = 2..25. Takes
  about 30 s.
  `python3 g3_forward_census.py --asset ../review/assets/dwell_census.tsv`
- `g4_source_word_tree.py`: source-side 2-adic word tree, j = 2..300. Takes
  about 8 s. Same `--asset` argument as g3.
- `g5_certificates_and_fence.py`: exact certificates of (c) to (e), the (f)
  self-map, the wrap-count excess, and the F5, F6 and F7 witnesses. Takes
  about 8 s. `python3 g5_certificates_and_fence.py`
- `g6_main_check_reach.py`: one stated-in-advance mutation for each of
  `main.py`'s 22 checks. Takes about 3 s.
  `python3 g6_main_check_reach.py --main <main.py> --pythonpath ../runner --scratch tmp/g6`
- `g7_pinned_tools_rerun.py`: reruns `main.py` against the whole pinned
  `tools` package, rebuilt with `git show`. Takes about 2 s.
  `python3 g7_pinned_tools_rerun.py --repo <clone> --rev <rev> --shim ../runner --scratch tmp/g7_pinned_tree`
- `g8_report_facts.py`: checks the report's correlated-samples figures, the
  22 witness and b_2. Takes under 1 s. `python3 g8_report_facts.py`
- `tmp/`: scratch copies and mutants. Not part of the record.
