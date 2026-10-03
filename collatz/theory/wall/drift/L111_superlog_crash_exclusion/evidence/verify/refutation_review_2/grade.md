---
name: theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review_2/grade
title: 'Grade: L111 (super-logarithmic crash exclusion), refutation-charge review of 2026-09-18T23:06:10Z'
desc: |
  Grade of the L111 refutation-charge whole-claim review as of
  2026-09-18T23:06:10Z by a separately spawned fresh-context session
  (Claude Fable 5.1): contract and independence checks, the grader's own
  re-derivation of (i)-(iv) and the fence, a third-route check of display
  (i) in the log domain, reruns of the author evidence, the reviewer's legs
  and the seven planted controls, and a ruling on the decorative-leg
  finding; grade PASS, tier 1 asserted with four conditions.
tags: []
sources: []
created: 2026-09-19T01:35:00Z
updated: 2026-09-19T01:35:00Z
---

# Grade: L111 (super-logarithmic crash exclusion), refutation-charge review of 2026-09-18T23:06:10Z

***

Grader: separately spawned fresh-context session, Claude Fable 5.1. Role:
grader under the Collatz corpus verification contract (`wiki/verification.md`
'Independence and the assignment', 'Report contract', 'Grading and claim
standing'; `wiki/anatomy.md` 'Tiers'), distinct from the author and from the
reviewer, given only this assignment. The grader is not blind: it read the
whole L111 card including its Standing text, the live ledger, and the prior
record, as the contract assigns those checks to the grader.

## Subject and inputs

- Report graded: `report.md` in this record folder,
  `collatz/theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review_2/`
  (at grading time the reviewer's scratch copy, since filed here with the
  path maintenance the record page discloses; reviewer: fresh-context
  session, Claude Fable 5.1; verdict
  **refutation-failed**; fifteen attacks; eight findings, none load-bearing).
- Subject: the paths below as of 2026-09-18T23:06:10Z, checked out read-only in
  a worktree that held the repository as it stood on that date (working tree
  clean). Repository-relative paths:
  `collatz/theory/wall/drift/L111_superlog_crash_exclusion/_index.md`
  (`statement:` field, `depends_on: [L63]`, body paragraphs **Conventions.** and
  **Fence.**), `.../_proof.md`, `.../evidence/_index.md` (standard cut),
  `.../evidence/main.py`; premise
  `collatz/theory/wall/drift/L63_quantified_drift_floor/_index.md`
  (`statement:` field) and the L63 row of `collatz/standing.md`.
- Extraction checked against the frozen bytes: `_proof.md` and
  `evidence/main.py` are byte-identical to the worktree (`diff` empty); the
  statement field, the Conventions and Fence paragraphs, the L63 statement
  field and the L63 standing row in the extraction match the worktree text as
  of 2026-09-18T23:06:10Z line for line. The sizes the report records (3056,
  3341, 1697, 4586, 2492, 155 bytes) match the extraction files.
- Grader's own check program, retained beside this grade:
  `grader_spotcheck.py` in this record folder
  (`python3 grader_spotcheck.py`, about 26 s, exit 0, `FAILS: none`).

## Grade

**PASS.** The report meets the complete contract, its independence record
holds under the content test, and its verdict **refutation-failed** is
warranted by what the grader checked independently: the four displays of the
frozen statement re-derive from the tier-1 L63 statement by monotone
weakening and one-line real analysis, the evidence reruns green in both modes
and checks what its index says, the reviewer's computations reproduce
exactly, and a third-route check by the grader found no cut at which display
(i) fails on distinct values.

## Contract check

Every required part is present and identifiable:

- **Subject block** (report lines 5-70): reviewer role and independence facts
  (fresh-context session, model disclosed); the frozen subject as of
  2026-09-18T23:06:10Z and how the worktree held it; each extracted file with
  its repository-relative source path; the exact claim scope and convention
  (charter map C, C-side counts, D_p, D_p(w), the exact constant
  1/(6 log 6)); the reviewer's code location and rerun lines, and the author
  evidence rerun line with interpreter versions.
- **Attacks** (lines 107-257): fifteen named attacks, each with an outcome.
- **Numbered findings** (lines 259-323): eight, each with severity and a
  load-bearing determination; none load-bearing.
- **(a) Restatement** (lines 72-105): all quantifiers, scope conditions and
  the convention preserved, including the fence's two-sided limits.
- **(b) Checklist verdicts** (lines 325-385): each of the seven canonical
  failure modes, the Collatz-specific 2-adic item, and each of the twelve
  named patterns carries its own verdict or an explicit "not applicable"; the
  two neighbouring disciplines are addressed.
- **(c) Weakest steps** (lines 387-407): three, re-derived in the reviewer's
  own words.
- **(d) Strongest attack** (lines 409-426): the exhaustive distinct-cut search
  plus the structurally different exact-rational chain, and why it failed.
- **(e) Dependencies** (lines 428-456): L63 with the clauses consumed and the
  standing reading used; the L29 mention resolved as not consumed; a
  dependency table.
- **Verdict** (lines 458-467): **refutation-failed**, written in full.
- **Limitations** (lines 469-495): seven, including the live-ledger reading
  left to the grader and the Standing witness left unassessed.
- **Independence** (lines 497-521): separation from authorship, material
  allowed and actually read, subject unchanged (commit resolves, extraction
  paths are what was read), no messages, no delegation, no search exposure,
  nothing written outside the review folder.

Verdict words are spelled in full throughout. No person, seat, session or
harness name appears in the report; interpreter and library versions are the
program's own record of what it ran with. The report cites its extraction and
work folders by scratch path; Condition 2 covers their retention.

## Independence check

- The report's disclosures: read only the six extraction files,
  `wiki/verification.md`, `wiki/anatomy.md` 'Tiers', and the shared `tools/`
  package files as of 2026-09-18T23:06:10Z (needed because the statement says
  the shared package fixes the map and the evidence imports `Checker` and
  `evidence_parser`); did not read the card beyond the extracted fields, any
  other card, research page, `evidence/verify/` folder, review or grade, the
  live ledger, or the main checkout; ran no tree search; sent and received no
  messages; delegated nothing. The assignment supplied the L29 statement field
  marked undeclared, which the report discloses.
- Grader's check of the `tools/` reads: `grep -rn 'L111\|L63\|L29\|superlog\|drift floor' tools/`
  returns nothing as of 2026-09-18T23:06:10Z; the package carries no
  claim-specific content.
- Content test: nothing in the report could only have come from excluded
  material. The unbounded-offset threshold word of Attack 11 uses a
  sqrt(ln p) offset, as does the card's Standing witness, but the report's
  construction differs (a greedy golden-mean word with no argument shift and no
  additive constant), sqrt(ln p) is the canonical o(ln p) unbounded function,
  and the direction of that attack is set by the Fence paragraph inside the
  subject, which itself points to an unnamed witness. Findings that overlap the
  prior record's (the (iv) extension is a restatement; L29 not consumed; c > 0
  implicit; the `typer` import) are each immediate from the subject bytes or
  from running the evidence. The refutation charge was pressed (Attacks 4,
  11, 12 and the seven planted controls) and did not follow any author
  narrative. Ruling: independence holds; no exposure to rule on.
- Assignment defect ruling: the assignment supplied L29 as a possibly
  undeclared consumed row. The proof cites L29 only as "terrain, consumed
  inside L63(ii)"; the step it decorates (a non-eventually-periodic positive
  orbit repeats no value) is immediate and is also carried by L63(ii)'s own
  wording. L29 is not an (e) citation; `depends_on: [L63]` is accurate; no
  assignment defect. (L29 reads proved, tier 1, no stale mark in any case.)

## Mathematical check

The grader did not take the verdict on trust. Re-derivations, in the
grader's words, against the frozen statement of L63:

1. **(i), both branches.** L63(iv) gives, on an orbit with pairwise distinct
   odd-step values (every divergent orbit), D_p >= -(log n_0 + 1/2 +
   (1/6) log k_p)/log 6 for k_p >= 1. Since 0 < k_p <= p and log is
   increasing, -(1/6) log k_p >= -(1/6) log p, so the L63 bound is at least
   the (i) bound. For k_p = 0, L63(iv) gives D_p >= -(log n_0)/log 6, and
   -(log n_0)/log 6 >= -(log n_0 + 1/2 + (1/6) log p)/log 6 because
   1/2 + (1/6) log p > 0 for p >= 1. Correct.
2. **(ii) and the exclusion.** For p >= 2, log p > 0, so D_p/log p >=
   -1/(6 log 6) - (log n_0 + 1/2)/(log 6 log p), and the second term tends
   to 0; hence liminf D_p/log p >= -1/(6 log 6). If a word w with
   liminf D_p(w)/log p = L < -1/(6 log 6) were realized by a divergent
   positive orbit, D_p = D_p(w) for all p and the orbit's liminf would be
   L, contradicting the first sentence; the proof's rational-pivot route is
   also correct (infinitely many p with D_p(w) < c log p and (i) give
   (c + 1/(6 log 6)) log p > -(log n_0 + 1/2)/log 6 with a negative
   coefficient, impossible for large p; the proof's ">=" is implied by this
   ">"). Correct.
3. **(iii).** D_p(w)/log p -> -inf implies liminf = -inf < -1/(6 log 6).
   Each named profile divided by log p tends to -inf. Correct; the "every
   word" is vacuously right for non-golden-mean words, which are itineraries
   of no positive C-orbit (3n + 1 is even).
4. **(iv) and the fence.** For positive integer orbits, a repeated value
   forces eventual periodicity, so a non-eventually-periodic orbit has
   pairwise distinct values, which is all L63(ii) and hence (i)-(iii) use.
   If D_p(w) >= -(1/(6 log 6)) log p - K for all p >= 1 and
   (log n_0 + 1/2)/log 6 >= K, then the right side of (i) is <= D_p(w) at
   every p >= 1. A word whose offset below the line is unbounded exceeds any
   fixed (log n_0 + 1/2)/log 6, so (i) excludes it for every n_0. Correct.
   Base of the logarithm: the statement inherits L63's constants, whose cap
   is in natural logarithms; the reviewer's Finding 4 that bases 2, e and 10
   all leave (i) true (the maximum of ln C(k) - (1/6) ln k is ln(4/3) at
   k = 1) is confirmed exactly by the grader's check 4 below.

Computations:

- **Author evidence rerun** from the frozen worktree with `PYTHONPATH` set
  to that worktree's root (the repository root as of 2026-09-18T23:06:10Z),
  Python 3.13.12: `--quick` exits 0 with `ALL CHECKS PASS (12 checks)`; full
  exits 0 with `ALL CHECKS PASS (18 checks)`. The program computes everything
  on each run; the index's description of legs 1-4 and of what is not
  machine-checked matches the code.
- **Reviewer's scripts rerun**: `attack_display.py` (5.6 s, exit 0) reproduces
  1,834,637 distinct-value cuts for n_0 <= 20000 with no failure, the display
  failing after a value repeat on all 20,000 orbits, the tightest k_p >= 1
  cut (3, 7, 2, 5) with ratio 50.51, and C(k)^6 <= 20k for k <= 3000;
  `attack_fence.py` (19 s, exit 0) reproduces the offsets 1.65, 2.26, 3.21,
  3.67, 4.21, 4.52, the bounded-offset word with K = 1.000 and threshold
  n_0 >= 3.639, failures at n_0 = 1, 2, 3 (p = 1, 2, 8) and none at
  n_0 = 5, 8, 20, 100, and the germ realizations. The planted-control outputs
  in `work/planted_controls.out` show all seven mutations caught, matching
  Attack 14.
- **Grader's third route** (`grader_spotcheck.py`, exact rationals and
  60-digit Decimal logarithms, structurally different from both the author's
  sixth-power integer form and the reviewer's exact-rational chain): (1)
  20 < e^3 < 21 exactly by series with tail bound; (2) display (i) itself, in
  the log domain and in both branches, at all 215,066 distinct-value cuts of
  every n_0 <= 3000: no failure; the minimum slack is exactly 1/2 nat, attained
  at pure-halving cuts with n_p = 1 (for example n_0 = 2, p = 1, k = 0,
  e = 1), which is the k_p = 0 branch where the outright floor is attained
  and the display's 1/2 + (1/6) log p is the whole margin, consistent with
  the proof; the reviewer's 50.5 figure is the tightest k_p >= 1 cut under
  the certified form and is also correct. After a value repeat the display
  fails within 5000 steps for every n_0 <= 300, confirming the distinctness
  hypothesis is load-bearing. (3) The card's Standing witness
  k_p = floor(alpha p - T log(p + 10) - sqrt(log(p + 10)) + 2), which is
  outside the reviewer's subject and was left to the grader (report
  Limitation 2): it is golden-mean (checked to p = 2 * 10^5; analytically,
  0 < g(p+1) - g(p) < alpha and g(p+2) - g(p) < 2 alpha < 1), its offset
  below the threshold line grows without bound (0.65, 0.26, 1.21, 1.67, 2.21,
  2.52, 2.57 at p = 10, ..., 10^7, at least sqrt(log(p+10)) - 2), its ratio
  D_p/log p tends to -T, and the two failing cuts the card names are real:
  at n_0 = 4, p = 1000, D_p = -1.853 < -1.695; at n_0 = 20, p = 10^7,
  D_p = -4.072 < -3.450. The Fence paragraph's existence sentence holds by
  this witness and by the reviewer's independent w_thr. (4) C(k)^6 <=
  (4/3)^6 k exactly for k <= 2000, so Finding 4's threshold b >= 1.78 is
  right.
- **Card standing text** (grader's check under "Verifier quotations are
  claims"): the card's characterization of the earlier record of
  2026-09-18T14:25:53Z (verdict refutation-failed, six findings, grade PASS,
  tier 1 conditional on the fence repair, not adopted on the card) matches
  `evidence/verify/refutation_review/report.md` and `grade.md` as of
  2026-09-18T23:06:10Z. The present review is the fresh blind review of the
  repaired statement that the card's Roadmap calls for.

Ruling on Finding 1 (evidence leg 3, "k_p <= p at every cut", has no
failing input from the ride generator): the finding is correct and is filed
as the named pattern requires. It does not demote the claim: the leg is not a
gate the verdict rides on (the proof of (i) is analytic and the fact is a
tautology of counting), the evidence index describes exactly what the leg
does and claims nothing more, and the legs that carry the display (leg 1)
have named failing inputs (the teeth probes; planted controls P2-P6). A
repair (a manufactured k > p tuple, or dropping the leg) would change
`main.py`, so it is a disclosed post-review difference if made, not a
condition of this acceptance.

No finding of the report is false. The grader found no defect the reviewer
missed. The statement's unspecified logarithm base (Finding 4) is shared
with tier-1 L63 and makes no sentence false under any standard base.

## Dependency standing at grading

| Premise | Status | Tier | Standing mark | Where read |
| --- | --- | --- | --- | --- |
| L63 | proved | 1 | none | `collatz/standing.md` as of 2026-09-18T23:06:10Z (line 76) |
| L63 | proved | 1 | none | `collatz/standing.md` in the main checkout as it stood on 2026-09-19 |

The L63 folder, the L111 folder and `collatz/standing.md` are identical in
the trees as they stood on 2026-09-18T23:06:10Z and on 2026-09-19: the
subject and its premise were unchanged at the then-current main HEAD.
Part (e) is satisfied under both the frozen and the live reading. L29 is not
consumed (ruling above); it reads proved, tier 1, no stale mark regardless.

## Tier asserted

**Tier 1.** Under `wiki/verification.md` 'Independence and the assignment'
and 'Grading and claim standing', a PASS grade on a refutation-charge
whole-claim review whose verdict is **refutation-failed** is the tier-1
acceptance. This grade is that acceptance for the frozen statement of L111 as
of 2026-09-18T23:06:10Z: the `statement:` field in its bounded-offset fence
form, the Conventions and Fence paragraphs, `_proof.md`, `evidence/_index.md`
and `evidence/main.py` as read. The card records tier 1 citing this grade and
the report, names the reviewer and grader by role and model, and asserts no
tier of its own. Tier 2 is not asserted and not in question: L111 names no
Lean declaration.

## Conditions

1. **Dependency at filing.** L63 must still read proved, tier 1, with no
   `standing: stale` mark in the live ledger when the record is filed. It does
   as of 2026-09-18T23:06:10Z and as of 2026-09-19; re-read the row if HEAD
   has moved.
2. **Durable record.** File under the claim's `evidence/verify/` (a folder
   named for the subject revision, as the existing
   `refutation_review/` is): the report, this grade, the reviewer's
   `work/` contents (`attack_display.py`, `attack_fence.py`,
   `planted_controls.sh`, their `.out` files and the `planted/` mutations) and
   `grader_spotcheck.py`. Replace the scratch paths in the retained copies
   with repository-relative paths (mechanical path maintenance that keeps
   the subject revision, scope, dates and verdict); the record identifies its
   subject by commit and paths, with no per-file hashes; names of people,
   seats, sessions and tool harnesses stay out (the report and this grade
   contain none). The record's index page states the subject revision, paths,
   scope, verdict, grade and tier, and quotes the verdict-bearing content.
3. **Exact subject.** The acceptance covers the reviewed bytes only. Any later
   change to the statement field, the Conventions or Fence paragraph,
   `_proof.md`, `evidence/_index.md` (outside its `verify/` sentence) or
   `evidence/main.py` is a new frozen statement that this record does not
   warrant; the card's Standing line must say whether the current text is the
   reviewed text. The Roadmap's tier-1 item is closed by this filing.
4. **Recorded, not required.** The reviewer's Findings 1-8 are low severity
   and none load-bearing. Tightening (iii)'s example parameters
   (0 < c <= alpha, 0 < eps < 1), naming the logarithm base, and clarifying
   the one-sided fence formula (Findings 2, 4, 7) would touch the statement
   field and so fall under Condition 3 if made; giving leg 3 a failing input
   and naming `typer` on the evidence page (Findings 1, 8) would touch the
   evidence and are disclosed post-review differences if made. None affects
   this acceptance.
