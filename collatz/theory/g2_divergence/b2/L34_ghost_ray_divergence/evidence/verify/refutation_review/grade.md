---
name: theory/g2_divergence/b2/L34_ghost_ray_divergence/evidence/verify/refutation_review/grade
title: 'Grade: L34 (ghost-ray divergence), refutation-charge whole-claim review'
desc: |
  Grade of the L34 refutation-charge whole-claim review as of 2026-09-18
  by a separate fresh-context session (Claude Fable 5.1): contract and
  independence checks, the part-(a) budgets at every N to 10^7 and the
  non-uniformity argument re-derived, reruns of the author evidence and
  the reviewer's leg, the planted-control diffs verified and P5 rerun, the
  grader's spot check and the live dependency reading; grade PASS, verdict
  refutation-failed warranted, tier 1 asserted with three conditions.
tags: []
sources: []
created: 2026-09-18T21:15:24Z
updated: 2026-09-18T21:15:24Z
---

# Grade: L34 (ghost-ray divergence), refutation-charge whole-claim review

***

Grader: separately spawned fresh-context session, Claude Fable 5.1. Distinct
from the author and from the reviewer; given only this grading assignment.

## Subject and inputs

- **Subject:** the paths below as of 2026-09-18T14:25:53Z, read from the
  read-only review worktree, which held the repository as it stood on
  that date. Nothing under the worktree or under the main checkout was
  edited.
- **Subject paths (repository-relative):**
  `collatz/theory/g2_divergence/b2/L34_ghost_ray_divergence/_index.md`
  (the `statement:` field only), `.../_proof.md`, `.../evidence/_index.md`,
  `.../evidence/main.py`; premise statement fields of
  `collatz/theory/g2_divergence/b2/L32_class_a_statistics/_index.md` and
  `collatz/theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/_index.md`;
  the rows of `collatz/standing.md` for L32 and L33 as of
  2026-09-18T14:25:53Z. The report writes these paths in the `theory/...` form
  the files use to name themselves (relative to the `collatz/` wiki root); the
  full paths are as listed here. This is a spelling difference, not an
  identification defect.
- **Report graded:** `report.md` in this folder (in the reviewer's scratch
  folder at grading time), with the reviewer's independent leg beside it
  (at grading time under `work/` there; filed here with `planted/` kept
  as a subfolder): `independent_checks.py`, `independent_checks.out`,
  `planted/`, `planted_controls.md`.
- **Extraction checked:** the frozen extraction folder in scratch (not
  filed). I diffed its `_proof.md`, `evidence/_index.md` and
  `evidence/main.py` against the committed files of 2026-09-18T14:25:53Z:
  byte-identical. The statement body in `statement.md` is identical to
  the card's `statement:` field after removing the YAML indent. The
  `standing_rows.md` rows match `collatz/standing.md` as of
  2026-09-18T14:25:53Z. The premise statement files match
  the L32 and L33 `statement:` fields as of 2026-09-18T14:25:53Z.
- **Law read:** `wiki/verification.md` (whole page, in particular
  "Independence and the assignment", "Report contract", "Grading and claim
  standing", the audit checklist and the Collatz-specific item) and
  `wiki/anatomy.md` "Tiers", both as of 2026-09-18T14:25:53Z.
- **Grader's own code:** `grader_spotcheck.py` beside this grade (at grading
  time in a scratch `grader_run/` folder) with its output
  `grader_spotcheck.out` (standard library only, about 35 s wall; exit 0
  iff every check passes; rerun from the repository root with
  `python3 collatz/theory/g2_divergence/b2/L34_ghost_ray_divergence/evidence/verify/refutation_review/grader_spotcheck.py`).
  The author's program was rerun from `evidence/main.py` as it stood on
  2026-09-18T14:25:53Z, copied to `grader_run/main.py`, with
  `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<worktree> python3 main.py [--quick]`
  (`<worktree>` the read-only review worktree of the repository as it stood
  on 2026-09-18T14:25:53Z).

## Grade

**PASS.**

The report meets the full report contract, its independence record is
clean, and its verdict **refutation-failed** is warranted by what I checked
independently below. No finding in the report, and none of mine, is a
defect in the frozen statement or in the supplied proof.

## (1) Contract check

Every required part is present and identifiable:

- **Subject block** (report "Subject"): reviewer role and model; frozen
  revision as full and short hash with the worktree resolution; the
  extraction folder and its exact contents; the repository-relative paths
  (in the `theory/...` spelling noted above); the exact claim scope
  (whole statement field, parts (a)-(d), the closing map bracket, no
  separate Conventions or Scope paragraph); the law pages and the two
  `tools` modules read; the explicit not-read list; the location of the
  independent reasoning and code with rerun instructions and the verbatim
  author rerun line with its results.
- **Independence section**: separation from authorship, allowed versus
  actually read material, frozen subject unchanged (commit resolves, `tools`
  clean), no messages, no delegation, no sub-agents, no tree search, and a
  disclosure of what the commissioning text contained.
- **Attacks**: eleven named attacks, each with its outcome ("Attacks run").
- **(a) Restatement**: in the reviewer's own words, with the class
  definition, all of Ax1-Ax3's quantifiers and ranges, the construction of
  S\*, parts (a)-(d) and the map-bracket convention preserved.
- **(b) Checklist verdicts**: an explicit verdict on each of the seven
  canonical failure modes, on each of the twelve named patterns
  (model-class transport, uniformity from finitely many instances, extremal
  claims in own units, consequence sentences, carried hypotheses,
  composition inherits premises, reproducibility notes, verifier quotations,
  verdict words in full, certified-bracket functions, decorative harness
  legs, cache-reading gates), on the Collatz-specific 2-adic conjugacy item,
  and a line on the two neighbouring disciplines. Inapplicable items are
  marked as such, not skipped.
- **(c) Weakest steps**: three, re-derived.
- **(d) Strongest attack**: the non-uniformity sentence of (d), with the
  mechanism, the witnesses and why it failed; two further serious attacks.
- **(e) Dependencies**: a table of L32, L33 and the undeclared, proof-cited
  L35 with role, status, tier and stale mark; the reading used (frozen rows
  as of 2026-09-18T14:25:53Z) recorded, and the live check handed to the
  grader.
- **Numbered findings**: five, each classed by weight.
- **Verdict**: `refutation-failed`, spelled in full.
- **Limitations**: present and specific.

**Consumed-row list (assignment item 2).** I enumerated every claim id in
the frozen statement and proof: L32 (definitional source and the theorems
(i)-(ii) used in part (c)), L33 (Lemma M, j = 1, b = +1, used in the Ax3
integer part of (a) and (d)), L34 (self), and L35, which appears only at
lines 239 and 242 of `_proof.md`, inside "Honesty notes", as context for
why the ghost shape dies in Level-M systems. No step of parts (a)-(d)
invokes L35, so it is not an (e) citation; its tier 0 does not fail the
audit. The extraction supplied all four rows (L35 flagged as undeclared).
There is no omitted consumed row and no assignment defect to resolve.

## (2) Independence check

- **Read set.** The report's disclosed reading is exactly the commissioned
  set: the extraction folder, the two law pages, and the two `tools`
  modules `main.py` imports (`tools/__init__.py`, `tools/core/harness.py`;
  I confirmed those are the only `tools` symbols `main.py` uses). It
  states that no file under the main checkout was opened, no tree search
  was run, and the card body (Standing, Status, History,
  Roadmap, front-matter tier), other cards, research pages, any
  `evidence/verify/`, reviews, grades and the live ledger were not read.
- **Content test.** I looked for anything in the report that could only
  have come from excluded material. Every fact it uses is traceable to the
  allowed set: L35's `depends_on` and its context-only role come from the
  extraction's `L35_statement.md` header and the proof's Honesty notes; the
  research door is named in the proof; the phrase "below 10^4" comes from
  the evidence index; the absence of a Conventions paragraph is recorded in
  `statement.md`. The report contains no sibling verdicts, no author
  narrative, and no fact about the card's standing text. Nothing points to
  excluded material.
- **Disclosed exposure.** The report discloses that the commissioning text
  listed attack surfaces (1)-(10) and two preparer-recorded facts about the
  evidence (exit 0, 18 checks, about 0.05 s; the 3,689 recount target).
  Ruling: immaterial. These are reproducibility notes of the frozen subject
  itself (3,689 and the runtime appear in the evidence index and `main.py`
  docstring; the check count is the program's own output), not author
  advocacy or sibling verdicts, and the report re-derived each rather than
  relying on it. The attack surfaces are the assignment's charge, not
  contamination. No attack's direction and no part of the verdict could
  only have followed from them.
- **Delegation and messages.** None, by the report's own record; no
  sub-agents; the only inbound text was the commissioning task.
- **Frozen subject unchanged.** The worktree held the repository as it
  stood on 2026-09-18T14:25:53Z, with
  `collatz/theory/g2_divergence/b2/L34_ghost_ray_divergence` and `tools`
  unchanged against it; the extraction bytes are identical to the
  committed bytes (see Subject). The subject paths were also unchanged
  between the trees as they stood on 2026-09-18T14:25:53Z and on
  2026-09-18T19:46:23Z (the live main checkout).

## (3) Mathematical check

I did not take the verdict on trust. I reran the evidence program, reran
the reviewer's leg, and re-derived the two most load-bearing steps of the
proof by routes distinct from both the author's code and the reviewer's.

**Evidence program (author's).** From the frozen bytes: `--quick` gives
exit 0, `ALL CHECKS PASS (18 checks)`; default gives exit 0,
`ALL CHECKS PASS (19 checks)`. Wall time on this host was about 0.95 s in
both modes (Python 3.13.12; interpreter start and the `tools` import
dominate), against the index's "~0.05 s / ~0.3 s" and the reviewer's
0.24 s. Not load-bearing; consistent with the reviewer's Finding 5.

**Reviewer's leg.** `independent_checks.py` reran with exit 0 and output
byte-identical to the filed `independent_checks.out`. I read the code: it
does what the report says (ceilings by `-((-3e)//2)`, a fixed analytic
step horizon for the recount, brute-force Ax3 over all N <= 16,384 and all
words from the integer orbits, the Terras bijection to k = 12, jump-point
scans to 10^40 and 10^30, dip recurrences on five zeros-first words, and
breach witnesses on words the author did not use). I verified the eight
planted-control diffs against the extraction's `main.py` and reran P5: it
still passes, exactly as Finding 3 reports.

**Step A re-derived: part (a), the S\* budgets (Ax1 with C0 = 10, Ax3 with
C2 = 12).** In my own words: d_{i+1} = ceil(3 d_i / 2) >= (3/2) d_i >=
(5/4) d_i and d_0 = 4 give d_i >= 4 (5/4)^i, so d_i <= N forces
i <= ln(N/4)/ln(5/4) and the ghost count is at most that plus one. The
constant 1/ln(5/4) <= 4.5 is equivalent to (5/4)^9 >= e^2; I checked it
with Fractions against a third rational bound e < 2.718281828459
((5/4)^9 = 7.45058 > 7.38906). The function 2 sqrt N - ln N - 2 vanishes at
N = 1 and has derivative (sqrt N - 1)/N >= 0 on [1, oo), so
4.5 ln N + 1 <= 9 sqrt N - 8 <= 9 sqrt N. Ax2 errors are 0 or 1/2 on the
integers and 0 or 1/2 on the ray (2 d_{i+1} - 3 d_i in {0, 1}, checked
exactly). For Ax3 the ghost part is zero unless w = 1^k and otherwise at
most the ghost count; the integer part is one residue class mod 2^k
because the shortcut map's V_k is a bijection on residues (I checked the
bijection for k <= 10), so |count_Z(w, N) - N/2^k| < 1 <= 3, and Lemma M's
bound of 3 is safe. Total 3 + 9 sqrt N <= 12 sqrt N for N >= 1. My
program checked Ax1 (ghosts <= 10 sqrt N) and the Ax3 total
(3 + ghosts <= 12 sqrt N) at every integer N in [1, 10^7] with a running
counter, and the pre-(E2) chain (i + 1 <= 4.5 ln d_i + 1) at every ghost
size. All hold; the supremum of ghosts^2/N is 25/21 at N = 21, matching
the reviewer. **Step held.**

**Step B re-derived: part (d), "no constants uniform in u are possible".**
For u = 0^(p-a) 1^a with r = 3^a 2^(-p) > 1, let m_t be the value after
block t's zero run. Up run: v_{j+1} = ceil(3 v_j / 2) <= (3 v_j + 1)/2, and
v_j <= (3/2)^j (m_t + 1) - 1 propagates because
(3/2)((3/2)^j (m_t + 1) - 1) + 1/2 = (3/2)^{j+1} (m_t + 1) - 1. Down run:
w_{j+1} <= w_j / 2 + 1/2 gives w_j <= w_0 / 2^j + 1 - 2^{-j}. Together
m_{t+1} <= r (m_t + 1) - 2^{-(p-a)} + 1 <= r (m_t + 1) + 1, and m_0 <= 4
since halvings never increase. With K_u = (r + 1)/(r - 1) the recurrence
gives m_t + K_u <= (4 + K_u) r^t. At N = ceil(e (4 + K_u)) every t with
r^t <= e has m_t <= N, and these are floor(1/ln r) + 1 > 1/ln r >= 1/(r - 1)
distinct ray points. For r - 1 <= 1/4, N <= e (5 + 2/(r - 1)) + 1 <=
(3.65 + 5.44)/(r - 1) < 10/(r - 1), so the count exceeds C0 sqrt N as soon
as 1/(r - 1) >= C0 sqrt(10/(r - 1)), i.e. r - 1 <= 1/(10 C0^2), and such
words exist for every C0 because log2 3 is irrational (r - 1 can be made
arbitrarily small and positive). My program checked the recurrence and the
drift bound exactly on a word neither author nor reviewer used (0^4 1^7,
r = 2187/2048, 400 blocks), on 0^389 1^665 over a fresh block range, and on
0^7 1^12 over 1000 blocks; confirmed 1 < 3^665/2^1054 < 1 + 1/1000 (the
proof's sufficient condition for C0 = 10); and computed the exact total
ghost count of 0^31 1^53 at the proof's N = 2615 by the horizon rule: 5378
points against 60 sqrt N = 3068, so the (60, 1, 60) and (10, 1, 12) budgets
are both breached, and the reviewer's prefix lower bound (5378 in 4000
blocks) was in fact the full count. **Step held.**

**Other spot checks.** The 3,689-point count for u = 0^7 1^12 at N = 10^4
was reproduced by a third route (an oversized fixed run of 3000 blocks with
the assertion that blocks 1000-2999 contribute nothing). The (1, 1, 0)
instance's three budgets (51 sqrt N + 3, 60 sqrt N, and 3 + count <=
60 sqrt N) hold at every integer N in [1, 10^6], and e1, e2 exceed the
block start with the next start >= 9/8 of it over 500 blocks; (9/8)^17 >=
e^2 holds with my e bound ((9/8)^17 = 7.40616). Part (b) and the logical
form of part (c) I checked by reading: G is an infinite set of points with
s(T^m g_i) = d_{i+m} -> oo and V_k(g_i) = 1^k; a statement true in every
member of A is true in S\*, and "the divergent set is empty" is false
there, so no such statement entails it; the genuine map is a member by
L33's map bracket and Lemma M, and L32(i)-(ii) hold in S\* because L32
asserts them for every member "from Ax1-Ax3 alone". The proof consumes
from L32 and L33 exactly what their statement fields assert.

**On the reviewer's findings.** I agree with the classification of all
five. Finding 1 is real but presentational: the statement's "so" attaches
the true, proved conclusion "no constants uniform in u are possible" to
the blow-up of the upper-bound constant p / log r, which by itself does not
imply it (the general lower bound's threshold 4 + D_u, with
D_u = p (3/2)^a / (r - 1), is far too large to produce a breach; the breach
comes from the zeros-first dip argument with the much smaller 4 + K_u).
Under "consequence sentences are claim surfaces" the sentence was attacked
on its own and is true, so the statement is not refuted and the proof is
complete. Findings 2 (a negative intermediate at tiny N behind a correct
final bound) and 3 (leg 3's sweep misses the supremum at N = 21, so the
constant 10 is carried by the analytic argument, not by that leg) are
accurate; Findings 4 and 5 are informational. I did not recheck the
reviewer's informational figure "first breaching N = 8" for 0^7 1^12.

## (4) Verdict on the grade

PASS. The contract is met in full, independence is established by the
report's own disclosures and by the content test, and the verdict
refutation-failed is warranted: the two load-bearing steps I re-derived
hold, the evidence reproduces, the reviewer's leg reproduces, and no
finding touches the truth of any clause of the frozen statement or the
validity of the supplied proof.

## (5) Tier assertion

This is a refutation-charge whole-claim review with verdict
refutation-failed and grade PASS. Under `wiki/verification.md`
("Independence and the assignment": "For tier 1, a PASS grade on a
refutation-charge whole-claim review whose verdict is refutation-failed is
that acceptance") and `wiki/anatomy.md` "Tiers", **this PASS is the tier-1
acceptance of L34 as of 2026-09-18T14:25:53Z; I assert tier 1**, subject
to the conditions below. The card records the tier citing this grade and
asserts none of its own.

**Dependency standing at grading.** Load-bearing premises L32 and L33
stand at status proved, tier 1, with no stale mark, both in the frozen
rows as of 2026-09-18T14:25:53Z and in the live `collatz/lemmas.md`
and `collatz/standing.md` of the main checkout as of
2026-09-18T19:46:23Z (checked read-only). L35 is not a dependency (see
Contract check).

## Conditions

1. **Dependency standing at filing.** L32 and L33 must still stand at
   tier 1 with no `standing: stale` mark in the live ledger when this
   acceptance is filed. True as of 2026-09-18T19:46:23Z; the integrator
   re-confirms at filing. If either later falls to tier 0 for want of a
   retained record rather than by refutation, this acceptance stays in
   force and the card discloses the premise's live standing, per "Grading
   and claim standing".
2. **Durable record.** The acceptance is in force only once the record is
   filed under
   `collatz/theory/g2_divergence/b2/L34_ghost_ray_divergence/evidence/verify/`:
   the report, the reviewer's independent leg (`independent_checks.py`,
   its output, and the planted-controls record) so that the computational
   verification is not scratch-only, and this grade. The record identifies
   its subject by date (2026-09-18T14:25:53Z) and the paths above and lists no
   per-file hashes. Machine-local scratch paths inside the filed copies
   are replaced by repository-relative ones (mechanical path maintenance;
   the checks and subject are unchanged). The report and this grade already
   name reviewer and grader by role and model only; keep it so.
3. **Card reconciliation.** In the same change, the card's Standing
   paragraph and Roadmap are reconciled: the tier-1 line cites this grade
   and the reviewer's verdict by role; the existing paragraph describing an
   earlier, unfiled review (accurate as of 2026-09-18T14:25:53Z, when no
   `evidence/verify/` folder existed) and the Roadmap item "Tier 1 needs a
   retained record" are updated so that no verifier quotation on the card
   misstates the filed record. The integrator supplies no tier assertion of
   their own.

## Recommendations (not conditions)

- Finding 1: a later, separately recorded edit could replace the "so" in
  statement (d) with wording that names the actual mechanism (for example
  "and, by the dips of zeros-first words, no constants uniform in u are
  possible"). Any such edit changes the statement bytes after acceptance;
  the card's standing line must then say that the current text is not the
  reviewed text, or the change must be reviewed on its own.
- Finding 3: leg 3 of `main.py` would test the constant 10 with teeth if
  it checked the budgets at every ghost size d_i (the jump points) rather
  than on a sweep; at present the constant is carried by the analytic
  proof and by the reviewer's and grader's jump-point and all-N checks.
- Finding 5: the evidence index's runtime figures are optimistic on
  current hosts (0.24 s and 0.95 s measured against "~0.05 s"); the
  "about" wording covers it, but the figures could be refreshed.
