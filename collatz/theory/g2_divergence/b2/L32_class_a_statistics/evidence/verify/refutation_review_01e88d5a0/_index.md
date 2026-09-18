---
name: theory/g2_divergence/b2/L32_class_a_statistics/evidence/verify/refutation_review_01e88d5a0
desc: |
  Independent refutation-charge whole-claim review of L32 at subject
  revision 01e88d5a0: the reviewer's report (verdict refutation-failed on
  the whole statement; three findings, none load-bearing) and the separate
  grader's grade (PASS; the tier-1 acceptance), both by fresh-context
  sessions identified by role and model, with the reviewer's three programs
  and six planted controls and the outputs captured at filing; the record
  L32's tier 1 cites.
tags: []
sources: []
created: 2026-09-18T11:30:00Z
updated: 2026-09-18T12:01:23Z
---

# theory/g2_divergence/b2/L32_class_a_statistics/evidence/verify/refutation_review_01e88d5a0

[[theory/g2_divergence/b2/L32_class_a_statistics/evidence/verify/_index|..]]

[[theory/g2_divergence/b2/L32_class_a_statistics/evidence/verify/refutation_review_01e88d5a0/author_full.log|author_full.log]]: ...

[[theory/g2_divergence/b2/L32_class_a_statistics/evidence/verify/refutation_review_01e88d5a0/author_quick.log|author_quick.log]]: ...

[[theory/g2_divergence/b2/L32_class_a_statistics/evidence/verify/refutation_review_01e88d5a0/grade|grade]]: Grade of the L32 refutation-charge whole-claim review at subject revision
01e88d5a0 by a separately spawned fresh-context session (Claude Fable 5.1):
contract and independence checks with the content test, re-derivations of
the heavy-word count bound, the covering claim and the part (ii)
bookkeeping by the grader's own exact arithmetic, reruns of the author
evidence, the reviewer's checks and the planted controls; grade PASS,
verdict refutation-failed warranted, tier 1 asserted with conditions.

[[theory/g2_divergence/b2/L32_class_a_statistics/evidence/verify/refutation_review_01e88d5a0/independent_checks.log|independent_checks.log]]: ...

[[theory/g2_divergence/b2/L32_class_a_statistics/evidence/verify/refutation_review_01e88d5a0/independent_checks.py|independent_checks.py]]: ...

[[theory/g2_divergence/b2/L32_class_a_statistics/evidence/verify/refutation_review_01e88d5a0/plant_a.py|plant_a.py]]: ...

[[theory/g2_divergence/b2/L32_class_a_statistics/evidence/verify/refutation_review_01e88d5a0/plant_b.py|plant_b.py]]: ...

[[theory/g2_divergence/b2/L32_class_a_statistics/evidence/verify/refutation_review_01e88d5a0/plant_c.py|plant_c.py]]: ...

[[theory/g2_divergence/b2/L32_class_a_statistics/evidence/verify/refutation_review_01e88d5a0/plant_d.py|plant_d.py]]: ...

[[theory/g2_divergence/b2/L32_class_a_statistics/evidence/verify/refutation_review_01e88d5a0/plant_e.py|plant_e.py]]: ...

[[theory/g2_divergence/b2/L32_class_a_statistics/evidence/verify/refutation_review_01e88d5a0/plant_f.py|plant_f.py]]: ...

[[theory/g2_divergence/b2/L32_class_a_statistics/evidence/verify/refutation_review_01e88d5a0/plants.log|plants.log]]: ...

[[theory/g2_divergence/b2/L32_class_a_statistics/evidence/verify/refutation_review_01e88d5a0/probe_genuine_t.log|probe_genuine_t.log]]: ...

[[theory/g2_divergence/b2/L32_class_a_statistics/evidence/verify/refutation_review_01e88d5a0/probe_genuine_t.py|probe_genuine_t.py]]: ...

[[theory/g2_divergence/b2/L32_class_a_statistics/evidence/verify/refutation_review_01e88d5a0/report|report]]: Refutation-charge whole-claim review of L32 at revision 01e88d5a0 by a
fresh-context session (Claude Fable 5.1): the heavy-word count bound, the
covering claim of part (i) and the part (ii) exponent bookkeeping
re-derived by hand and confirmed by exact arithmetic to k = 1200, nine
attacks including the Ax3 slack-allocation attack, six planted controls
on the author evidence and a numerical probe on the genuine shortcut map;
verdict refutation-failed, three findings, none load-bearing.

[[theory/g2_divergence/b2/L32_class_a_statistics/evidence/verify/refutation_review_01e88d5a0/sweep_power.log|sweep_power.log]]: ...

[[theory/g2_divergence/b2/L32_class_a_statistics/evidence/verify/refutation_review_01e88d5a0/sweep_power.py|sweep_power.py]]: ...

***

**Subject.** L32 at revision `01e88d5a0`
(`01e88d5a0095d98557da460abc3b43cf79eda510`), read from a frozen extraction
of these paths: the `statement:` field of
`collatz/theory/g2_divergence/b2/L32_class_a_statistics/_index.md` (the card
has no Conventions paragraph, the statement field carrying its conventions;
the reviewer read nothing of the card beyond the statement field, and
inferred the card's path from the standing row's link and the proof's
front-matter `name`), `_proof.md`, `evidence/_index.md` and
`evidence/main.py`; the L32 row of `collatz/standing.md` at `01e88d5a0`; no
premise file, `depends_on` being empty and the proof citing no claim. Also
read, in a read-only worktree at that revision: `wiki/verification.md`, the
Tiers section of `wiki/anatomy.md`, and, of the shared package,
`tools/__init__.py`, `tools/core/__init__.py`, `tools/core/maps.py`,
`tools/core/harness.py` and `tools/core/words.py`. The reviewer checked the
extraction's `_proof.md`, `evidence/main.py` and `evidence/_index.md`
byte-identical to the blobs at `01e88d5a0`
(`git show 01e88d5a0:<path> | diff -q`); the grader repeated the comparison
and checked the extraction's statement text against the card's statement
field. The extraction is not retained, the subject being
`git show 01e88d5a0:<path>`. No `evidence/verify/` existed at that revision.

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable
5.1; `report.md`) ran nine attacks and returned **refutation-failed** on the
whole statement. Fact 2, the heavy-word count bound
#heavy(k) <= 2^k e^(-k/200), was re-derived as an exact combinatorial
inequality valid for every k (the exponential-moment identity over all 2^k
words, cosh t <= e^(t^2/2) termwise, t = 1/10) and confirmed by a Pascal-row
recursion against a rational lower bound on e^(-1/200) for 1 <= k <= 1200
(at most 52.3 % of the cap used, at k = 9) and by brute force for k <= 20;
Facts 1 and 3 and the covering claim of part (i) were re-derived, including
the boundary case a = 11k/20 and the strictness for s(x) > R_k; the
part (ii) exponents and thresholds were re-derived (11/800, 819/4000,
1940/4000, 1121/4000, 3993/4000; N1 = 2^73 the least power of two;
N2(C1 = 1) = 2^24 with j = 23 failing; N2(2) = 2^29, N2(10) = 2^38,
N2(100) = 2^52); both uses of Ax3 were checked inside its depth range and
the constants 1/200 and 0.97 checked independent of (C0, C1, C2); the Ax3
slack-allocation attack (every heavy word absorbing the full C2 N^(1/2)
slack) was run and shown to fail, the proof's depth k* = ceil(0.35 log2 N)
leaving room 0.42625 in the first term and 1121/4000 in the second, and a
thin-margin attack on 1/200 shown not to bite because the Chernoff form
gives the bound for every k directly; the author evidence was rerun verbatim
in both modes (17 checks, exit 0) and audited (it certifies the numeric
inputs, not the covering and counting logic, as its docstring says); six
planted controls were run on copies of `evidence/main.py`, four caught in
both modes, one (rate 1/100) caught in full mode only, one (rate 1/190)
never caught; the genuine shortcut map was probed to N = 2^20 for k <= 60
and on the shell (2^8, 2^16]; and the statement's edge cases were tested
(dbar's normalization, s(x) = 1 points, "countably infinite", Ax3 at N = 4,
non-vacuity of class A). Three findings, none a defect in the statement or
in a load-bearing step: the k <= 400 heavy-count sweep of evidence leg 3
cannot separate the rate 1/200 from 1/190 (planted X = 100527785 passes
full mode and never fails to k = 3000) or 1/150 (first failure k = 1320),
and its `--quick` range k <= 80 misses even rate 1/100 (first failure
k = 320) and threshold gamma = 1/2 (first failure k = 126), while the proof
does not rely on the sweep, Fact 2 being proved for every k (Finding 1,
minor); the statement's "upper density dbar along the size filtration
{s <= N}" does not say whether the denominator is N or count(N), which Ax1
makes equal in the limit (Finding 2, cosmetic); evidence leg 5 establishes
non-vacuity of class A on a finite range, not the claim, as its docstring
says (Finding 3, informational). The grader (separately spawned
fresh-context session, Claude Fable 5.1, distinct from author and reviewer;
`grade.md`) found every contract part present (the batch reproduction leg
not required, the review not being a batch), ran the content test for
independence and found nothing in the report that exists only in the
excluded card text, repeated the byte comparison, re-derived Fact 2, Facts 1
and 3 with the covering claim and the part (ii) bookkeeping by hand and by
its own exact-arithmetic program run inline (not a file), confirming the
author's certificate direction 10^8 e^(1/200) = 100501252.086 <= 100501253
and the depth restriction k* <= (1/2) log2 N for every N >= 128 (last
failure N = 63), reran the author evidence (17/17, exit 0, both modes, from
the extraction and from the committed path), the reviewer's
`independent_checks.py` (exit 0; 23 checks, which the grade counts as 24)
and the six planted controls with the outcomes the report states, and
graded the report **PASS**, the verdict **refutation-failed** warranted: the
tier-1 acceptance of the whole statement, applying to the statement field,
`_proof.md`, `evidence/_index.md` and `evidence/main.py` as they stand at
`01e88d5a0`.
No tier 2: L32 has no Lean declaration and this was not a fidelity audit.

**Dependency rows.** The report read the L32 row of `collatz/standing.md`
at `01e88d5a0`: proved, tier 0, no stale mark. `depends_on` is empty and
the proof cites no claim, so contract part (e) is satisfied vacuously; the
grader confirmed that the proof cites no `L<n>` and consumes no claim. The
live ledger before this filing read the same row; this filing sets L32's
row to tier 1 on this record.

**Standing.** The grade's acceptance is in force from this landing: L32
stands at tier 1 citing `grade.md` and `report.md`; the card asserts no
tier of its own, and this filing supplies none. The proof consumes no claim
as a premise, so no premise's later standing can make this acceptance stale
under the standing rules.

**Reviewed bytes.** The `statement:` field, `_proof.md`, `evidence/_index.md`
and `evidence/main.py` are the reviewed bytes:
`git diff 01e88d5a0 HEAD -- collatz/theory/g2_divergence/b2/L32_class_a_statistics`
was empty before this filing. This filing changes the card's `tier:` line,
`updated:` stamp and body (Standing and Roadmap), adds the
`evidence/verify/` pages and this folder, and adds the `verify/` index row
and a new `updated:` stamp to `evidence/_index.md`; no mathematical text
changed, and the statement field, `_proof.md`, the prose of
`evidence/_index.md` and `evidence/main.py` are byte-identical to
`01e88d5a0`. The sentence Finding 1 suggests for the evidence index (that
the k <= 400 sweep is not the warrant for the rate) is not written here; it
is an edit to a reviewed byte and, when made, is disclosed on the card's
standing line.

**Legs.** `independent_checks.py` is the reviewer's exact-arithmetic leg
(standard library only): 3^200 < 2^317 by bit length, the Fact 1 exponent
-513/4000 < -1/8 from the statement's constants, (2m)! >= 2^m m! for
m <= 60, the exponent -1/200 at t = 1/10, #heavy(k) <= 2^k L^k for
1 <= k <= 1200 by a Pascal-row recursion with
L = 1 - x + x^2/2 - x^3/6 < e^(-x) at x = 1/200 (a stricter cap than the
claim's) and by brute-force enumeration for k <= 20, the part (ii) rational
bookkeeping, N1, N2(C1) for C1 in {1, 2, 10, 100} located from the
inequality itself, and the four final exponents; 23 checks, exit 0 only when
all pass. `sweep_power.py` is the reviewer's power study of evidence leg 3:
for planted rates 1/200, 1/199, 1/190, 1/150 and 1/100 and planted
thresholds gamma in {1/2, 13/25, 27/50}, the least k (to 3000; 1500 for the
claimed rate, 1000 for gamma = 1/2) at which the exact heavy count exceeds
2^k times the lower-bound cap, or `None`; it exits 0 whatever it finds, so
its content is the printed table, not the exit code. `probe_genuine_t.py`
is the reviewer's numerical probe on the genuine shortcut map (floating
point; a sanity check, not part of the warrant): #{n <= 2^20 : sigma(n) > k}
over N against e^(-k/200) and the covering bound #heavy(k)/2^k for
k <= 60, and the count of n in (2^8, 2^16] not dipping below n^0.97 within
5000 steps; exit 0 whatever it finds. `plant_a.py` to `plant_f.py` are the
six planted controls, each a copy of the author's `evidence/main.py` at
`01e88d5a0` with one line changed: `plant_a` asserts 3^200 < 2^316
(line 103), `plant_b` asserts 11 * 72 > 800 (line 135), `plant_c` plants
rate 1/100 through X = 101005017 (line 125), `plant_d` plants rate 1/190
through X = 100527785 (line 125), `plant_e` asserts the N2 instance at
j = 23 (line 137), and `plant_f` substitutes the charter map for T
(`collatz_c as collatz_t`, line 44); each takes `--quick` like the author
evidence and imports `tools`, so it runs under the repository `.venv`. From
the repository root, with `W` this folder:

```sh
W=collatz/theory/g2_divergence/b2/L32_class_a_statistics/evidence/verify/refutation_review_01e88d5a0
python3 $W/independent_checks.py
python3 $W/sweep_power.py
python3 $W/probe_genuine_t.py
for p in a b c d e f; do
  for mode in "" --quick; do
    uv run --no-sync python $W/plant_$p.py $mode; echo "plant_$p $mode exit $?"
  done
done
uv run --no-sync python collatz/theory/g2_divergence/b2/L32_class_a_statistics/evidence/main.py
uv run --no-sync python collatz/theory/g2_divergence/b2/L32_class_a_statistics/evidence/main.py --quick
```

`independent_checks.py` prints 23 `[ok]` lines and one figure line (max
used fraction of the cap 0.523014; first failure `None`), exit 0, under
1 s. `sweep_power.py` prints eight lines: first failure `None` for rates
1/200, 1/199 and 1/190, k = 1320 for 1/150, k = 320 for 1/100, k = 126 for
gamma = 1/2, k = 263 for 13/25 and k = 1074 for 27/50; exit 0, about 3 s.
`probe_genuine_t.py` prints the ten-row table with
`any violation of exp(-k/200) at N = 2^20: False` and
`0 of 65280 not dipped below n^0.97 within 5000 steps`; exit 0, about 1 s.
`plant_a`, `plant_b` and `plant_e` exit 1 in both modes with one failing
check named; `plant_f` exits 1 in both modes with four (Ax2, both Ax3
checks and the Terras bijection); `plant_c` exits 1 in full mode (the
k <= 400 sweep fails) and 0 in `--quick`; `plant_d` exits 0 in both modes;
each run is under 1 s. The author evidence ends
`ALL CHECKS PASS (17 checks)`, exit 0, in both modes. At this filing every
line above ran as written, the three standard-library legs under `python3`
(Python 3.13) and the plant and author-evidence lines through
`uv run --no-sync python` (Python 3.12 from the repository `.venv`), and
gave these results. `author_full.log`, `author_quick.log`,
`independent_checks.log`, `sweep_power.log`, `probe_genuine_t.log` and
`plants.log` (one block per planted control and mode, headed by its exit
code) are the outputs captured at this filing from those runs; the reviewer
recorded no output files, and the captures show what the legs print and
carry no weight of their own. The grader's exact-arithmetic check was run
inline and is not a file; nothing of the grader's is filed beyond
`grade.md`.

**What the record covers and does not.** A refutation-charge whole-claim
review of the statement, proof and author evidence as written at
`01e88d5a0`, under the full report contract: restatement, a checklist with
every mode and pattern given a verdict, three re-derived weakest steps, the
strongest attack (Ax3's slack allocated to heavy words at the deepest
allowed depth), the dependency reading (vacuous), and nine attacks with
runnable legs and planted controls. The grade's PASS is the tier-1
acceptance of the whole statement. It reads no research or door page; it
does not assess the classical Terras and Korec theorems the card cites as
comparison, which the proof does not consume. All machine legs are finite
(Fact 2 to k = 1200; N2 for four values of C1; the probe on one member to
N = 2^20); the all-k, all-member content rests on the proof, re-derived by
hand in the report's part (c) and the grade's section 3. Tier 2 is not in
reach: no Lean declaration exists for L32.

**Filing edits.** `report.md` and `grade.md` are the reviewer's and the grader's
texts with wiki front matter prepended, each `title` its own heading. Inside the
report's Subject block, the extraction folder is described ("a frozen extraction
folder in scratch, not filed") instead of located; the code-location item names
this folder in place of the reviewer's scratch `work/` folder and runs the legs
from the repository root with `PYTHONPATH` at the repository root in place of
the review worktree's path; the author-evidence rerun item writes the review
worktree as `<worktree>` in the rerun line, adds one line glossing `<worktree>`
as the read-only worktree at `01e88d5a0`, keeps its label "verbatim line from
the assignment" (the line differs from the assignment's only in that
placeholder) and names the worktree neutrally in the `tools` resolution
sentence; and the Limitations bullet that said the programs "remain under the
scratch path named in the Subject block" says they remained in the reviewer's
scratch folder for the integrator to preserve. Inside the grade, the Report
graded line names `report.md` in this folder and places the `work/` location at
grading time, the Subject line names the review worktree neutrally, and the
Grader read set names the extraction folder neutrally. In the report's part (c)
3, one line break that left a `+` at the start of a line (read by the wiki lint
as a list marker) moved to the end of the line before it, whitespace only. The
grade's contract check locates the report's parts by line numbers of the
reviewer's text before filing; the front matter adds 17 lines and the
`<worktree>` gloss one more, so add 17 to find the same text through the rerun
line of the Subject block and 18 from the line after it on. Two decimal displays
in the report were repaired for the display gate (`collatz display-gate`), which
reads every `.md` byte under `collatz/`: in part (c) 3, the three-decimal
display of 4000/1121 now carries the ellipsis a rounded-down display must carry
(`3.568...`), its characters otherwise unchanged; in part (d), the exponent room
`1/2 - 7/160 - 3/100` is now followed by its exact value, 0.42625, in place of
the reviewer's 0.4425, which the expression does not equal; the room stays
positive, so the sentence's conclusion and the attack's outcome stand. No other
mathematical sentence changed, and no count, finding, verdict or condition
changed (the grade's count of 24 checks for `independent_checks.py` stands; the
program prints 23). The report's Finding 1 witnesses (`work/plant_c.py`,
`work/plant_d.py`, `work/sweep_power.py`) and the grade's first condition name
the reviewer's `work/` sub-folder as it was at review and grading time; its
files sit flat in this folder under the same names. The nine programs are
byte-identical to the reviewed and graded copies. These edits were made at
filing by an integrator who is neither the reviewer nor the grader, after the
grade was written; no name of a person, seat, session or harness was present to
remove. The extraction folder is not retained (the subject is
`git show 01e88d5a0:<path>`). Reviewer and grader are identified by role and
model only.
