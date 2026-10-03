---
name: theory/g2_divergence/b2/L34_ghost_ray_divergence/evidence/verify/refutation_review
desc: |
  Independent refutation-charge whole-claim review of L34 as of
  2026-09-18T14:25:53Z: the reviewer's report (verdict
  refutation-failed; five findings, none load-bearing, none applied)
  and the separate grader's grade (PASS; the tier-1 acceptance, under
  three conditions), both by fresh-context sessions identified by role
  and model, with the reviewer's program, eight planted controls and
  outputs, and the grader's spot check; the record L34's tier 1 cites.
tags: []
sources: []
created: 2026-09-18T21:15:24Z
updated: 2026-10-03T01:59:45Z
---

# theory/g2_divergence/b2/L34_ghost_ray_divergence/evidence/verify/refutation_review

[[theory/g2_divergence/b2/L34_ghost_ray_divergence/evidence/verify/_index|..]]

[[theory/g2_divergence/b2/L34_ghost_ray_divergence/evidence/verify/refutation_review/grade|grade]]: Grade of the L34 refutation-charge whole-claim review as of 2026-09-18
by a separate fresh-context session (Claude Fable 5.1): contract and
independence checks, the part-(a) budgets at every N to 10^7 and the
non-uniformity argument re-derived, reruns of the author evidence and
the reviewer's leg, the planted-control diffs verified and P5 rerun, the
grader's spot check and the live dependency reading; grade PASS, verdict
refutation-failed warranted, tier 1 asserted with three conditions.

[[theory/g2_divergence/b2/L34_ghost_ray_divergence/evidence/verify/refutation_review/grader_spotcheck.out|grader_spotcheck.out]]: ...

[[theory/g2_divergence/b2/L34_ghost_ray_divergence/evidence/verify/refutation_review/grader_spotcheck.py|grader_spotcheck.py]]: ...

[[theory/g2_divergence/b2/L34_ghost_ray_divergence/evidence/verify/refutation_review/independent_checks.out|independent_checks.out]]: ...

[[theory/g2_divergence/b2/L34_ghost_ray_divergence/evidence/verify/refutation_review/independent_checks.py|independent_checks.py]]: ...

[[theory/g2_divergence/b2/L34_ghost_ray_divergence/evidence/verify/refutation_review/planted/_index|planted/]]: The reviewer's eight planted controls for L34 as of 2026-09-18:
main_P1.py to main_P8.py, each a full copy of the author's
evidence/main.py with one line changed, and out_P1.txt to out_P8.txt,
their outputs with --quick; seven fail as they should and P5 (part-(a)
ghost budget lowered from 9 sqrt N to 1 sqrt N) still passes, the
reviewer's Finding 3.

[[theory/g2_divergence/b2/L34_ghost_ray_divergence/evidence/verify/refutation_review/planted_controls|planted_controls]]: The reviewer's planted-controls record for L34 as of 2026-09-18: for
each of the eight one-line mutations of a copy of the author's
evidence/main.py (P1 to P8), the changed line before and after, the exit
code and the failing checks; P5 exits 0 (Finding 3).

[[theory/g2_divergence/b2/L34_ghost_ray_divergence/evidence/verify/refutation_review/report|report]]: Refutation-charge whole-claim review of L34 as of 2026-09-18 by a
fresh-context session (Claude Fable 5.1): the part-(a) budgets by the
certificate route and at every jump point to 10^40, Ax3 brute-forced from
the integer orbits without Lemma M, part (d)'s count and non-uniformity
chain re-derived with breaches at the proof's own N on fresh words, the
3,689 recount by a fixed horizon, eleven attacks, eight planted controls;
verdict refutation-failed, five findings, none load-bearing.

***

**Subject.** L34 as of 2026-09-18T14:25:53Z, read from a frozen extraction
of these paths: the `statement:` field of
`collatz/theory/g2_divergence/b2/L34_ghost_ray_divergence/_index.md` (the
card carries no Conventions or Scope paragraph), `_proof.md`,
`evidence/_index.md` and `evidence/main.py`; the premise statement fields
of `collatz/theory/g2_divergence/b2/L32_class_a_statistics/_index.md` and
`collatz/theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/_index.md`
and, flagged as undeclared and proof-cited, of
`collatz/theory/g2_divergence/b2/L35_periodic_itinerary_rigidity/_index.md`;
and the L32, L33 and L35 rows of `collatz/standing.md` as of
2026-09-18T14:25:53Z. Also read, in a read-only worktree at that revision:
`wiki/verification.md` (whole page), the Tiers section of `wiki/anatomy.md`,
`tools/__init__.py` and `tools/core/harness.py` (the only `tools` symbols
the evidence imports). The grader diffed the extraction's `_proof.md`,
`evidence/_index.md` and `evidence/main.py` against the committed files of
2026-09-18T14:25:53Z (byte-identical), the statement body against
the card's `statement:` field and the standing rows against
`collatz/standing.md` as of that date. The extraction is not retained; the
subject is the named paths as they stood on 2026-09-18T14:25:53Z. No
`evidence/verify/` existed on that date and the evidence index recounted
no earlier review. The reviewer did not read the card body (Significance,
the witness and robustness paragraphs, How to verify, Standing, Roadmap, the
front-matter tier), any other card, any research page, any review or
grade, `collatz/lemmas.md` or the live ledger, and ran no tree search.

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable
5.1; `report.md`) ran eleven attacks and returned **refutation-failed** on
the whole statement, parts (a)-(d) with the map bracket. The part-(a)
budgets were re-derived by the certificate route (d_i >= 4 (5/4)^i, (E1)
checked exactly against a rational bound on e different from the
author's, (E2) by the derivative argument) and checked at every jump
point of the ghost count to 10^40, where count^2/N has supremum 25/21 at
N = 21 (count <= 1.0911 sqrt N against the budget 10); Ax3 was split into
the ghost part (the ghost count at w = 1^k, zero otherwise) and the
integer part, the latter confirmed without Lemma M by the Terras
bijection to k = 12 and brute-forced from the integer orbits for every N
in [4, 16384], every admissible k and every word (worst deviation
1.200 sqrt N against 12); Ax2 was checked exactly along the ray; the class
definition's side conditions, part (b) and the logical form of part (c)
were checked as written; part (d)'s divergence, upper count, cap and
Theta_u(log N) order and its non-uniformity chain (the up-run and
down-run additive bounds, m_(t+1) <= r (m_t + 1) + 1,
m_t <= (4 + K_u) r^t, the choice N = ceil(e (4 + K_u)), N <= 10/(r - 1))
were re-derived, the recurrences checked exactly on five zeros-first
words and the floor, cap and dip inequalities on six words, and explicit
breaches computed at the proof's own N on two words the author never
used (0^31 1^53: 5,378 ghost points of size <= 2,615 in the first 4,000
blocks against 60 sqrt N ~ 3,068; 0^389 1^665: 26,764 in the first 1,200
blocks against 10 sqrt N ~ 3,529, the proof's lower bound promising
22,907); the (1, 1, 0) instance was checked at every jump point to 10^30
(all three budgets; supremum of count^2/N is 32.67, count <= 5.72 sqrt N
against 60); the 0^7 1^12 counterexample was recounted by a fixed-horizon
route with a different ceiling primitive (exactly 3,689 points of size
<= 10^4, no point equal to 10^4, every cyclic phase between 3,664 and
3,696, first breach of the (10, 1, 12) Ax1 budget at N = 8); the evidence
program was rerun verbatim (exit 0, 18 checks with `--quick`, 19 without)
with eight planted controls on copies, seven failing as they should and
the corrupted-step guard raising rather than looping, one (P5) still
passing; and the premise fit was checked line by line against L32's and
L33's statement fields (L33(b), (c) and L35 consumed by no clause). Five
findings, none load-bearing and none a defect in any clause of the frozen
statement or in the supplied proof:

1. Minor, not load-bearing. Statement (d)'s connective "so no constants
   uniform in u are possible" attaches the non-uniformity to the
   unboundedness of an upper-bound constant, which does not by itself
   imply it; the conclusion is true and the proof establishes it by a
   separate lower-bound and breach argument (Theta_u(log N), and for
   every C0 an explicit breaching zeros-first word and N), re-derived and
   confirmed numerically. Suggested repair, outside the reviewer's remit:
   "and the count is Theta_u(log N), so ...", or "and, by the dips of
   zeros-first words, no constants uniform in u are possible".
2. Minor, not load-bearing. In the proof's part (d), Counting paragraph,
   the intermediate sentence "at most log(2^(p-a) N / 4) / log(3^a 2^(-p))
   + 1 such blocks" is negative when 2^(p-a) N < 4 (u = 1^p and N <= 3),
   where the true number is 0; the displayed final bound
   p log(2^(p-a) N)/log r + p is nonnegative and correct for every N >= 1.
3. Minor, evidence looseness, not load-bearing. Leg 3 of `main.py` checks
   the part-(a) ghost budget only at N in {1, 2, 3, 4, 10, 100, 10^4}
   (plus 10^6, 10^9, 10^12 in full mode), skipping the supremum at N = 21,
   so planted control P5, which lowers the budget from 9 sqrt N to
   1 sqrt N, still passes; the constant 10 is carried by the proof's
   analytic argument and by the reviewer's jump-point check to 10^40. The
   leg is a sanity check, not decoration; other mutations fail it. A
   tighter leg would check at every ghost size d_i.
4. Informational. Statement (d) does not state the ghost parity
   assignment or the phase (the first letter of u acts on e_0); both are
   the natural reading, spelled out in the proof and used by the evidence
   and the recount, and no clause depends on them.
5. Informational. The evidence index's "~0.05 s (--quick)" measured 0.24 s
   wall for the reviewer (interpreter start and the `tools` import
   dominate); the approximate wording covers it.

The grader (separately spawned fresh-context session, Claude Fable 5.1,
distinct from author and reviewer; `grade.md`) found every contract part
present and identifiable, enumerated the consumed rows from the frozen
bytes as L32, L33 and, context-only inside the Honesty notes, L35 (no
omitted row, no assignment defect), ran the content test for independence
and found every fact in the report traceable to the allowed set, ruled the
disclosed exposure immaterial (below), confirmed the frozen subject
unchanged, reran the author evidence (exit 0, 18 and 19 checks, about
0.95 s wall), reran the reviewer's leg (exit 0, output byte-identical to
`independent_checks.out`), verified the eight planted-control diffs
against the frozen `main.py` and reran P5 (still passing, as Finding 3
says), and re-derived the two most load-bearing steps by routes distinct
from both the author's and the reviewer's: the part-(a) budgets, with its
own program checking Ax1 and the Ax3 total at every integer N in
[1, 10^7] by a running counter and the pre-(E2) chain at every ghost
size (supremum 25/21 at N = 21, matching the reviewer), and the
non-uniformity of part (d), with the recurrence and drift checked exactly
on a word neither author nor reviewer used (0^4 1^7, 400 blocks), on
0^389 1^665 over a fresh block range and on 0^7 1^12 over 1,000 blocks,
the condition 1 < 3^665/2^1054 < 1 + 1/1000 confirmed, and the exact
total ghost count of 0^31 1^53 at the proof's N = 2,615 computed by the
horizon rule as 5,378 (so the reviewer's prefix bound was the full
count). It reproduced 3,689 by a third route (an oversized fixed run of
3,000 blocks with blocks 1,000-2,999 contributing nothing), checked the
(1, 1, 0) budgets at every integer N in [1, 10^6], and agreed with the
classification of all five findings. Grade **PASS**, the verdict
**refutation-failed** warranted: the tier-1 acceptance of the whole
statement as of 2026-09-18T14:25:53Z, applying to the statement field,
`_proof.md`, `evidence/_index.md` and `evidence/main.py` as they stood on
2026-09-18T14:25:53Z, under the three conditions below. No tier 2: L34 has
no Lean declaration and this was not a fidelity audit.

**Conditions.** The grade's three conditions and their standing at this
filing:

1. Dependency standing at filing: L32 and L33 must still stand at tier 1
   with no `standing: stale` mark in the live ledger when the acceptance
   is filed (true at the grader's live reading of 2026-09-18T19:46:23Z).
   Met: the live ledger at this filing reads L32 proved, tier 1, no stale
   mark and L33 proved, tier 1, no stale mark (below). If either later
   falls to tier 0 for want of a retained record rather than by
   refutation, this acceptance stays in force and the card discloses the
   premise's live standing.
2. Durable record: this folder, holding the report, the reviewer's
   independent leg (`independent_checks.py`, its output and the
   planted-controls record with the eight copies and their outputs) and
   the grade, identifying the subject by date (2026-09-18T14:25:53Z)
   and repository-relative paths, with no per-file hashes,
   machine-local scratch paths replaced by repository-relative ones,
   and reviewer and grader named by role and model only. Met;
   `grader_spotcheck.py` and its output are retained beside the grade
   as the grader's spot check, not one of the review's legs.
3. Card reconciliation in the same change: the card's Standing records
   tier 1 citing this grade and the reviewer's verdict by role, the
   paragraph describing the earlier unfiled review and the Roadmap item
   "Tier 1 needs a retained record" are updated so that no verifier
   quotation on the card misstates the filed record, and the integrator
   supplies no tier assertion. Met in this filing.

The grade's recommendations are not conditions and are not applied:
Finding 1's connective in statement (d), Finding 3's leg-3 sweep and
Finding 5's runtime figures stand as open Roadmap items on the card, each
an edit to a reviewed byte to be disclosed on the card's standing line
when made, or reviewed on its own.

**Dependency rows.** As read: the report read the L32, L33 and L35 rows
of `collatz/standing.md` as of 2026-09-18T14:25:53Z, L32 proved, tier
1, no stale mark; L33 proved, tier 1, no stale mark; L35 proved, tier
0, no stale mark. L32 is definitional for the class A, Ax1-Ax3, count,
V_k, count(w, N), sigma and the dip statistic (well-defined without
L32's theorems) and load-bearing in part (c) for "(i)-(ii) hold in S*";
L33's Lemma M with j = 1, b = +1 is load-bearing in the Ax3 budgets of
parts (a) and (d); L35 is cited only in the proof's Honesty notes, is
not in `depends_on`, carries no step of (a)-(d), and would be circular
if it did, its own `depends_on` listing L34. The `depends_on` list
[L32, L33] matches the rows the frozen bytes consume. As live: the
reviewer could not read the live ledger and said so; the grader read
the main checkout as of 2026-09-18T19:46:23Z, L32 and L33 proved, tier
1, no stale mark. The live ledger at this filing reads the same rows,
with the records at
`collatz/theory/g2_divergence/b2/L32_class_a_statistics/evidence/verify/refutation_review/`
and
`collatz/theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/evidence/verify/refutation_review/`,
both accepted before this acceptance (cited claims before the citing
claim); this filing sets L34's row to tier 1 on this record.

**Standing.** The grade's acceptance is in force from this landing: L34
stands at tier 1 citing `grade.md` and `report.md`; the card asserts no
tier of its own, and this filing supplies none. The two premises are
consumed exactly as their statement fields assert; the first condition
says what their later standing does to this acceptance.

**Reviewed bytes.** The `statement:` field, `_proof.md`,
`evidence/_index.md` and `evidence/main.py` are the reviewed bytes:
before this filing the folder
`collatz/theory/g2_divergence/b2/L34_ghost_ray_divergence` was unchanged
since 2026-09-18T14:25:53Z, and this filing leaves every one of them
byte-identical to their text of that date (on 2026-10-03 the statement
field, `evidence/main.py` and the prose of `evidence/_index.md` were
still that text, and `_proof.md` differed from it only by a separator
line added later). It changes the card's `tier:` line,
`updated:` stamp and body (Standing and Roadmap), adds the
`evidence/verify/` pages and this folder, and adds the `verify/` index
row and a new `updated:` stamp to `evidence/_index.md`; `_proof.md` is
untouched. The current text is the reviewed text. Findings 1, 2, 3 and 5
are not applied; each is an edit to a reviewed byte and, when made, is
disclosed on the card's standing line or reviewed on its own.

**Legs.** `independent_checks.py` is the reviewer's exact-arithmetic leg
(standard library only), on routes different from the author's evidence:
ceilings by -((-3e)//2) instead of (3e+1)//2; the counterexample ray
counted over a fixed horizon of steps derived from the proven lower bound
e_n >= 4 r^floor(n/p) / 2^(p-a) and compared with a reimplementation of
the author's dynamic horizon; Ax3 for S* brute-forced from the integer
orbits over all N in [4, 16384], all admissible k and all words, without
Lemma M; the Terras bijection checked directly to k = 12; the S* and
(1, 1, 0) budgets checked at every jump point of the ghost count, to
10^40 and 10^30; the floor, cap and dip inequalities of part (d) on six
words and the dip recurrence and drift on five zeros-first words; and
non-uniformity exhibited at the proof's own N on 0^7 1^12, 0^31 1^53 and
0^389 1^665. It exits 0 only when every check passes. `planted/` holds
the eight planted controls `main_P1.py` to `main_P8.py`, each a full copy
of the author's `evidence/main.py` as of 2026-09-18T14:25:53Z with one
line changed
(`diff collatz/theory/g2_divergence/b2/L34_ghost_ray_divergence/evidence/main.py $W/planted/main_P<n>.py`
shows the mutation; `planted_controls.md` lists each changed line with
its exit code and failing checks): P1 weakens the rational bound on e to
28/10 (line 49); P2 turns both ceilings into floors (line 54); P3 starts
the main ray at 5 (line 101); P4 expects 3,688 for the counterexample
count (line 163); P5 lowers the part-(a) ghost budget from 9 sqrt N to
1 sqrt N (line 122); P6 shortens the counterexample word to 0^7 1^11,
which does not expand (line 160); P7 lowers the (1, 1, 0) budget from
60 sqrt N to 5 sqrt N (line 154); P8 replaces the instance word by
(1, 0, 0) (line 128). Each takes `--quick` like the author evidence and
imports `tools`, so it runs with the repository root on `PYTHONPATH` or
under the repository `.venv`. `grader_spotcheck.py` is the grader's spot
check (standard library only; not one of the review's legs), on routes
different from both: ceilings by divmod with a remainder test, the S*
budgets at every integer N in [1, 10^7] by a running counter, the
counterexample count by an oversized fixed run with a zero-tail
assertion, the exact 0^31 1^53 count at the proof's N, the recurrence
and drift on 0^4 1^7 and 0^389 1^665, and the certificates against a
third rational bound on e. From the repository root, with `W` this
folder:

```sh
W=collatz/theory/g2_divergence/b2/L34_ghost_ray_divergence/evidence/verify/refutation_review
python3 $W/independent_checks.py
python3 $W/grader_spotcheck.py
for n in 1 2 3 4 5 6 7 8; do
  uv run --no-sync python $W/planted/main_P$n.py --quick; echo "P$n exit $?"
done
uv run --no-sync python collatz/theory/g2_divergence/b2/L34_ghost_ray_divergence/evidence/main.py --quick
uv run --no-sync python collatz/theory/g2_divergence/b2/L34_ghost_ray_divergence/evidence/main.py
```

`independent_checks.py` prints 77 `[ok]` lines with 18 `info` lines
(the supremum 25/21, the worst Ax3 deviation, the counterexample's first
sizes and phase counts, the (1, 1, 0) supremum and point count, and the
breach data of each word) and ends `ALL INDEPENDENT CHECKS PASS`, exit 0;
the reviewer measured about 6 s, and it took about 11 s at this filing.
`grader_spotcheck.py` prints 22 `[ok]` lines with two `info` lines and
ends `GRADER SPOT-CHECK: ALL PASS`, exit 0; the grader measured about
35 s, and it took about 11 s at this filing. With `--quick` the planted
controls give: P1 exit 1, `FAILURES (2 of 18 checks)` (both
rational-power certificates); P2 exit 1, two `[FAIL]` lines (the recorded
prefix and the 9/8 growth) and then the `ray_count_le` guard raising
`block start failed to increase -- corrupted step rule`; P3 exit 1,
`FAILURES (1 of 18 checks)` (the recorded prefix); P4 exit 1,
`FAILURES (1 of 18 checks)` (the 3,689 count); P5 exit 0,
`ALL CHECKS PASS (18 checks)` (Finding 3); P6 exit 1, the guard raising;
P7 exit 1, `FAILURES (1 of 18 checks)` (the (1, 1, 0) budgets); P8 exit
1, the guard raising. Without `--quick` the same eight verdicts hold over
19 checks. The author evidence ends `ALL CHECKS PASS (18 checks)` with
`--quick` and `ALL CHECKS PASS (19 checks)` without, exit 0, each under
a second (0.20 s and 0.16 s wall at this filing; 0.24 s for the reviewer;
0.95 s for the grader). `independent_checks.out` and `planted/out_P<n>.txt`
are the reviewer's captures at review time (the planted captures include
the guard's message, which the program writes to standard error), and
`grader_spotcheck.out` is the grader's capture; the grader's rerun of
the reviewer's leg was byte-identical to `independent_checks.out`. At
this filing every line above ran as written, the two standard-library
legs under `python3` (Python 3.13) and under the repository `.venv`
(Python 3.12), the planted and author-evidence lines through
`uv run --no-sync python`, with standard output identical to the filed
captures and the exit codes above; the captures show what the legs print
and carry no weight of their own. The reviewer's unmodified copy of
`main.py`, against which the grader diffed the controls, is not filed: it
is identical to the committed `evidence/main.py` as of 2026-09-18T14:25:53Z
(checked again at filing).

**What the record covers and does not.** A refutation-charge whole-claim
review of the statement (parts (a)-(d) with the map bracket), the proof
and the author evidence as written on 2026-09-18T14:25:53Z, under the
full report contract: restatement, a checklist with every mode and
pattern given a verdict (including the Collatz-specific 2-adic item),
three re-derived weakest steps (the Ax3 integer part, the non-uniformity
argument, the logical form of (c)), the strongest attack (whether the
actual ghost counts of zeros-first words with r near 1 stay within a
fixed multiple of sqrt N; they do not, so the non-uniformity sentence
stands), the dependency reading, and eleven attacks with a runnable leg
and eight planted controls. The grade's PASS is the tier-1 acceptance of
the whole statement. It reads no research or door page and does not audit
L32's or L33's proofs or evidence, taken at their recorded tier 1 (the
Terras bijection check confirms the one Lemma M consequence the proof
uses, but is not a review of L33). All machine legs are finite (Ax3 brute
force to N = 16,384 and k <= 7; jump points to 10^40 and 10^30;
recurrences over 200-1,000 blocks per word; the 0^389 1^665 breach over
1,200 blocks as a lower bound); the all-N content rests on the proof,
re-derived in the report's parts (c) and (d) and the grade's section 3.
The reviewer's informational figure "first breaching N = 8" for 0^7 1^12
was not rechecked by the grader. Tier 2 is not in reach: no Lean
declaration exists for L34.

**Filing edits.** `report.md`, `grade.md` and `planted_controls.md` are
the reviewer's and the grader's texts with wiki front matter prepended,
each `title` its own heading. Inside the report's Subject block, the
frozen-subject item names the review worktree neutrally ("the read-only
review worktree") in place of its path; the extraction item describes the
extraction folder ("a frozen extraction folder in scratch (not filed; the
subject is the paths below as they stood on 2026-09-18)") instead of
locating it; the code-location item names this folder by repository path in
place of the reviewer's scratch `work/` folder, gives the rerun line from
the repository root, and writes the review worktree as `<worktree>` in the
author's rerun line, adding a parenthesis glossing it and naming the
committed path of the same program; the second Independence item says
"the main checkout" in place of its path; and the last Independence item
says nothing was written outside the extraction folder and the
reviewer's scratch folders outside the repository, in place of naming
the scratch review folder and a harness folder. Inside the grade, the
Subject-revision item names the review worktree and the main checkout
neutrally; the Report-graded item names `report.md` in this folder and
places the `work/` location at grading time; the Extraction-checked item
describes the extraction folder in place of its path; the item on the
grader's own code names `grader_spotcheck.py` beside the grade with its
grading-time `grader_run/` location, gives the rerun line from the
repository root and writes the review worktree as `<worktree>` in the
author's rerun line with a gloss; and the read-set item of the
independence check says "the main checkout" in place of its path; each
edited item is re-wrapped, whitespace only. The grade's edited Subject items
and second condition otherwise name `work/`, `grader_run/` and scratch
paths as they were at grading time, and the report's penultimate Limitations
item says the reviewer's code lived in scratch and that filing it was the
integrator's step; those sentences describe the report before this
filing, which is what this page records. No mathematical sentence,
count, finding, verdict or condition changed. The reviewer's
`independent_checks.py`, its output, the eight planted copies with their
outputs, `planted_controls.md` and the grader's `grader_spotcheck.py`
with its output contained no machine-local path and are filed
byte-identical to the reviewed and graded copies. These edits were made
at filing by an integrator who is neither the reviewer nor the grader,
after the grade was written. The machine-local paths removed carried a
home-directory user name and a scratch prefix holding the harness's
temporary root and its session folder; no other name of a person, seat,
session or harness was present to remove. Reviewer and grader are
identified by role and model only.

**Exposure and ruling.** The report discloses that the commissioning text
listed attack surfaces (1)-(10) and two preparer-recorded facts about the
evidence (exit 0, 18 checks, about 0.05 s; the 3,689 recount target) and
contained no author advocacy, sibling verdicts or review history. The
grader ruled the exposure immaterial by the content test: the two facts
are reproducibility notes of the frozen subject itself (3,689 and the
runtime appear in the evidence index and the `main.py` docstring; the
check count is the program's own output), the report re-derived each
rather than relying on it, the attack surfaces are the assignment's
charge, and no attack's direction and no part of the verdict could only
have followed from them. The preparer's cut, as an independence fact: the
extraction carried the statement field, the proof, the evidence index and
program, the L32, L33 and L35 statement fields and the three standing
rows, and nothing else; the card's Standing, Roadmap and other body text,
every other card, every research page and every review were withheld; no
other text reached the reviewer.
