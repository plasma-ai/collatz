---
name: theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/refutation_review_01e88d5a0
desc: |
  Independent refutation-charge whole-claim review of L12 at subject
  revision 01e88d5a0: the reviewer's report (verdict refutation-failed on
  the whole statement; five findings, none a defect of the statement or
  its proof) and the separate grader's grade (PASS; the tier-1 acceptance
  in force from its filing), both by fresh-context sessions identified by
  role and model, with the reviewer's two legs and six planted controls,
  the grader's check and recorded leg output; the record L12's tier 1
  cites.
tags: []
sources: []
created: 2026-09-18T11:30:00Z
updated: 2026-09-18T11:30:00Z
---

# theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/refutation_review_01e88d5a0

[[theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/_index|..]]

[[theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/refutation_review_01e88d5a0/grade|grade]]: Grade of the L12 refutation-charge whole-claim review at subject revision
01e88d5a0 by a separately spawned fresh-context session (Claude Fable
5.1): contract and independence checks (existence and identical/different
exposures ruled immaterial), hand re-derivations of the odd branch and of
Corollary B, a third-route brute enumeration, reruns of the author
evidence, the reviewer's legs and the six plants; grade PASS, verdict
refutation-failed confirmed, tier 1 accepted with filing conditions.

[[theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/refutation_review_01e88d5a0/grader_check.py|grader_check.py]]: ...

[[theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/refutation_review_01e88d5a0/leg_inversion.py|leg_inversion.py]]: ...

[[theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/refutation_review_01e88d5a0/leg_out.txt|leg_out.txt]]: ...

[[theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/refutation_review_01e88d5a0/plants/_index|plants/]]: The six planted controls of the L12 review: copies of the frozen
evidence/main.py at 01e88d5a0, each with one line changed (a wrong
branch residue, a swapped mod-18 table, a wrong map, a short scan, a
shifted odd element, odd n dropped from the scan), each exiting 1 in
quick mode; five are caught by the set-equality leg alone and one by the
table leg alone.

[[theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/refutation_review_01e88d5a0/remark_3adic.py|remark_3adic.py]]: ...

[[theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/refutation_review_01e88d5a0/report|report]]: Refutation-charge whole-claim review of L12 at revision 01e88d5a0 by a
fresh-context session (Claude Fable 5.1): the odd branch, exactness and
Corollary B re-derived by hand, the preimage sets recomputed by backward
inversion to m <= 2*10^5 and by brute filter to m <= 3000, a residue-class
certificate over all m with the mod-18 table symbolic, the 3-adic Remark
checked for j = 1..5, six planted defects; verdict refutation-failed, five
findings, none a defect of the statement or its proof.

***

**Subject.** L12 at revision `01e88d5a0`
(`01e88d5a0095d98557da460abc3b43cf79eda510`), read from a frozen extraction
of these paths: the `statement:` field of
`collatz/theory/g2_divergence/c1/L12_preimage_characterization/_index.md`
(lines 12 to 23; the card has no Conventions or Scope paragraph, the
statement carrying its own conventions, the charter map C on Z_{>=1} and
the tag `[map: C]`); `_proof.md`; `evidence/_index.md`; `evidence/main.py`;
and the L12 row of `collatz/standing.md` (as `standing_rows.md`;
`depends_on` is empty, so the extraction held no premise files). Beyond the
extraction the reviewer read `wiki/verification.md`, the Tiers section of
`wiki/anatomy.md` with that page's heading list, and the `tools` modules
the evidence imports (`tools/__init__.py`, `tools/core/__init__.py`,
`tools/core/maps.py` lines 1 to 140, `tools/core/harness.py`), and nothing
of the card beyond the statement field. The reviewer compared the
extraction's `_proof.md`, `evidence/_index.md` and `evidence/main.py` with
`git show 01e88d5a0:<path>` (identical; only identical/different printed)
and could not compare `statement.md` without opening the card; the grader
made that comparison (byte-identical to the card's `statement:` field at
`01e88d5a0`), confirmed the other three files and `standing_rows.md`
against the frozen revision, and confirmed that no `evidence/verify/`
folder existed under L12 at `01e88d5a0` and that the evidence index carried
no sentence recounting an earlier review. The extraction is not retained,
the subject being `git show 01e88d5a0:<path>`.

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable
5.1; `report.md`) ran ten attacks and returned **refutation-failed** on the
whole statement field. By hand: the odd branch (an odd preimage exists iff
m == 4 (mod 6), with the m == 1 (mod 6) trap, where (m-1)/3 is an integer
but even and not a preimage, and m = 1 giving 0, outside the domain),
exactness and distinctness (one preimage per parity class, 2m even and
(m-1)/3 odd), and Corollary B (the three lifts 4, 10, 16 of 4 mod 6 to
modulus 18 giving n = 6s+1, 6s+3, 6s+5). By machine (`leg_inversion.py`,
standard library only, C defined locally): the preimage sets recomputed by
backward inversion of the two branch equations with divisibility and
parity tests for every m <= 2*10^5 and by a brute filter
{n <= 3m+3 : C(n) = m} for every m <= 3000, both equal to the closed form;
the odd preimage's properties (odd, >= 1, distinct from 2m, C(n) = m,
n < m) and, for m not 4 mod 6, the integer (m-1)/3 being 0 or not a
preimage; a residue-class certificate over all six residues r mod 6 with
exact Fractions, symbolic in t for m = 6t + r, which covers every m; the
mod-18 table recomputed symbolically over every residue congruent to 4
mod 6 and checked to be the bijection {4, 10, 16} -> {1, 3, 5}, with the
non-vacuity of modulus 18 exhibited (m = 4 and m = 10 agree mod 6 but give
n = 1 and n = 3); consequences (A) and (B) attacked as their own surfaces
on the inverted relation to m <= 2*10^5; the edge cases m = 1 (preimage
set {2}), m = 4 ({8, 1}) and m = 7 ({14}); and the cousin 3n-1 mirror to
m < 3000. `remark_3adic.py` checks the proof-page Remark exactly for
j = 1..5 (n mod 3^j determined by m mod 3^{j+1} and not by m mod 3^j;
2m mod 3^j by m mod 3^j). The author evidence was rerun verbatim from the
frozen bytes with `tools` at the frozen revision (`--quick` exit 0,
8 checks; full exit 0, 8 checks; `--bogus` exit 2), and six planted
defects on copies of `main.py` each exit 1 in `--quick` mode. Five
findings, none a defect of the frozen statement or its proof: in
`main.py`'s `check_map`, the legs `props_ok`, `branch_ok` and
`transition_ok` are computed from the closed form and the constants, never
from the scanned relation, and the first clause of `branch_ok` is true by
construction, so a plant that corrupts the relation is caught by the
set-equality leg alone; the harness stays sound because that leg checks
`scanned[m] == expected` for every m first, and the table leg does catch a
wrong statement constant (Finding 1; minor, evidence hygiene, not
load-bearing); "backward C-tree" is undefined in the statement and the
preimage graph of C contains the cycle 1 -> 4 -> 2 -> 1, so it is not
literally a tree, the content "branching means two preimages" being fixed
by the surrounding sentence and Corollary A (Finding 2; informational);
the odd-branch paragraph's parenthetical reads awkwardly while the
argument is complete (Finding 3; cosmetic); the L14 link in the proof's
Remark is a forward pointer, mention-only and not a premise, so
`depends_on: []` is correct (Finding 4); the proof-page extras, the 3-adic
Remark and the cousin mirror, are outside the statement field and both
hold (Finding 5). The grader (separately spawned fresh-context session,
Claude Fable 5.1, distinct from author and reviewer; `grade.md`) found
every contract part present, resolved the reviewer's open `statement.md`
comparison, re-derived the odd branch and Corollary B by hand, ran a third
route (`grader_check.py`: brute enumeration of {n in [1, 2m] : C(n) = m}
for m <= 20000, consequences (A) and (B) on the brute sets, the residue
argument over all r mod 6 with the r = 1 trap for 50 values, the mod-18
table symbolically, and the edge cases), reran the author evidence with
the report's exact numbers, reran the reviewer's leg (`leg_out.txt`,
16 `[ok]` lines) and `remark_3adic.py`, diffed every plant against the
author program (each a single-line mutation) and reran each (exit 1, the
failure pattern as reported), confirmed Finding 1 by reading the code and
the L14 classification from the frozen proof bytes, and graded the report
**PASS**, verdict **refutation-failed** confirmed: the tier-1 acceptance of
L12, applying to the statement field, `_proof.md`, `evidence/_index.md`
and `evidence/main.py` as they stand at `01e88d5a0`. No tier 2: no Lean
declaration exists for L12.

**Independence.** The reviewer disclosed three exposures outside the
extraction: `git cat-file -e` existence checks on the L12 and L14 card
paths, `cmp` of three subject files against the frozen commit printing
only identical/different, and a `grep '^#'` over `wiki/anatomy.md` for its
headings. The grader ruled them **immaterial** by the content test: an
existence bit and an identical/different bit carry no mathematical
content, the anatomy headings carry none about L12, nothing in the report
could only have come from excluded material (the report never refers to
the card's Significance, Standing or Roadmap text, to the earlier review
the card's Standing then described, to L13 or L36, or to any research
page; every fact it uses traces to the frozen proof page or evidence
files), and no attack direction followed excluded material. Other
independence facts: fresh context; the reviewer had no part in
constructing L12, its proof or its evidence; no messages sent or received;
no delegation; no tree search; nothing under the review worktree or the
main checkout created, edited or deleted; the frozen commit resolves, the
worktree HEAD was that commit with a clean tree, and the three compared
subject files and `tools/` are identical to it. Interpreter: `python3`
3.13 with `PYTHONPATH` set to the frozen worktree so `tools` resolved to
the frozen copy, for reviewer and grader alike.

**Dependency rows.** `depends_on` is empty and the proof cites no claim in
the Claim, Corollary A or Corollary B arguments; the only `L<n>` reference
in the frozen proof bytes is L14 in the Remark, a forward pointer to later
bookkeeping that supports no proof step or statement sentence (Finding 4;
the grader confirmed). The report read `standing_rows.md` at `01e88d5a0`:
only L12's own row, proved, tier 0, no stale mark. No premise row exists to
read at filing; nothing is pending, so a single reading applies. This
filing sets L12's row to tier 1 on this record.

**Standing.** The grade's acceptance is in force from this landing: L12
stands at tier 1 citing `grade.md` and `report.md`; the card asserts no
tier of its own. The proof consumes no claim as a premise, so no premise's
later standing can make this acceptance stale under the standing rules.

**Reviewed bytes.** The `statement:` field, `_proof.md`,
`evidence/_index.md` and `evidence/main.py` are the reviewed bytes:
`git diff 01e88d5a0 HEAD -- collatz/theory/g2_divergence/c1/L12_preimage_characterization`
was empty before this filing. This filing changes the card's `tier:` line,
`updated:` stamp and body, adds the `evidence/verify/` pages and this
folder, and adds the `verify/` index row and a new `updated:` stamp to
`evidence/_index.md`; no mathematical text changed, and the statement
field, `_proof.md` and `evidence/main.py` are byte-identical to
`01e88d5a0`. The tightening of the branching leg that Finding 1 suggests
(testing `scanned[m]` rather than `expected`) and the wording the review
notes under Findings 2 and 3 are not made here; each is an edit to a
reviewed byte and, when made, is disclosed on the card's standing line
and, for the evidence, in `evidence/_index.md`; the acceptance stays in
force while the statement and proof are unchanged, as the grade's sixth
condition says.

**Legs.** `leg_inversion.py` is the reviewer's independent leg (standard
library only, no `tools` import, C defined locally): leg 1, backward
inversion of the branch equations against the closed form for m <= N
(N = 200000 by default, the first argument) and the brute filter for
m <= 3000, with the odd-preimage properties and the non-preimage check for
m not 4 mod 6; leg 2, the residue-class certificate over all r mod 6, the
even branch pinned, the mod-18 table symbolically over every residue
congruent to 4 mod 6 and the bijection check; leg 3, the edge table
m = 1..40 printed with brute preimages, the edge cases m = 1, 4, 7,
consequences (A) and (B) on the inverted relation, the CRT identity over
all residues, the non-vacuity of modulus 18 and the cousin mirror to
m < 3000. `remark_3adic.py` is the reviewer's exact check of the proof-page
Remark for j = 1..5. The six `plants/plant_*.py` are the reviewer's
planted-defect copies of the frozen `evidence/main.py`, described on
[[theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/refutation_review_01e88d5a0/plants/_index|the
plants/ page]]. `grader_check.py` is the grader's check (standard library
only; brute enumeration over [1, 2m], a third route distinct from the
author's forward scan and the reviewer's backward inversion). `leg_out.txt`
is the grader's recorded output of the reviewer's leg rerun. From the
repository root, with `W` this folder:

```sh
W=collatz/theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/refutation_review_01e88d5a0
python3 $W/leg_inversion.py 200000
python3 $W/remark_3adic.py
python3 $W/grader_check.py
```

`leg_inversion.py` prints 16 `[ok]` lines around the edge table and ends
`ALL CHECKS PASS`, exit 0 (about 10 s for the reviewer, about 1 s at this
filing); `remark_3adic.py` prints `remark holds j=1..5`, exit 0;
`grader_check.py` checks with `assert`, prints six check lines (five
`ok`, one `mismatches=[]`) and ends `ALL GRADER CHECKS PASS`, exit 0.
At this filing all three ran from the repository root with the
repository's `.venv` (Python 3.12) and exited 0, the leg's output
identical to `leg_out.txt`; the author evidence ran from the repository
root in both modes and ended `ALL CHECKS PASS (8 checks)`, exit 0, and
`--bogus` exit 2; the six plants ran in `--quick` mode and each exited 1
with the failure pattern the report states.

**What the record covers and does not.** A refutation-charge whole-claim
review of the statement, proof and author evidence as written at
`01e88d5a0`, under the full report contract: restatement, a checklist with
every mode and pattern given a verdict, three re-derived weakest steps,
the strongest attack (the m == 1 (mod 6) trap, where (m-1)/3 is an integer
but even, pressed by hand and on the inverted relation, with six planted
defects against the evidence), the dependency reading, and ten attacks
with runnable legs. The grade's PASS is the tier-1 acceptance of the whole
statement. It reads no other card, no research page and no
`evidence/verify/` folder; the machine legs are finite (the ranges above)
and the all-m content rests on the proof, re-derived by hand in the
report's part (c) and the grade's section 3, and on the residue-class
certificate, which covers every m. Tier 2 is not in reach: no Lean
declaration exists for L12.

**Filing edits.** `report.md` and `grade.md` are the reviewer's and the
grader's texts with wiki front matter prepended. Inside the report's
Subject block, the review worktree is named neutrally ("a read-only
worktree of that revision"), the extraction folder is described ("a frozen
extraction folder in scratch, not filed") instead of located, the
code-location item names this folder in place of the reviewer's scratch
location and runs the legs from it, and the plants' rerun line reads
`PYTHONPATH=<repository root>` in place of the review worktree's path; the
Limitations bullet on the leg's location says it was written in a review
scratch folder and its filed copy is in this folder. Inside the grade, the
Report graded line names `report.md` in this folder, the Subject line
names the review worktree neutrally, the section 3 parenthetical on the
grader program names `grader_check.py` beside this grade in place of a
`grader_work/` sub-folder, and the closing line says the grader work is
retained beside this grade. No mathematical sentence, count, finding,
verdict or condition changed. `leg_inversion.py`, `remark_3adic.py`,
`grader_check.py`, `leg_out.txt` and the six plants are filed unchanged;
the report's `work/` and the grade's `grader_work/` were scratch
sub-folders at review and grading time, whose files sit flat in this
folder, the plants under `plants/` as the reviewer kept them. Not
retained: the extraction folder (the subject is
`git show 01e88d5a0:<path>`). Reviewer and grader are identified by role
and model only.
