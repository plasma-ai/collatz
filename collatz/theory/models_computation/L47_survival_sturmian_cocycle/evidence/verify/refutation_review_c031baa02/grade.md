---
name: theory/models_computation/L47_survival_sturmian_cocycle/evidence/verify/refutation_review_c031baa02/grade
title: Grade of the L47 refutation-charge whole-claim review
desc: |
  Grade of the L47 refutation-charge whole-claim review at subject revision
  c031baa02 by a separately spawned fresh-context session (Claude Fable 5.1):
  contract and independence checks, hand re-derivations of the encoding
  bridge and of the M_0/M_1 case analysis, reruns of the author evidence and
  of the reviewer's four legs, and the grader's own from-definitions checks
  on Z; grade PASS, verdict refutation-failed confirmed, tier 1 accepted with
  filing conditions.
tags: []
sources: []
created: 2026-09-18T05:16:00Z
updated: 2026-09-18T05:16:00Z
---

# Grade of the L47 refutation-charge whole-claim review

***

- **Grader:** separately spawned fresh-context session, Claude Fable 5.1.
  Distinct from the author and from the reviewer; given only this grading
  assignment; delegated nothing, received nothing, used no web access.
- **Report graded:**
  `collatz/theory/models_computation/L47_survival_sturmian_cocycle/evidence/verify/refutation_review_c031baa02/report.md`
  (reviewer: fresh-context session, Claude Fable 5.1; verdict
  **refutation-failed**). At filing this citation becomes the
  repository-relative path of the filed copy (condition 2).
- **Subject:** L47 (survival Sturmian cocycle) frozen at revision
  `c031baa02` (`c031baa02d081bfea059f8ada763a69f98a3db02`), read from a
  read-only worktree whose HEAD is that commit with a clean status; paths
  `collatz/theory/models_computation/L47_survival_sturmian_cocycle/_index.md`
  (statement field lines 15-46; frontmatter `status`, `tier`, `depends_on`
  at lines 47-49; the card body was read by the grader only, not by the
  reviewer), `.../_proof.md` (105 lines), `.../evidence/_index.md`,
  `.../evidence/main.py` (212 lines); L21's statement field as extracted;
  the L47 and L21 rows of `collatz/lemmas.md` and `collatz/standing.md`;
  `tools/core/maps.py` (`t_step`). Nothing under the worktree or under the
  main checkout was created, edited or deleted. Grading date 2026-09-18
  (UTC).
- **Grade: PASS.** Verdict **refutation-failed** confirmed.
- **Tier asserted: 1.** Under `wiki/verification.md` (Independence and the
  assignment), a PASS grade on a refutation-charge whole-claim review whose
  verdict is refutation-failed is the tier-1 acceptance; the card records
  the tier citing this grade and asserts none of its own. The acceptance
  applies to the statement field, `_proof.md` and `evidence/main.py` as
  they stand at `c031baa02`, subject to the filing conditions in section 7.
- **Law read first:** `wiki/verification.md` (Independence and the
  assignment; Exact subjects and durable evidence; Report contract; Grading
  and claim standing; Audit checklist; Collatz-specific) and
  `wiki/anatomy.md` section Tiers.

## 1. Contract check — every required part is present

| Part | Present | Where |
| --- | --- | --- |
| Subject block: reviewer role and model, frozen revision, repository-relative paths, exact claim scope and convention, independent code location and rerun instructions | yes | "Subject": revision with full hash, extraction files mapped to pinned paths with line ranges, scope paragraph, read set, `work/` layout with exact rerun lines and interpreter |
| Independence section: separation from authorship, allowed set read, subject unchanged, excluded communication or search exposure | yes | "Independence": fresh context, exact read set, not-read list, one disclosed grep, subject resolves and is clean, no messages, no delegation |
| (a) Restatement preserving quantifiers, scope and convention | yes | "(a) Restatement": all odd m >= 3, all odd b, all k >= 1, on all of Z; nu, survival, excess vector, both matrices, the bijection, the sum identities; the machine-evidence scope note carried |
| (b) Item-by-item checklist verdicts, inapplicable modes marked | yes | all seven canonical modes, all twelve named patterns, the Collatz-specific 2-adic item, and the two neighboring disciplines each carry a verdict |
| (c) Weakest steps re-derived, up to three | yes | exact-remainder lift; injectivity by level; jump characterization with the Sturmian identification |
| (d) Strongest attack and why it failed | yes | the Z-scope of (iii) attacked by hand and by a from-definitions sweep with negative and random lifts; a second attack on leg D of the author harness |
| (e) Dependencies with the ledger reading used | yes | `lemmas.md` and `standing.md` at `c031baa02`: L47 proved / 0, L21 proved / 0, no stale marks; L21 classified as terminology with the reasoning shown |
| Attacks, named with outcomes | yes | thirteen attacks including twelve planted controls |
| Numbered findings with severity and load-bearing status | yes | Findings 1-6 |
| Verdict spelled in full | yes | **refutation-failed** throughout |
| Limitations | yes | six items |
| Independence facts | yes | final section |

No part is missing, so the report is not void on form.

## 2. Independence check

- The reviewer is identified by role and model only; no person, seat,
  session or harness name appears.
- The disclosed read set is the extraction (six files), `wiki/verification.md`,
  the Tiers section of `wiki/anatomy.md`, the four `tools` modules `main.py`
  imports, two directory listings, the L47 and L21 ledger rows via
  `git show`, and the pinned subject files only through `diff`/`cmp`
  against the extraction. I re-did the comparison: `_proof.md`,
  `evidence/_index.md` and `evidence/main.py` in the extraction are
  byte-identical to the pinned files (`cmp`), and the statement field is
  identical after whitespace normalization (own `diff`). The reviewer's
  scratch copy of `main.py` is byte-identical to the pinned file.
- The disclosed grep over lines 1-14 of the pinned `_index.md` for header
  fields matched nothing; that is consistent with the file, whose `status`,
  `tier` and `depends_on` lines are 47-49. The disclosure is accurate and
  exposed nothing.
- Content test: every fact in the report traces to the extraction or to the
  assignment. L48's name and the `exact_rate` door appear in `_proof.md`;
  "Python 3.13", the timings and the leg order appear in `main.py` and
  `evidence/_index.md`; N_3(20) and N_3(40) appear in L21's statement;
  N_3(1..14) and the "~1.3 s" timing are attributed to the assignment. The
  report's knowledge that the card's Standing "describes an unretained
  review" is stated as the reason the card body was excluded, i.e. an
  assignment fact, not a reading of the card. Nothing in the report could
  only have come from excluded material.
- No delegation, no messages, no search exposure, frozen subject unchanged:
  all disclosed and consistent with the worktree state I observed (HEAD
  `c031baa02`, clean).
- Reviewer distinct from author (fresh context, no authorship); grader
  distinct from both. The independence record qualifies the review.

## 3. Mathematical check — the verdict was not taken on trust

### 3.1 Author evidence rerun

From a scratch copy of the pinned `evidence/main.py`, with `PYTHONPATH` set
to the worktree and `PYTHONDONTWRITEBYTECODE=1`, under the worktree's
Python 3.12.13: `--quick` exit 0, `ALL CHECKS PASS (20 checks)`; full mode
exit 0, 20/20, 0.59 s wall. `KSEM = 12 if arguments.quick else 18` and
`for s in range(1 << k)` confirm the full-mode sweep exhausts every class
mod 2^18 for the four rigs. Output logged at grading time (rerun only; no
files written by the program).

### 3.2 Re-derivation of the two most load-bearing steps

**(A) Step 3, the case analysis that produces M_0 and M_1.** Let w be a
length-j survivor with a_j = nu_m(j) + e, e >= 0, and append x in {0, 1}.
Then a_{j+1} = a_j + x, and the level-(j+1) condition a_{j+1} >= nu_m(j+1)
= nu_m(j) + s_{j+1} reads e + x >= s_{j+1}, with new excess
e' = e + x - s_{j+1}. If s_{j+1} = 0: x = 0 gives e' = e, x = 1 gives
e' = e + 1, both always allowed, so g_{j+1}(e') = g_j(e') + g_j(e' - 1):
M_0. If s_{j+1} = 1: x = 1 gives e' = e, always allowed; x = 0 gives
e' = e - 1, allowed iff e >= 1; so g_{j+1}(e') = g_j(e') + g_j(e' + 1): M_1,
with the e = 0, x = 0 extension dying. Completeness (Step 2): survival
through j + 1 is the conjunction of the level-i conditions for i <= j + 1,
so every length-(j+1) survivor extends a length-j survivor, and the census
at j + 1 is a function of the census at j and the appended letter alone.
Base: nu_m(1) = 1 because m^0 = 1 <= 2 < m; the word "1" has a_1 = 1,
excess 0, and survives (m > 2); the word "0" has m^0 = 1, not > 2, and
dies; so g_1 = (1, 0, ...). The two matrices mention neither m nor j nor
b. Clause (ii) follows. The reviewer's legs 4-6 and my check (2) below
confirm the recursion against raw enumeration.

**(B) Step 4, the encoding bridge over Z.** Fix odd m >= 3 and odd b; T is
integer-valued on all of Z because mn + b is even for odd n. Claim: for all
n, t in Z and j >= 0, T^j(n + 2^j t) = T^j(n) + m^{a_j} t, where a_j is the
number of odd entries among n, T(n), ..., T^{j-1}(n), and the first j
parities of n and n + 2^j t agree. Induction on i <= j with invariant
T^i(n + 2^j t) = T^i(n) + 2^{j-i} m^{a_i} t. At i = 0 it is the hypothesis.
For i < j the difference is a multiple of 2^{j-i} with j - i >= 1, so the
two i-th iterates have the same parity. Even case: halving both sides gives
T^{i+1}(n) + 2^{j-i-1} m^{a_i} t with a_{i+1} = a_i. Odd case:
(m(T^i(n) + 2^{j-i} m^{a_i} t) + b)/2 = T^{i+1}(n) + 2^{j-i-1} m^{a_i + 1} t
with a_{i+1} = a_i + 1. Every step is an exact integer identity with no
magnitude comparison and no sign assumption, so the identity holds on all
of Z including n <= 0. Consequences: (1) n == n' (mod 2^k) gives the same
first k parities, so the length-k word is a class function mod 2^k; (2)
with t = 1 and m^{a_j} odd, T^j(n) and T^j(n + 2^j) have opposite parity, so
the two lifts of a class mod 2^j to classes mod 2^{j+1} have words that
agree in the first j letters and differ in the (j+1)-th; (3) injectivity by
induction on k: at k = 1 the classes 0 and 1 have words 0 and 1; if two
classes mod 2^{k+1} differ mod 2^k their length-k prefixes differ by the
induction hypothesis, otherwise they are the two lifts of one class and (2)
separates them; (4) an injection between two sets of size 2^k is a
bijection. Never-dipped classes are defined in the statement as those whose
word survives through level k, so they biject with the surviving words and
number sum_e g_k(e) = N_m(k). b appears in no survival condition, so the
count is the same for every odd b. Clause (iii) follows. My check (1)
below tests the lift identity itself by machine on random n of both signs;
neither the author nor the reviewer had done so.

**Spot check of Step 1.** With A = nu_m(j) >= 1 for j >= 1: if
m^A > 2^{j+1} then nu_m(j+1) = A (any a with m^a > 2^{j+1} has m^a > 2^j,
so a >= A); otherwise m^A < 2^{j+1} (equality impossible, m^A odd) and
m^{A+1} >= 3 m^A > 3 * 2^j > 2^{j+1}, so nu_m(j+1) = A + 1. Hence
s_{j+1} in {0, 1}, s_{j+1} = 1 iff m^A in (2^j, 2^{j+1}), and a second
power in that interval would have ratio >= m >= 3 > 2 to the first, so the
power is unique. Since m^a = 2^j never holds for j >= 1, nu_m(j) =
floor(j log_m 2) + 1 and s_{j+1} = floor((j+1) theta) - floor(j theta),
the characteristic word of the irrational slope theta = log_m 2 in (0, 1).
Clause (i) holds; the reviewer's Finding 1 (the Sturmian designation
silently consumes irrationality, which the closing Remark says is unused)
is an accurate wording observation and not a mathematical defect.

### 3.3 Grader's own checks

`grader_check.py`, beside this grade (exact integers; log at
`grader_check.log`), written from the statement and proof without reusing
the author's or the reviewer's code, and using a different bit order and a
different survival-count primitive from both:

1. The lift identity T^j(n + 2^j t) = T^j(n) + m^{a_j} t, agreement of the
   first j letters, and opposite (j+1)-th parity for odd t, on 3000 random
   tuples with odd m in [3, 61], odd b in [-61, 61], j <= 40, |n| up to
   10^30 of either sign, |t| up to 10^12. Held.
2. For m in {3, 5, 7, 9, 11, 13} and j <= 13: the from-scratch census by
   the literal predicate (no nu) equals the M_0/M_1 recursion applied as an
   infinite vector; top entry 1 at e = j - nu_m(j); support in
   [0, j - nu_m(j)]; the sum identity at every level. Held.
3. Clause (iii) from definitions on Z for four rigs the reviewer did not
   run, (7, -5), (13, +1), (3, +5), (15, -7), at k = 12 with representatives
   s - 7 * 2^12 (negative) and s + 2^12: class function, 2^12 distinct
   words, and the never-dipped census at every level equals the number of
   length-12 words whose length-j prefix survives (N_7(12) = 1322,
   N_13(12) = N_15(12) = 1729, N_3(12) = 226). Held.
4. Clause (i) at m = 3 and m = 1001 for j <= 400: steps in {0, 1}, exactly
   one power in the interval iff the step is 1, nu_m(j) = floor(j theta) + 1,
   no collision m^a = 2^j. Held.

Disclosure: my first run of check 3 reported four failures. The cause was
a grader-side comparison error (my brute-force count already carried the
factor 2^(k-j), and the comparison multiplied by it again). I corrected the
comparison, split the three sub-conditions in the printed line, and reran;
all four rigs pass on each sub-condition. The claim was never in question;
I record the false alarm so the log is honest.

### 3.4 The reviewer's legs, reread and rerun

I read `attack_nu.py`, `attack_words.py`, `attack_classes.py` and
`mutants/make_and_run.py`. They are structurally different from the
author's routes as the report claims: nu by binary search on the literal
big-integer predicate against the author's power loop; the cocycle carried
in a deficit coordinate as a dict against the author's excess tuple; raw
enumeration of all 2^j words under the literal predicate with no nu; and an
own T_{m,b} on all of Z with negative and random lifts against the author's
`t_step`, which raises `ValueError` for n <= 0 (confirmed at
`tools/core/maps.py` lines 115-116) and therefore cannot touch negative
representatives. Rerun from a grader copy at grading time: leg 1 exit 0,
ALL OK (10 checks); leg
2 at j <= 18 exit 0, ALL OK (6 checks); leg 3 at k = 18 exit 0, ALL OK (24
checks, 5.0 s); the six data files N_m.txt and g_m.txt regenerated
byte-identical to the reviewer's. The mutant harness reproduces the
reviewer's detection pattern exactly: M1-M4, M6, M7 detected (exit 1);
M5, M8-M12 pass. The reviewer's stated reason for the M5 and M11 passes is
correct: leg D compares only the census N_m(j) 2^{k-j}, and any bijective
class-to-word encoder composed with any letter relabelling reproduces that
census.

### 3.5 Assessment of the reviewer's findings

Findings 1-6 are accurately stated and correctly graded as not
load-bearing. Finding 2 (leg D is count-only) is confirmed by section 3.4
and bounds the author evidence, not the claim, whose bijection the proof
carries and the reviewer's leg 3 and my check 3 assert directly. Findings
3, 5 and 6 are wording and ordering remarks I confirmed against the files.
Finding 4 is ruled in section 4. No finding exhibits a counterexample, a
false clause, or an unproved load-bearing step, and my independent checks
found none either.

## 4. Ruling on part (e): L21

The proof cites L21 once, in Step 4, as the source of the term
"never-dipped" ("the survival condition of the statement, per L21"). L47's
statement defines never-dipped classes inline ("those whose word survives
through level k") and defines survival itself. That definition is
well-formed with no appeal to any assertion of L21, and it agrees with
L21's own definition specialized to (3, +1). No theorem clause of L21 is
consumed: nonemptiness, the all-ones word, the first-dip structure and the
multiplier-only remark are each re-proved inside L47 for general m. L21 is
scoped to (3, +1) on Z_{>= 1} and could not ground an all-(m, b), all-Z
statement in any case. **Ruling: L21 is terminology and definitional
material, not an (e) citation; part (e) passes.** The `depends_on: [L21]`
declaration over-declares relative to what the proof consumes; it is a card
metadata matter handled at filing (condition 4), not a mathematical or
review defect. The live ledger at `c031baa02` reads L47 proved / 0 and L21
proved / 0 with no stale marks, as the report recorded.

## 5. Grader's additional observations (not defects in the review)

- The card body's Standing paragraph, which the reviewer did not read,
  describes an earlier fresh-context review and says in full that no
  report, grade or record of it is retained and that it warrants no tier.
  That sentence is honest at `c031baa02`; once this record is filed it is
  superseded and must be rewritten (condition 3).
- The report and this grade cite machine-local absolute paths (a worktree
  and a scratchpad). Under the self-containment convention these are
  scrubbed at filing in favor of the subject revision and
  repository-relative paths (condition 2).
- The reviewer's independent code lives only in scratch. A scratch-only
  implementation does not satisfy the recomputation requirement; the four
  scripts must be filed with the record (condition 1).
- Downstream note, for the integrator only: the L115 second-review record
  in this tree reads WITHHELD on part (e) with L47 among the tier-0 rows it
  named. This grade changes L47's standing, not L115's; any re-reading of
  L115's (e) belongs to L115's own filing.

## 6. Grade

**PASS.** The report meets the contract in every part, its independence
record qualifies it, and its verdict **refutation-failed** is warranted by
what I checked: the two load-bearing steps re-derived by hand, the author
evidence rerun green in both modes, the reviewer's four legs rerun green
with identical data, and my own from-definitions checks on Z, on the
recursion, and on the driving word, all held. **Tier 1 is accepted by this
grade.**

## 7. Conditions at filing

1. **File the record under the claim's verification home.** Under
   `collatz/theory/models_computation/L47_survival_sturmian_cocycle/evidence/verify/`
   (one folder for this review, e.g. `refutation_review_c031baa02/`): the
   reviewer's `report.md`, this `grade.md`, the reviewer's four scripts
   `attack_nu.py`, `attack_words.py`, `attack_classes.py` and
   `mutants/make_and_run.py` with their recorded outputs, and the grader's
   `grader_check.py` with `grader_check.log`. The data files N_m.txt and
   g_m.txt are regenerated by `attack_nu.py` and may be omitted. Rerun
   instructions become repository-relative: the scripts already take the
   work directory and repository root as arguments, and the mutant script
   must read the committed `evidence/main.py` instead of a scratch copy —
   a mechanical path change that leaves every check untouched and is
   visible in version control. Regenerate the wiki index rows; do not hand
   edit them.
2. **Scrub machine-local paths and keep role-and-model attribution only.**
   Replace the worktree and scratchpad paths in the filed copies of the
   report and of this grade with the subject revision `c031baa02` and
   repository-relative paths; keep the subject revision, paths, scope,
   dates and verdict unchanged. Update the `name` field of this file to
   its filed path.
3. **Reconcile the card.** Set `tier: 1` citing this grade (the card
   asserts no tier of its own); name the reviewer and the grader by role
   and model; rewrite the Standing paragraph describing the earlier
   unretained review and the Roadmap tier-1 item; state that the tier
   applies to the statement, proof and evidence as they stand at
   `c031baa02`. Then `collatz ledger`, wiki update and lint on all three
   roots, and the repository gate.
4. **Part (e) at filing.** Re-read the live L21 and L47 rows and record
   the reading on the filing page. The acceptance holds under the ruling
   in section 4 whatever L21's tier, because the proof consumes nothing of
   L21. Either keep `depends_on: [L21]` as a conservative lineage
   declaration and add one Standing sentence saying L21 is cited as
   terminology only and is not a load-bearing premise, or drop the
   declaration; the mathematics is unchanged either way. Do not edit
   `_proof.md` at filing: the reviewed text is the current text, and a
   wording change (such as "per L21" to "as defined in the statement")
   would make the standing line have to say that the proof text differs
   from the reviewed text.
5. **Scope of the acceptance.** Any later change to the statement field,
   `_proof.md` or `evidence/main.py` beyond mechanical path maintenance is
   an unreviewed change for its own scope and returns that surface to
   author standing until re-verified; the filed record stays about
   `c031baa02`.

This grade applies to the report bytes at the path named above and to the
subject at revision `c031baa02` as read on 2026-09-18 (UTC).
