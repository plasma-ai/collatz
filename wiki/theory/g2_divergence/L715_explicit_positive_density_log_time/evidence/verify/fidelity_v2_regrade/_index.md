---
name: theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/fidelity_v2_regrade
desc: |
  Fresh whole-statement fidelity review of L715 against the default branch
  as committed at 2026-11-11T00:13:33Z: the reviewer's report (verdict
  faithful, no defect), the separate grader's grade (PASS; tier 2 asserted,
  bound to the non-author clean gate of 2026-11-11 filed here) with its
  checks and Lean probe, and the earlier void grade made before the report
  was filed; both by fresh-context sessions named by role and model; one
  exposure, a folder name, ruled immaterial.
tags: []
sources: []
created: 2026-11-11T02:54:00Z
updated: 2026-11-11T03:54:09Z
---

# theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/fidelity_v2_regrade

[[theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/_index|..]]

[[theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/fidelity_v2_regrade/check_assignment_appendices.py|check_assignment_appendices.py]]: ...

[[theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/fidelity_v2_regrade/check_assignment_appendices_output.txt|check_assignment_appendices_output.txt]]: ...

[[theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/fidelity_v2_regrade/check_clean_gate.py|check_clean_gate.py]]: ...

[[theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/fidelity_v2_regrade/check_clean_gate_output.txt|check_clean_gate_output.txt]]: ...

[[theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/fidelity_v2_regrade/check_subject.py|check_subject.py]]: ...

[[theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/fidelity_v2_regrade/check_subject_output.txt|check_subject_output.txt]]: ...

[[theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/fidelity_v2_regrade/clean_gate|clean_gate]]: The non-author clean gate of 2026-11-11 for L715's re-grade: the
committed Lean gate in clean mode over a fresh archive of the default
branch as committed at 2026-11-11T00:13:33Z, run from 01:00:38Z to
01:15:30Z, exit 0, AUDIT PASS over 55 claims with 0 compiler axioms,
and the self-test passed.

[[theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/fidelity_v2_regrade/grade|grade]]: Grade of the L715 whole-statement fidelity review by a separate
fresh-context session (Claude Opus 5.5): filing, assignment, contract
and independence checks, the exposure ruled immaterial, a Lean probe
proving the statement equivalent to the prose with six failing
mutations, and the clean gate checked against the audited tree; grade
PASS, verdict faithful, tier 2 asserted bound to the clean gate of
2026-11-11.

[[theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/fidelity_v2_regrade/lean_probe/_index|lean_probe/]]: The grader's Lean probe for L715's fidelity grade: GradeProbe.lean,
which compiles the subject's Core, Constants and Statement files and
proves the statement equivalent to a transcription of the statement
field and the constants equal to a transcription of Section 8; the six
mutation legs under mutations/, each required to fail; the runner
script; and the captured output, the probe passing and every mutation
failing.

[[theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/fidelity_v2_regrade/report|report]]: Whole-statement fidelity review of L715 against the default branch as
committed at 2026-11-11T00:13:33Z, by a fresh-context session (Claude
Opus 5.5): restatement, checklist verdicts, three weakest steps, the
recipe's call sites traced through Sections 8.1 and 8.2 and six further
attacks, all failed; verdict faithful, no defect found.

[[theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/fidelity_v2_regrade/void_grade|void_grade]]: The first grade of the L715 whole-statement fidelity review, made
before the reviewer's report was filed, by a fresh-context session
(Claude Opus 5.5): the assignment sound, the record holding no report,
so grade VOID with no verdict and no tier warranted.

***

**Subject.** L715's whole statement as it stood on the default branch as
committed at 2026-11-11T00:13:33Z, read from a frozen extraction of these
repository paths: from
`wiki/theory/g2_divergence/L715_explicit_positive_density_log_time/_index.md`
the `id:`, `statement:`, `lean:` and `depends_on:` fields and the two Scope
paragraphs ("Exact scope." and the paragraph after it); the Lean modules
`Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Statement`,
`.Constants` and `.Proof` (the last read for the type of the claim only) under
`lean/Collatz/G2Divergence/L715_ExplicitPositiveDensityLogTime/`, and
`Collatz.Core` with its four submodules (`lean/Collatz/Core.lean` and
`lean/Collatz/Core/`); the toolchain files `lean/lean-toolchain`,
`lean/lakefile.toml` and `lean/lake-manifest.json`; the L715 row of
`lean/Manifest.json`, whose declarations are `Collatz.L715.statement` and
`Collatz.L715.claim`; and extracts of
`library/mazur_2026_positive_density_log_time/section_8.md` and
`library/mazur_2026_positive_density_log_time/mazur_2026_positive_density_log_time_v2_1.md`
(the paper's Section 8 through the paragraph after display (8.6)). The card's
front-matter status and tier, its Standing, Roadmap and other body paragraphs,
the proof page and the evidence were not supplied. The examined text is on the
default branch's first-parent history at that time, so the record names it by
these paths and that UTC time and keeps no snapshot; the grader's checks
resolve the revision with `git rev-list -1 --first-parent
--before='2026-11-11T00:13:34Z' origin/main`. The charge is whole-statement
fidelity: whether `Collatz.L715.statement` renders the whole `statement:` field
with its convention sentence, its `[map: C]` tag and the Scope paragraphs, and
whether `Collatz.L715.claim` has exactly that type. Proof validity is outside
the charge; the Lean build, the axiom audit and the clean gate carry it.

**Verdict and grade.** The reviewer (fresh-context session, Claude Opus 5.5;
[report](report.md)) read the Lean source against the prose and the Section 8
recipe, ran no computation and no Lean probe, and returned the verdict
**faithful**: "The Lean declaration Collatz.L715.statement renders the whole
statement faithfully, clause by clause. ... Collatz.L715.claim has exactly that
statement as its type. No defect was found." Its strongest attack traced every
call site of the constant recipe through Sections 8.1 and 8.2 for a silent swap
of positional arguments, and failed; six further attacks (the map's identity,
the imports, the claim's type, vacuity, quantifier order, hidden hypotheses)
also failed. Its weakest steps are the integer sixth root and ceiling log, the
truncated subtractions, and the counting clause. The grader (separately spawned
fresh-context session, Claude Opus 5.5; [grade](grade.md)) checked the filing,
the assignment against the exclusions and the contract, every part of the
report contract and the independence record, and graded the review **PASS**:
"The reviewer's report meets the whole report contract, the assignment meets
the exclusions and the contract, and the independence record holds. The one
exposure, a folder name, is immaterial (Section 4). The clean gate covers the
tree whose declaration the review audited (Section 8). **I assert tier 2 for
L715**, bound to that dated clean gate (Section 9)." Its own Lean probe
(`lean_probe/`) compiled the subject's Core, Constants and Statement files at
the pinned toolchain and Mathlib and proved `Collatz.L715.statement` equivalent
to its own transcription of the `statement:` field, the corpus constants equal
to a symbol-by-symbol transcription of Section 8, `Nat.nthRoot 6` the floor
sixth root and `Nat.clog 2` the ceiling `log_2`, the clock real division
(10.46), and the spot values the Scope paragraph names; six mutation legs, one
per clause, each fail at the step that clause controls. It records one citation
slip in the report, `Nat.pow_nthRoot_le` for the pinned Mathlib's
`Nat.pow_nthRoot_le_iff`, with the meaning stated right.

**Independence.** The reviewer received only the assignment and the frozen
subject folder, read every file in that folder and nothing else (not the
repository, Mathlib's source or the web), ran no search, and found the subject
unchanged from start to end of the review by checksum lists the grader
recomputed. The exposure, as the report states it: "listing the commissioning
folder to find subject/ showed the name of a sibling folder, clean_gate/. I did
not open it; only its name reached me, and the name carries no mathematical
content. The session context also held general organisation-wide working
instructions with no claim content." The grader's ruling: "**Materiality
ruling: immaterial.** Under the content test, nothing in the report could only
have come from that folder name. The name shows only that a clean-gate folder
existed. It carries no result and no mathematics. The report relies on no gate.
No attack or verdict takes its direction from it. The organisation-wide
instructions carry no content about L715." The grader was distinct from the
author, the preparer, the reviewer and the clean-gate runner, read no earlier
review or grade of L715 and none of the card's Standing, Status, History or
Roadmap text, and discloses three departures from its instructions, none
touching the subject: two temporary files written outside its grading folder
and deleted; read-only git commands beyond `git show` (`rev-parse`,
`rev-list`, `log`, `ls-tree`); and, for its probe, a prebuilt Mathlib and its
dependencies read from another local checkout's Lake packages folder after it
checked each package at its pinned revision with a clean source tree, using no
build product of this repository. The reviewer and the grader are identified by
role and model only.

**Clean gate.** [clean_gate.md](clean_gate.md) is the non-author clean gate of
the reviewed tree: `lean/scripts/gate.sh --clean` over a fresh archive of the
default branch as committed at 2026-11-11T00:13:33Z, run on 2026-11-11 from
01:00:38Z to 01:15:30Z, after the artifacts landed, by a runner who is not an
author of L715's Lean files and is distinct from the reviewer and the grader:
exit 0, "Build completed successfully (9555 jobs).", "audited 18101 constants
in 624 modules, 55 claims, 0 compiler axioms: AUDIT PASS", all 19 refusal
fixtures and the control of the self-test passed. The L715 row of
`lean/Manifest.json` lists the axioms `propext`, `Classical.choice` and
`Quot.sound` and no compiler axioms, so the card carries no
`assumes: compiler`. The grader's `check_clean_gate.py` read the gate's
captured log and confirmed that the gated revision, its tree and its `lean/`
subtree are those of the reviewed revision, that the run re-executed rather
than reading a cached result, and that no build input under `lean/` changed on
the default branch after that revision up to its head on 2026-11-11.

**Dependency rows.** None. The card's `depends_on:` and the manifest row's
`depends` are both empty; the statement side imports only `Collatz.Core`, the
claim's own Constants module and Mathlib, and no file of the claim's Lean folder
names another claim's namespace. No ledger row bears on the verdict.

**Standing.** The grade's tier assertion is in force from this filing: L715
stands at tier 2 on this fidelity review and grade, bound to the Lean tree that
the clean gate of 2026-11-11 checked, the default branch as committed at
2026-11-11T00:13:33Z, and keyed to the build inputs under `lean/`. The warrant
carries forward over later changes to those inputs only under the carry-forward
rule of `docs/verification.md` "Exact subjects and durable evidence". The
reviewed tree includes the change that moved the project to Lean v4.34.1 and
gave the L715 row's surface the boundary entry `PProd`, so that change no
longer ends coverage. The exposure and its ruling above are part of the
acceptance.

**What the record covers and does not.** A whole-statement fidelity review:
the map, both positivity clauses, the quantifier over every natural X >= X0,
the strict positive count range, the 523/50 natural-log clock with k = 0
allowed and one step per application of the ordinary map, the inequality
against cX, the definition of c and X0 by the Section 8 recipe, and the type of
`Collatz.L715.claim`. It does not audit the proof, which the Lean build and the
axiom audit carry; it does not compare the card with the paper's Theorem 1.1,
which was not in the subject; and it does not assess the card's Standing,
Roadmap or the research collection.

**Void grade.** [void_grade.md](void_grade.md) is a grade of this record
before `report.md` was filed: a fresh-context grader (Claude Opus 5.5) found
the reviewer's folder holding no report, only two scratch checksum lists, and
graded the review **VOID** with no verdict and no tier warranted, while finding
the assignment sound. It is part of the record; the PASS grade above was made
after the report was filed. Its own check programs are not filed.

**Filing edits.** The reviewer returned its report as text rather than writing
the file, and the commissioner filed that text verbatim as `report.md`, from the
report's title line to the end, adding only a final newline. `report.md`,
`grade.md`, `void_grade.md` and `clean_gate.md` carry wiki front matter
prepended at filing (name, title from each one's own heading, desc, tags,
sources, created and updated stamps). One blank line is inserted before each of
four list items in `report.md` (in its Subject block, its other attacks and its
two dependency lists) and two in `grade.md` (Section 2's second item and Section
6's item on the claim's type), each list following a line of text, which the
wiki lint reads as a wrapped list marker; no character changes, and `report.md`
is otherwise unchanged. Inside `grade.md`: the sentence locating relative paths
names "the commissioning folder (not filed)" in place of the commissioning
folder's workspace path; the default branch is named in place of the remote ref
in three prose places (the live standing item, Section 7 and the Section 8
heading item), the rerun commands keep `origin/main`; the report item names
`report.md` in this record folder in place of the commissioning folder's
`review/report.md`; the clean-gate item and Section 9 name `clean_gate.md` in
this record folder in place of the commissioning folder's record, log and
wrapper; and Section 8's hygiene note drops one qualifying word before
"repository's name". Inside `void_grade.md`, the assignment, the frozen subject,
the reviewer's record and the rerun's starting folder are named as parts of "the
commissioning folder (not filed)" in place of their workspace paths. Inside
`clean_gate.md`, as the grade's filing requirement directs, the gated commit,
tree and `lean/` subtree ids are replaced by the commit's UTC time,
2026-11-11T00:13:33Z, and the repository's name by "the default branch"; the
Mathlib commit is named as the revision `lean/lake-manifest.json` pins; a
register reference is removed from its opening sentence; the command names the
gate script, its environment and the Lean build lock in place of the host's
lock-wrapper scripts; and the files item says the captured log and the runner's
wrapper are kept outside the repository. Not filed: the reviewer's returned
message record, its scratch checksum lists, the filing note as a file, the
gate's captured log and the runner's wrapper (host paths, a launch command and a
chronological log), the void grade's own checks, the assignment and the frozen
extraction. The grader's programs and outputs are filed byte-identical:
`check_subject.py`, `check_assignment_appendices.py` and `check_clean_gate.py`
are commission-time checks that read the commissioning folder's subject, review
folder, assignment and gate log, which an ordinary clone does not hold; they are
historical, and they read the commissioning folder and the repository as
committed at 2026-11-11T00:13:33Z (`check_clean_gate.py` also the default
branch's head) on 2026-11-11; `lean_probe/run_probe.sh` reruns from its folder
with a Lake packages folder at the pinned dependency revisions and, as its
subject folder, any checkout of the repository at the reviewed revision (`bash
run_probe.sh <packages> <checkout>`).
