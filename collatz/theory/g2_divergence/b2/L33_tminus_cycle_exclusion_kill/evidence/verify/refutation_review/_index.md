---
name: theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/evidence/verify/refutation_review
desc: |
  Independent refutation-charge whole-claim review of L33 as of
  2026-09-18: the reviewer's report (verdict refutation-failed;
  five findings, none load-bearing, one a false scope sentence corrected
  at filing) and the separate grader's grade (PASS; the tier-1 acceptance,
  under four conditions), both by fresh-context sessions identified by
  role and model, with the reviewer's program, four planted controls and
  outputs captured at filing; the record L33's tier 1 cites.
tags: []
sources: []
created: 2026-09-18T13:38:46Z
updated: 2026-10-03T01:58:43Z
---

# theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/evidence/verify/refutation_review

[[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/evidence/verify/_index|..]]

[[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/evidence/verify/refutation_review/author_full.log|author_full.log]]: ...

[[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/evidence/verify/refutation_review/author_quick.log|author_quick.log]]: ...

[[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/evidence/verify/refutation_review/grade|grade]]: Grade of the L33 refutation-charge whole-claim review as of 2026-09-18 by
a separately spawned fresh-context session (Claude Fable
5.1): contract and independence checks with the content test,
re-derivations of Steps 1-4, (b) and (c), reruns of the author evidence,
the reviewer's checks and the planted controls, the grader's own
integer-route checks and the live dependency reading; grade PASS, verdict
refutation-failed warranted, tier 1 asserted with four conditions.

[[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/evidence/verify/refutation_review/grader_checks.log|grader_checks.log]]: ...

[[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/evidence/verify/refutation_review/grader_checks.py|grader_checks.py]]: ...

[[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/evidence/verify/refutation_review/independent_checks.log|independent_checks.log]]: ...

[[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/evidence/verify/refutation_review/independent_checks.py|independent_checks.py]]: ...

[[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/evidence/verify/refutation_review/plant1_cycle.py|plant1_cycle.py]]: ...

[[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/evidence/verify/refutation_review/plant2_nd.py|plant2_nd.py]]: ...

[[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/evidence/verify/refutation_review/plant3_offset.py|plant3_offset.py]]: ...

[[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/evidence/verify/refutation_review/plant4_level.py|plant4_level.py]]: ...

[[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/evidence/verify/refutation_review/plants.log|plants.log]]: ...

[[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/evidence/verify/refutation_review/report|report]]: Refutation-charge whole-claim review of L33 as of 2026-09-18 by a
fresh-context session (Claude Fable 5.1): Lemma M's level maps, both
injectivity cases, the word-count induction and the strong all-depths Ax3
re-derived and checked by direct integer iteration on 28 (Nd) tables, the
T_minus cycles by exact arithmetic, (c) as an entailment, fourteen
attacks, four planted controls; verdict refutation-failed, five findings,
none load-bearing, one a false sentence in scope text.

***

**Subject.** L33 as of 2026-09-18, read from a frozen extraction
of these paths: the `statement:` field of
`collatz/theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/_index.md`
together with the card's `**Honesty and scope.**` paragraph (a scope
paragraph, which the extraction rule sends with the statement; the preparer
appended it to the extracted statement and disclosed the append in a
preparer's note, and the grader confirmed it byte-identical to the card),
`_proof.md`, `evidence/_index.md` and `evidence/main.py`; the premise
statement field of
`collatz/theory/g2_divergence/b2/L32_class_a_statistics/_index.md`; and the
L32 and L33 rows of `collatz/standing.md` as of 2026-09-18. Also read, in a
read-only worktree at that revision: `wiki/verification.md` (whole page),
the Evidence and Tiers sections of `wiki/anatomy.md`, `tools/__init__.py`
and `tools/core/harness.py` (the harness the evidence imports). The grader
diffed the extraction's `_proof.md`, `evidence/_index.md` and
`evidence/main.py` against the worktree (identical) and checked the scope
paragraph against the card. The extraction is not retained; the subject is
the named paths as they stood on 2026-09-18. No `evidence/verify/` existed
on that date and the evidence index recounted no earlier review. The
reviewer did not read the card's Significance, separating-datum, How to
verify, Standing and Roadmap text, any other card, any research page or the
L32 proof.

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable
5.1; `report.md`) ran fourteen attacks and returned **refutation-failed**
on the whole statement. Step 1's level-map identity
T_b(n) mod 2^m = tau_m(n mod 2^(m+1)) for m >= j was re-derived, with its
consequence that V_k(n) depends only on n mod 2^(k+j); both injectivity
cases of Step 2 were re-derived, the (Nd) case through the clause the proof
compresses (the tau_m-image of r reduced mod 2^j is the (Nd)-image of
r mod 2^(j+1), because r and r mod 2^(j+1) share the offset), and checked
by brute force for m in [j, j+4] on 28 (Nd) tables at j = 1..5 (24 of them
randomly constructed) with 12 random non-(Nd) tables failing injectivity;
the Step 3 induction was re-derived uniformly in k and j and confirmed by
direct integer iteration over one full period for all 28 tables and k up to
9 - j, the 12 non-(Nd) controls breaking uniformity by k <= 4; the strong
Ax3 was re-derived at arbitrary N (error strictly below 2^j; the official
2^j + 1 generous) and checked on 14 values of N per (k, j) including
2^(k+j) - 1, 2^(k+j) + 1 and 4097; Ax1, Ax2 with C1 = (1 + max|b|)/2 and
the class-A tuple requirements were checked against L32's exact axioms;
(b) was checked by exact arithmetic (the fixed point, the 3-cycle, the
11-cycle with minimal period 11, disjointness, (WD) with equality only at
n = 1, and 5 2^m locking into {5, 7, 10} for m <= 299 and for all m by the
halving argument); (c) was checked as an entailment over the model class,
with no Q escaping since any Q true in every member is true at T_minus; the
"in particular" sentence, the statement's edge cases (N unfixed, (Nd) at
j = 1, k = 0, "unique cycle", the map convention), the one-way consumption
of L32 and the author evidence (both modes, exit 0, 18 checks; a failing
input named for every leg) were attacked in turn, and four planted
controls, each a one-token mutation of a copy of `evidence/main.py`, were
all caught. Five findings, none a defect in clauses (a), (b), (c), the
constants, the strong Ax3 or the map convention:

1. Medium, not load-bearing. The scope paragraph's sentence that T_minus's
   nontrivial cycles "live inside the finite-stopping-time set
   (sigma(10) = 1 -- one step from 10 dips to 5)" and the proof's matching
   consistency remark are false as written: with L32's
   sigma(x) = min{k >= 1 : s(T^k x) < s(x)} and s = id, every cycle minimum
   has sigma = infinity (sigma(1) = sigma(5) = sigma(17) = infinity), while
   every other cycle element has finite sigma (sigma(7) = 2, sigma(10) = 1,
   sigma(25) = 10, sigma(37) = 8, sigma(55) = 2, sigma(82) = 1,
   sigma(41) = 5, sigma(61) = 4, sigma(91) = 2, sigma(136) = 1,
   sigma(68) = 1, sigma(34) = 1). Correct sentence: every cycle element
   except the cycle minimum has finite stopping time; the minima are a
   finite set, so consistency with L32(i) is unaffected; the infinite family
   {5 2^m : m >= 1} does lie in the finite-stopping-time set (sigma = 1).
   Evidence leg 5 checks only sigma(10) = 1. Clauses (a)-(c) do not use the
   sentence and the proof marks the remark not needed, so the claim is not
   refuted; the sentence should be corrected in place.
2. Low, not load-bearing. The statement writes T_b : N -> N without fixing
   N; (WD) fails at n = 0 for every b and the Ax1 step needs count(N) = N,
   so N = Z_{>=1} is the only coherent reading. Recommended: write
   T_b : Z_{>=1} -> Z_{>=1}.
3. Low, not load-bearing. In (c), "B(T_minus) is infinite with three
   disjoint cycles" can be read as B containing three cycles; {1} is not in
   B. The intended reading (B infinite, and three disjoint cycles exist) is
   what (b) proves.
4. Low, evidence quality, not load-bearing. Leg 4 uses N = 2^12 and 2^16
   with k + j = 7 and 9, so 2^(k+j) divides N and the rounding term the
   proof bounds is identically 0; the leg still fails on a non-uniform
   count, but a non-power-of-2 N would exercise the < 2^j argument the
   claim makes. The reviewer's leg covers this.
5. Nit. Step 2's closing sentence calls the odd branch an "injective
   self-map"; it is a map between two different sets of equal size. The
   conclusion is correct.

The grader (separately spawned fresh-context session, Claude Fable 5.1,
distinct from author and reviewer; `grade.md`) found every contract part
present, checked the restatement clause by clause against the statement
field, ran the content test for independence and found nothing in the
report that exists only in the excluded card text (the card's account of an
earlier unrecorded review is on a different footing from the report's
attacks, and every finding appears nowhere in the card), confirmed the
consumed-row list derived from the frozen bytes to be exactly {L32} (the
scope paragraph's mention of L34 is a pointer, not an (e) citation),
re-derived Step 2's (Nd) case, Steps 1, 3 and 4, (b) and (c) in its own
words, reran the author evidence (18 checks, exit 0, both modes),
reproduced the reviewer's checks (the grade counts 19 passing checks; the
program prints 18 `[ok]` lines and the deliberate scope-sentence test
fails, exit 1 by design), diffed each planted control against the
reviewer's unmodified copy (itself identical to the frozen `main.py`) and
found each the one-token mutation the report describes, failing as
reported (1, 2, 3 and 2 failures), and ran its own integer-route checks on
tables the reviewer did not use (`grader_checks.py`): an exhaustive j = 2
sweep over all 54 (WD) offset tables with odd offsets in [-9, 9], on which
the uniform 2^j count at k <= 5 holds exactly on the 27 (Nd) tables and on
none of the 27 others; a searched (Nd) table at j = 4 with at least five
distinct offsets (seven in the table it found) through Step 2 (m = j..j+3),
Step 3 (k <= 5) and the strict |count(w, N) - N/2^k| < 2^j bound at seven
non-multiples of 2^(k+j); the T_minus arithmetic; and sigma on all fifteen
cycle elements (the grader's first hand-chosen j = 4 table failed (Nd) and
was replaced by the searched one). The grader confirmed Finding 1 true and
Findings 2-5 confirmed and non-blocking, and graded the report **PASS**, the
verdict **refutation-failed** warranted: the tier-1 acceptance of the whole
statement as of 2026-09-18, applying to the statement field with its scope
paragraph, `_proof.md`, `evidence/_index.md` and `evidence/main.py` as they
stood on 2026-09-18, under the four conditions below. No tier 2: L33 has
no Lean declaration and this was not a fidelity audit.

**Conditions.** The grade's four conditions and their standing at this
filing:

1. Premise standing at filing: L32 must stand at tier >= 1 with no stale
   mark in the live ledger when the acceptance is filed. Met: the live
   ledger at this filing reads L32 proved, tier 1, no stale mark (below).
   If L32 later falls to tier 0 for want of a retained record, this
   acceptance stays in force and the card discloses L32's live standing; if
   L32 is refuted or its proof fails, L33 becomes stale, since the "in
   particular" sentence of (c) consumes L32's theorem.
2. Finding 1 correction and disclosure: the false sentence in the card's
   `**Honesty and scope.**` paragraph and the proof's consistency remark
   must be corrected in place (every cycle element except the cycle minimum
   has finite stopping time; the minima 1, 5, 17 have sigma = infinity; the
   infinite family {5 2^m : m >= 1} has sigma = 1), the card's Standing
   disclosing the edit and saying that the acceptance applies to the bytes
   of 2026-09-18, with the folder's changes since that date being only the
   disclosed edits. Met in this filing: both sentences are corrected (see
   Reviewed bytes) and the card's Standing discloses them.
3. Durable record: this folder, holding the report, the reviewer's
   `independent_checks.py` and four planted controls with their outputs
   captured at filing, the author evidence rerun lines and the grade;
   reviewer and grader by role and model only; the subject date
   (2026-09-18) and paths named; the verdict quoted in full. Met.
   `grader_checks.py` is retained as the grader's spot check; it is not one
   of the review's legs.
4. Non-blocking edits: Findings 2-4 are recommended, not required. Not
   applied in this filing; the card's Roadmap carries them as open items,
   each an edit to a reviewed byte to be disclosed under the second
   condition's mechanism when made.

**Dependency rows.** As read: the report read the L32 and L33 rows of
`collatz/standing.md` as of 2026-09-18, L32 proved, tier 1, no stale mark
and L33 proved, tier 0, no stale mark. L32 is definitional for (a) (the
(2,3) parity system, Ax1-Ax3, count, V_k, class A and sigma, all
well-defined without L32's theorem) and load-bearing only for the "in
particular" sentence of (c), which consumes L32(i)-(ii) as theorems; L32's
`depends_on` is empty and its proof cites no claim, so there is no
circularity, and no other claim is named in the statement or proof. As live:
the reviewer could not read the live ledger and said so; the grader applied
it at grading, when the main checkout held the repository as it stood on
2026-09-18 with a clean status, so the live ledger was the frozen ledger,
L32 proved, tier 1, no stale mark, with its record at
`collatz/theory/g2_divergence/b2/L32_class_a_statistics/evidence/verify/refutation_review/`.
The live ledger before this filing reads the same L32 row; this filing sets
L33's row to tier 1 on this record.

**Standing.** The grade's acceptance is in force from this landing: L33
stands at tier 1 citing `grade.md` and `report.md`; the card asserts no
tier of its own, and this filing supplies none. The one premise, L32, is
consumed only by the "in particular" sentence of (c); the first condition
says what its later standing does to this acceptance.

**Reviewed bytes.** The `statement:` field with the `**Honesty and scope.**`
paragraph, `_proof.md`, `evidence/_index.md` and `evidence/main.py` are the
reviewed bytes: before this filing the folder
`collatz/theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill` was
unchanged since 2026-09-18. This filing corrects the false sentence of
Finding 1 in the two places the grade's second condition names: the card's
`**Honesty and scope.**` paragraph (card body; the `statement:` field is
unchanged) and the consistency remark that closes `_proof.md` (marked not
needed for the proof). Each now says that every element of the nontrivial
cycles except the cycle minimum has finite stopping time, that the minima
1, 5 and 17 have sigma = infinity, and that the infinite family
{5 2^m : m >= 1} has sigma = 1. Beyond those two edits this filing changes
the card's `tier:` line, `updated:` stamp and body (Standing and Roadmap),
the `updated:` stamp of `_proof.md`, adds the `evidence/verify/` pages and
this folder, and adds the `verify/` index row and a new `updated:` stamp to
`evidence/_index.md`; the statement field, the rest of `_proof.md`, the
prose of `evidence/_index.md` and `evidence/main.py` are byte-identical to
their text of 2026-09-18 (on 2026-10-03 the statement field,
`evidence/main.py` and the prose of `evidence/_index.md` were still that
text, and `_proof.md` differed from it only by the disclosed remark, its
`updated:` stamp and a separator line added later). The acceptance applies
to the bytes of 2026-09-18, and the card's Standing discloses the two
corrections. Findings 2-4 are not applied; each is an edit to a reviewed
byte and, when made, is disclosed on the card's standing line. The leg-5
line of the `evidence/main.py` docstring repeats the corrected sentence in a
parenthetical; the grade's condition does not name it and it is unchanged,
listed on the card's Roadmap with the other open edits.

**Legs.** `independent_checks.py` is the reviewer's exact-arithmetic leg
(standard library only; seeded), on a route different from the author's
evidence: word counts by direct integer iteration of T_b over full periods
and over non-power-of-2 ranges, never through the residue level maps; six
(WD)+(Nd) tables constructed at each of j = 2..5 by solving the (Nd)
condition, with random (WD) tables failing (Nd) as controls; the odd branch
of tau_m injective by brute force for m in [j, j+4] on every (Nd) table and
failing at m = j on the controls; every depth-k word realized by exactly
2^j classes in one full period on every (Nd) table, and uniformity broken
by k <= 4 on the controls; |count(w, N) - N/2^k| < 2^j at 14 values of N
per (k, j); Ax1, Ax2 with C1 = (1 + max|b|)/2, (WD) for n < 5000, and
C1, C2 >= 1; T_minus's fixed point, 3-cycle, 11-cycle with minimal period
11, disjointness, (WD) for n < 100000 and the family {5 2^m : m <= 299};
and sigma on every element of the three cycles, ending in a deliberate test
of the scope paragraph's sentence, which fails (Finding 1). It exits 0 only
when every check passes, so it exits 1 by design. `plant1_cycle.py` to
`plant4_level.py` are the four planted controls, each a copy of the
author's `evidence/main.py` as of 2026-09-18 with one line changed:
`plant1_cycle` writes 35 for 34 in the 11-cycle list (line 147),
`plant2_nd` sets b(5) = 1 for 7 in the mixed j = 3 table, breaking (Nd)
(line 47), `plant3_offset` sets the T_minus offset to -3 for -1 (line 45),
and `plant4_level` reads realizers mod 2^(k+j-1) for 2^(k+j) (line 173);
each takes `--quick` like the author evidence and imports `tools`, so it
runs with the repository root on `PYTHONPATH` or under the repository
`.venv`. `grader_checks.py` is the grader's spot check (standard library
only; integer iteration; not one of the review's legs), as described under
Verdict and grade. From the repository root, with `W` this folder:

```sh
W=collatz/theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/evidence/verify/refutation_review
python3 $W/independent_checks.py
python3 $W/grader_checks.py
for p in 1_cycle 2_nd 3_offset 4_level; do
  for mode in "" --quick; do
    uv run --no-sync python $W/plant$p.py $mode; echo "plant$p $mode exit $?"
  done
done
uv run --no-sync python collatz/theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/evidence/main.py
uv run --no-sync python collatz/theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/evidence/main.py --quick
```

`independent_checks.py` prints 18 `[ok]` lines, the sigma table of the
fifteen cycle elements (1, 5 and 17 `None`, the rest finite), one `[FAIL]`
line for the scope-sentence test and `FAILURES (1)`, exit 1, under 1 s.
`grader_checks.py` prints 12 `ok` lines (27 (Nd) and 27 non-(Nd) tables in
the j = 2 sweep; the searched j = 4 table
{1: 27, 3: -7, 5: -7, 7: -15, 9: -11, 11: -21, 13: 19, 15: -25}) and
`FAILS: 0`, exit 0, under 1 s. Each planted control exits 1 in both modes
with its failing checks named: `plant1_cycle` one (the 11-cycle),
`plant2_nd` two ((Nd) for the mixed j = 3 table and its Lemma-M count),
`plant3_offset` three (the fixed point, the 3-cycle and the 11-cycle),
`plant4_level` two (the realizer match for T and for T_minus); each under
1 s. The author evidence ends `ALL CHECKS PASS (18 checks)`, exit 0, in
both modes, under 1 s. At this filing every line above ran as written, the
two standard-library legs under `python3` (Python 3.13) and the plant and
author-evidence lines through `uv run --no-sync python` (Python 3.12 from
the repository `.venv`), and gave these results. `author_full.log`,
`author_quick.log`, `independent_checks.log`, `grader_checks.log` and
`plants.log` (one block per planted control and mode, headed by its exit
code) are the outputs captured at this filing from those runs; the reviewer
and the grader recorded no output files, and the captures show what the
legs print and carry no weight of their own. The reviewer's unmodified copy
of `main.py`, against which the grader diffed the controls, is not filed:
it is identical to the committed `evidence/main.py` as of 2026-09-18
(checked again at filing).

**What the record covers and does not.** A refutation-charge whole-claim
review of the statement with its scope paragraph, the proof and the author
evidence as written on 2026-09-18, under the full report contract:
restatement, a checklist with every mode and pattern given a verdict, three
re-derived weakest steps (Step 2's (Nd) case, the strong Ax3 at arbitrary
N, (c) as logic), the strongest attack (whether the tau_m-image reduced
mod 2^j is literally the (Nd)-image of r mod 2^(j+1); it is), the
dependency reading, and fourteen attacks with a runnable leg and planted
controls. The grade's PASS is the tier-1 acceptance of the whole statement.
It reads no research or door page; it does not audit L32's proof, taken at
its recorded tier 1 for the one sentence that consumes it; it did not
investigate whether some structure maps other than (s = id, pi = parity)
could dress 5n+1 as a class-A member, the scope paragraph itself saying
nothing in L33 speaks to 5n+1. All machine legs are finite (28 tables, k up
to 9, m up to 299, N up to 4097); the all-k, all-j content rests on the
proof, re-derived in the report's part (c) and the grade's section 3.
Tier 2 is not in reach: no Lean declaration exists for L33.

**Filing edits.** `report.md` and `grade.md` are the reviewer's and the
grader's texts with wiki front matter prepended, each `title` its own
heading (the reviewer's heading "Independent review of L33 (refutation
charge, whole claim)" and the grader's "Grade of the L33 refutation-charge
review" are replaced by the titles). Inside the report's Subject block, the
frozen-subject item names the review worktree neutrally in place of its
path; the extraction folder is described ("a frozen extraction folder in
scratch, not filed") instead of located; the code-location item names this
folder in place of the reviewer's scratch `work/` folder and gives the
rerun lines from the repository root, with the repository root on
`PYTHONPATH` in place of the review worktree's path; the author-evidence
rerun item writes the review worktree as `<worktree>` in the rerun line and
adds a parenthesis glossing it and naming the committed path of the same
program; and the last independence fact says nothing was written outside
the reviewer's scratch folder in place of naming that folder. Inside the
grade, the Report graded line names `report.md` in this folder and places
the `work/` location at grading time; the Subject line names the review
worktree neutrally; the spot-check item names `grader_checks.py` beside the
grade with its grading-time location `grader_work/grader_checks.py`; and the
live-reading section names the main checkout neutrally in place of its path,
the spot-check item and the live-reading paragraph re-wrapped after those
two substitutions, whitespace only. The grade's section 3 and third
condition otherwise name `work/` and `grader_work/` as they were at grading
time; the files sit flat in this folder under the same names. No
mathematical sentence, count, finding, verdict or condition changed (the
grade's count of 19 passing checks for `independent_checks.py` stands, the
program printing 18 `[ok]` lines and one `[FAIL]`; its "five distinct
offsets" for the searched j = 4 table stands, five being the program's
search floor and the table it found and printed having seven). The six
programs are byte-identical to the reviewer's and the grader's copies
(checked at filing). These edits were made at filing by an integrator who is
neither the reviewer nor the grader, after the grade was written; no name of
a person, seat, session or harness was present to remove. The preparer's
cut, as an independence fact: the extraction carried the statement field
with the scope paragraph appended and the append disclosed in a preparer's
note, the proof, the evidence index and program, L32's statement field and
the two standing rows, and nothing else; the card's Standing, Roadmap and
other body text, every other card, every research page and every review were
withheld; no excluded text reached the reviewer, the report discloses no
exposure, and the grade records none, so no materiality ruling was needed.
Reviewer and grader are identified by role and model only.
