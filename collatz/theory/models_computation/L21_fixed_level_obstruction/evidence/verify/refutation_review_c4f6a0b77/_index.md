---
name: theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77
desc: |
  Refutation-charge whole-claim review of L21 at c4f6a0b77: the reviewer's
  report (verdict refutation-failed; six findings, none a counterexample or
  an unproved load-bearing step) with four runnable legs and ten planted
  controls, and the separate grader's grade (PASS; the tier-1 acceptance,
  with the realization witness added to the proof page as its first
  condition) with the grader's own check, both by fresh-context sessions
  identified by role and model; the record L21's tier 1 cites.
tags: []
sources: []
created: 2026-09-18T13:45:00Z
updated: 2026-09-18T14:16:56Z
---

# theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77

[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/_index|..]]

[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/dip_law.log|dip_law.log]]: ...

[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/dip_law.py|dip_law.py]]: ...

[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/extra_checks.log|extra_checks.log]]: ...

[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/extra_checks.py|extra_checks.py]]: ...

[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/grade|grade]]: Grade of the L21 refutation-charge review by a separately spawned
fresh-context session (Claude Fable 5.1): contract and independence checks,
reruns of the author evidence, the reviewer's legs and planted controls, and
the grader's own pure-Python check of the claim; grade PASS, tier 1 for L21
at c4f6a0b77 under four filing conditions (the realization witness on the
proof page, L20 confirmed tier 1 at filing, the record filed with
repository-relative paths, the card reconciled), no tier 2.

[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/grader_check.log|grader_check.log]]: ...

[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/grader_check.py|grader_check.py]]: ...

[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/indep_counts.log|indep_counts.log]]: ...

[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/indep_counts.py|indep_counts.py]]: ...

[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/mutants/_index|mutants/]]: The ten planted controls of the L21 review as unified diffs against the
frozen evidence main.py at c4f6a0b77, each with its recorded full-mode
output: two wrong anchors, a non-strict and an off-by-one survival test,
the threshold shifted down and up, a wrong DFS rho recurrence, a shifted
Beatty check, a parent-level DFS survival test and an append-1 survival
override -- seven caught (exit 1), three uncaught (exit 0), the uncaught
ones mathematical no-ops or below the straddle leg's resolution.

[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/planted_control.sh|planted_control.sh]]: ...

[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/report|report]]: Refutation-charge whole-claim review of L21 at c4f6a0b77 by a fresh-context
session (Claude Fable 5.1): thirteen attacks, four runnable exact-arithmetic
legs (recounts of N3(k) by independent routes, the dip law with the
realization witness, the threshold form against iterated orbits, the scope
and consequence sentences) and ten planted controls; verdict
refutation-failed, six findings, none a counterexample or an unproved
load-bearing step; L20 the one consumed premise, tier 1 at c4f6a0b77.

[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/threshold.log|threshold.log]]: ...

[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/threshold.py|threshold.py]]: ...

***

**Subject.** L21 at revision `c4f6a0b77`
(`c4f6a0b771395d71e2b878808c0170387a44842f`), read from a frozen extraction
of these paths: the `statement:` field of
`collatz/theory/models_computation/L21_fixed_level_obstruction/_index.md` with
the card's Conventions and Scope paragraphs (`statement.md`; the card itself
was not opened); `_proof.md`; `evidence/_index.md`; `evidence/main.py`; the
`statement:` field of
`collatz/theory/models_computation/L20_dk_exactly_regular/_index.md`, the one
declared premise (`premises/L20_statement.md`); and the L20 and L21 rows of
`collatz/standing.md` at `c4f6a0b77` (`standing_rows.md`); with, as required
input, `tools/` at the same revision (`__init__.py`, `constants.py`,
`core/__init__.py`, `core/words.py`, `core/orbits.py`, `core/harness.py`,
`core/maps.py`, the definitions the evidence imports) and
`wiki/verification.md` and the Tiers section of `wiki/anatomy.md` as the
contract. The grader diffed the extraction against the worktree at
`c4f6a0b77`: `_proof.md`, `evidence/main.py` and `evidence/_index.md`
byte-identical; the statement field, Conventions paragraph and Scope paragraph
identical to the card's text; the L20 statement identical to the L20 card's
field; the standing rows matching `collatz/standing.md`. The extraction is not
retained, the subject being `git show c4f6a0b77:<path>`; neither the report
nor the grade records a preparer note or a redaction inside a supplied file
(L21 had no `evidence/verify/` folder at `c4f6a0b77`, so `evidence/_index.md`
traveled whole).

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable 5.1;
`report.md`) returned **refutation-failed** after thirteen attacks. It
restated all three clauses with their quantifiers, the never-dipped definition
with its range issue flagged, both anchors with their truncations, both
directions of "exactly", the threshold form, the n = 1 realization and the
Scope sentences; re-derived by hand the dip law with its b = 1 and equality
cases, the threshold form and the realization of every Beatty level; ran the
author evidence verbatim (quick 14 checks, full 17 checks, exit 0); and
rebuilt the claim by routes sharing no primitive with the page: N3(k) for
every k <= 20 by vectorized orbit enumeration of all n in [2^20, 2^21) under
the actual map T with no parity-word DP, N3(k) to k = 40 by a backward
memoized recursion on the `bit_length` primitive, and the partition identity
2^k = N3(k) + sum_j FD(j) 2^{k-j} to k = 40, all agreeing on 27,328 and
6,402,835,000 and on both exact truncations (attacks 2 and 3); the Terras
bijection at k = 20 under (3, +1) and k = 16 under (3, -1) (attack 4); the
dip law exhaustive over states to j = 400 and the general realization witness
1^a 0^{j-1-a} to a = 3000 (attacks 5 and 6); the threshold form on every
first-dip class to j = 14 (142 classes) with T^j(n) computed by iterating the
map, n = 1 the only tight member found (attack 8); the consequence sentence
of (i) on the 734 never-dipped classes mod 2^14 (attack 9); the Scope
sentences, with the (3, +1) and (3, -1) never-dipped counts coinciding (2114)
while no residue mod 2^16 is never-dipped under both (attack 10); a static
reading of the evidence program (attack 11); and ten planted controls on the
author harness (attack 12), seven caught and three uncaught, the uncaught ones
mathematical no-ops or below the straddle leg's resolution. Six findings, none
a counterexample, an unproved load-bearing step or a checklist failure that
survives: the never-dipped definition "for every j <= k" literally admits
j = 0, where 1 > 1 fails, while the statement's own gloss chi(n) > k, the
proof's Step 1 and the evidence's DP all fix the reading 1 <= j <= k, under
which every clause holds (F1, wording); the proof page argued the realization
direction of "exactly" in (ii) only "in the computed range", the checklist
item "finite verification cited as more than base-case coverage", closed by
the reviewer's witness valid for all a >= 0 (F2); the evidence's straddle leg
fixes N_p only to within the class spacing 2^j, a +1 shift of the threshold
passing all 791 classes to j = 16 because N_p is never itself a member, the
exact formula resting on the re-derived algebra T^j(n) - n =
(rho_p - d_p n)/2^j (F3); two harness legs are arithmetic identities no DP
state can falsify (F4); L20 is the one consumed premise, definitional plus a
one-line algebraic consequence, both re-derived, and L22, L492 and L493 are
context only (F5); and the evidence index's `main.py` row carries no
description (F6). The grader (separately spawned fresh-context session,
Claude Fable 5.1; `grade.md`) found every contract part present and
independence established, reran the author evidence from the frozen bytes
(14 and 17 checks, exit 0), the four reviewer legs (each `ALL PASS`, exit 0,
printed values matching the report) and the planted controls (outcomes
exactly as reported), and checked the claim by its own pure-Python script
iterating T (`grader_check.py`): a brute-force census over all 2^k classes
for every k <= 14 against a backward recursion to k = 40, both anchors and
truncations exact, the dip law exhaustive over states to j = 300 with the
equality case at (0, 1) only, the realization witness to a = 1500, the
threshold form on all 57 first-dip classes to j = 12 with no earlier descent,
the n = 1 data and the consequence sentence at k = 12; graded the report
**PASS**: the verdict refutation-failed is warranted. The grade asserts
**tier 1 for L21 at `c4f6a0b77`** under four filing conditions, none
concerning the truth of the statement (the realization witness on the proof
page; L20 confirmed at tier 1 without a stale mark at filing; the record
filed with repository-relative paths and the numpy note; the card
reconciled); no tier 2, no Lean declaration existing for L21.

**Rulings on the findings.** F1: a real wording imprecision, not a false
statement; the recommended edit is not a condition of the grade. F2: a real
gap in the proof page, honestly qualified there; the statement is true and the
closure is elementary, so its inclusion on the proof page is the grade's first
condition rather than a reason to withhold; made in this filing. F3 and F4:
informational, confirmed by the grader's own mutant reruns (m6 uncaught, m5
caught); no condition. F5: agreed. F6: cosmetic; recommended edit. Verifier
quotations, the grader's own check: the card's Standing paragraph at
`c4f6a0b77` described an earlier fresh-context review of which no report,
grade or record was retained and said it warranted no tier, accurately at that
revision; reconciled at this filing to cite this record (the grade's fourth
condition).

**Independence.** Fresh context on both sides: the reviewer was given only the
assignment, the extraction, the two law pages and `tools/`; had not built on,
helped construct or previously reviewed L21 or L20; received no messages,
delegated nothing, ran two searches confined to `wiki/anatomy.md` and
`tools/`, and wrote nothing under the worktree (the author's `main.py` was
mutated only in scratch copies). The grader was spawned separately with only
its assignment; it also read L20's proof page Steps 0 and 1 and the L20
`evidence/verify/` index (the grader is not blind), the reviewer's scripts and
mutated copies, and wrote only the grade and its check script. The preparer's
removals from the reviewer's subject are the card body beyond the statement
field and its Conventions and Scope paragraphs (Significance, Area frame, How
to verify, Standing, Roadmap, Next and Research) and the front-matter tier;
nothing was redacted inside a supplied file. Exposure: none disclosed, none
found by the grader's content test (every citation of L20, L22, L492 and L493
traces to a sentence in the extraction; the numerical content is produced by
the reviewer's retained scripts, which the grader reran). No materiality
ruling was needed.

**Dependency rows.** `depends_on: [L20]`. As read: the report read
`standing_rows.md` at `c4f6a0b77`, where L20 is `proved`, tier 1, with no
`standing: stale` mark, and L21 `proved`, tier 0; the grader read the live
ledger at the same revision, which reads the same, and the L20 card's
`tier: 1` with its graded record under
`evidence/verify/refutation_review_01e88d5a0/`. As live at this filing:
`collatz/standing.md` at `c4f6a0b77`, the tip this filing builds on, reads
`| L20 | dk exactly regular | models_computation | proved | 1 |  |`, so the
grade's second condition is met and the premise-falls rule is not engaged.
Classification: the proof cites L20's proof page for the Terras bijection
(step 0) and the threshold form n d_p > rho_p (steps 1 and 2); the report
re-derived and re-verified both (attacks 4 and 8) and classifies the citation
as definitional-plus-elementary rather than a consumed result; under either
classification part (e) is met. L22, L492 and L493 are context only. This
filing sets L21's row to tier 1 on this record.

**Standing.** The grade's acceptance is in force from this landing: L21 stands
at tier 1 citing `grade.md` and `report.md`; the card asserts no tier of its
own, and this filing supplies none. The grade was written on L20's tier-1
standing; should L20 later fall to tier 0 for want of a retained record rather
than by refutation, the acceptance stays in force and the card discloses the
premise's live standing, under the standing rules.

**Reviewed bytes.** The acceptance covers the `statement:` field, the
Conventions and Scope paragraphs, `_proof.md`, `evidence/_index.md` and
`evidence/main.py` of L21 exactly as at `c4f6a0b77`:
`git diff c4f6a0b77 HEAD -- collatz/theory/models_computation/L21_fixed_level_obstruction`
was empty before this filing. This filing changes one reviewed passage, as the
grade's first condition requires: in `_proof.md` the parenthesis closing
Step 2 ("the dipping a exists and the survivor count f_{j-1}(a) at that a is
positive in the computed range") is replaced by the general realization
witness (for a >= 0 and j = bit_length(3^a), the word 1^a 0^{j-1-a} survives
levels 1 to j - 1 and dips on appending 0 at j), the argument of the report's
section (c) item 3, which the grade re-derived; nothing else in `_proof.md`
changed apart from its `updated:` stamp, and the card's standing line says so.
The filing also changes the card's `tier:` line, `updated:` stamp and body, adds
the `verify/` pages (whose link rows, and the `verify/` row and new `updated:`
stamp of `evidence/_index.md`, the wiki tool writes) and adds this folder. The
optional edits the grade names (F1's "for every 1 <= j <= k" in the statement
field and at the proof's opening definition; F6's description) are not made;
each is an edit to a reviewed byte, and when one is made the card's standing
line must say that the current text differs from the reviewed text and by
exactly what.

**Legs.** `indep_counts.py` is the reviewer's recount of N3(k) by three routes
(orbit enumeration with numpy, backward recursion, partition identity) with
the exact truncations, the trailing zeros of N3(40) and the Beatty list;
`dip_law.py` the dip law exhaustive over states to j = 400, the equality
case, the realization witness to a = 3000 and the level-0 boundary;
`threshold.py` the threshold form by residue enumeration to j = 14 against
iterated orbits and the n = 1 data; `extra_checks.py` the straddle-leg
resolution census to j = 16, the (3, -1) coincidence at k = 16 (numpy), the
consequence sentence at k = 14 and the two forms of never-dipped.
`grader_check.py` is the grader's check, pure Python with no repository
import. `indep_counts.py` and `extra_checks.py` need numpy; `dip_law.py`,
`threshold.py` and `grader_check.py` are standard library only. The author
evidence imports `tools` from the repository root, which `PYTHONPATH`
supplies; the repository's `.venv` has what `tools` needs but no numpy, so
the two numpy legs take an interpreter that has it. From the repository root:

```sh
E=collatz/theory/models_computation/L21_fixed_level_obstruction/evidence
W=$E/verify/refutation_review_c4f6a0b77
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 $E/main.py --quick
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 $E/main.py
python3 $W/indep_counts.py
python3 $W/dip_law.py
python3 $W/threshold.py
python3 $W/extra_checks.py
python3 $W/grader_check.py
sh $W/planted_control.sh
```

The author evidence ends `ALL CHECKS PASS (14 checks)` in quick mode and
`ALL CHECKS PASS (17 checks)` in full mode, exit 0. Each reviewer leg prints
`[ok]` lines (16, 7, 12 and 6) and ends `ALL PASS`, exit 0; `grader_check.py`
prints the N3(1..20) sequence and 34 `[ok]` lines and ends `ALL PASS`,
exit 0; `planted_control.sh` prints one verdict line per control and exits 0
whatever the controls do. At this filing all ran from the repository root:
the author evidence with the repository's `.venv` (Python 3.12) and with
Python 3.13, exit 0 in both modes; the reviewer's legs and the grader's check
with Python 3.13 and numpy 2.5.1, exit 0 (`dip_law.py` in about 14 s, the
others in under 2 s). Their outputs are filed beside them as `<leg>.log`,
recorded at this filing from the filed copies; the reviewer's and the
grader's own runs were not captured to files, and every value the report and
the grade quote (the N3(1..20) sequence, N3(40) = 6,402,835,000, the 142
first-dip classes to j = 14, the 734 never-dipped residues mod 2^14, the 791
classes to j = 16 with N_p a member of none, 2114 = 2114) appears in these
outputs.

**Planted controls.** The ten controls of attack 12 are filed as unified diffs
on
[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review_c4f6a0b77/mutants/_index|the
mutants/ page]], each with its recorded full-mode output and the
reconstruction line (`git show c4f6a0b77:<path>` into an empty folder,
`patch -p1`, then `PYTHONPATH=<repository root> python3 main.py`);
`planted_control.sh` regenerates the mutated copies from its own mutation
list in a temporary folder and prints each verdict. At this filing every
control, reconstructed by that line and by the script, gave the outcome the
report states: m1, m2, m4, m5, m8 and m9 caught with the FAIL lines the report
counts, m7 caught by its divisibility assertion (exit 1, no FAIL line), and
m3, m6 and m10 uncaught (exit 0) for the reasons Findings 3 and 4 give.

**What the record covers and does not.** A refutation-charge whole-claim
review of the statement, proof and author evidence at `c4f6a0b77` under the
full report contract: restatement, a checklist with every mode and pattern
(the Collatz-specific 2-adic item included) given a verdict, three re-derived
weakest steps (the dip law with its b = 1 and equality cases, the threshold
form, the realization of every Beatty level), the strongest attack (the exact
anchors recounted by structurally different routes, the threshold attacked by
iterated orbits, the range boundary of the definition), the dependency
reading, and thirteen attacks with runnable legs and planted controls. The
grade's PASS is the tier-1 acceptance of the whole statement. Its finite
checks stop where the report's Limitations say (orbit enumeration to k = 20;
recursion and identity to k = 40; thresholds to j = 14; the dip law over
states to j = 400; the witness to a = 3000; the (3, -1) coincidence at
k = 16); the general arguments re-derived in the report's section (c) and by
the grader cover all j and a, the counts being asserted as counts to k = 40
only. Timing figures are one machine's. It asserts no tier 2.

**Filing edits.** `report.md` and `grade.md` are the reviewer's and the
grader's texts with wiki front matter prepended. Inside the report's Subject
block, the review worktree is named neutrally ("the read-only worktree of
that revision"), the extraction folder is described ("a frozen extraction
folder in scratch, not filed") with its six files instead of located, the
code-location item names this folder in place of the reviewer's scratch
location and describes the planted controls in their filed form, and the
author rerun line reads `PYTHONPATH=<repository root>` in place of the
worktree path; attack 12's parenthetical and the Independence section's two
scratch references name `mutants/` and this folder. Inside the grade, the
Report graded line names `report.md` in this folder, the Subject line names
the worktree neutrally, and the grader's script line names `grader_check.py`
in this folder. No mathematical sentence, count, finding, verdict or condition
changed. The grade's section 1 locates the report's parts by the line numbers of
the reviewer's text as graded; in the filed copy the front matter and the
rewordings above move the Subject heading down 17 lines, the Restatement and
Attacks headings 19, and every heading from Findings to Independence 20. In
`planted_control.sh` the three machine-local lines (the extraction's `main.py`,
the scratch work folder, the worktree put on `PYTHONPATH`) are replaced by the
repository root found from the file's own location, the frozen `main.py` fetched
with `git show c4f6a0b77:<path>` and a temporary work folder, with a comment
saying so; the mutation list and the run-and-report logic are unchanged.
`grader_check.py` is the grader's check script filed under this name, unchanged;
the four reviewer legs are filed unchanged. The ten unified diffs under
`mutants/` are the mutated copies' differences from the frozen `main.py`, each a
one-line change checked at this filing to apply to `git show c4f6a0b77:<path>`;
the logs beside them and beside the legs were recorded at this filing as
described above, and in `m7_rho_recurrence.log` the temporary folder in the
traceback is written `<work folder>`. Not retained: the extraction folder and
the mutated copies. Reviewer and grader are identified by role and model only.
