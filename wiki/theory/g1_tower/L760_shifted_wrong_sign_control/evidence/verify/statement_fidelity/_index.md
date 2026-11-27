---
name: theory/g1_tower/L760_shifted_wrong_sign_control/evidence/verify/statement_fidelity
desc: |
  Independent whole-statement fidelity audit of `Collatz.L760.claim` as of
  2026-11-04T22:23:03Z: the reviewer's report (verdict refutation-failed)
  and the separate grader's grade (PASS, tier 2 asserted), both fresh-context
  and identified by role and model, with their assignments; the non-author
  clean gate of 2026-11-04 it relies on is filed under L786.
tags: []
sources: []
created: 2026-11-04T23:07:08Z
updated: 2026-11-11T19:42:53Z
---

# theory/g1_tower/L760_shifted_wrong_sign_control/evidence/verify/statement_fidelity

[[theory/g1_tower/L760_shifted_wrong_sign_control/evidence/verify/_index|..]]

[[theory/g1_tower/L760_shifted_wrong_sign_control/evidence/verify/statement_fidelity/assignment|assignment]]: The reviewer's assignment for the L760 whole-statement fidelity audit as of 2026-11-04T22:23:03Z: the refutation charge, the frozen extraction's paths, the consumed rows (none), the checks allowed, the exclusions and the report's sections.

[[theory/g1_tower/L760_shifted_wrong_sign_control/evidence/verify/statement_fidelity/grade|grade]]: Grade of the L760 whole-statement fidelity audit by a separately spawned fresh-context grader (Claude Opus 5.5): assignment, contract and independence checks (no exposure), the readings of the coprime polynomials as P and Q and of the closing disclaimer as unrendered, and the grader's own re-mapping and elaboration check; grade PASS, tier 2 asserted for L760 as of 2026-11-04T22:23:03Z on the conditions it lists.

[[theory/g1_tower/L760_shifted_wrong_sign_control/evidence/verify/statement_fidelity/grade_assignment|grade_assignment]]: The grader's assignment for the L760 whole-statement fidelity audit: the inputs, the checks and the grade's sections.

[[theory/g1_tower/L760_shifted_wrong_sign_control/evidence/verify/statement_fidelity/report|report]]: Whole-statement fidelity audit of `Collatz.L760.claim` against the L760 statement field as of 2026-11-04T22:23:03Z, by a fresh-context reviewer (Claude Opus 5.5): clause-by-clause mapping of the eleven conjuncts in both directions, the divisibility, coprimality and 3-adic conventions, junk values of xi and `padicValRat`, the declaration type and axiom set, with the closing disclaimer read as unrendered; verdict refutation-failed.

***

**Subject.** L760 as of 2026-11-04T22:23:03Z, the commit that replaced the
Lean proofs of L786, L12 and L760 with shorter ones, read from a frozen
extraction that the commissioner built to the cut of `docs/verification.md`
"Independence and the assignment". The report, the grade and the assignments
call it `subject/`; it was a folder of the commission's scratch area, every
file in it a byte copy of the repository path it stands for, and it is not
filed. Paths audited: the `statement:` field of
`wiki/theory/g1_tower/L760_shifted_wrong_sign_control/_index.md`
(`subject/statement_field.txt`; the card has no separate Conventions or Scope
paragraph); `lean/Collatz/G1Tower/L760_ShiftedWrongSignControl/Statement.lean`
whole and the header, the declaration names and the type of `claim` in its
`Proof.lean`; `lean/Collatz/Core.lean` and `lean/Collatz/Core/*.lean`, which
the statement does not import; the L760 row of `lean/Manifest.json` with the
pretty-printer options (`subject/lean/Manifest_excerpt.json`);
`lean/lean-toolchain` and `lean/lake-manifest.json`; `docs/verification.md`
whole and `docs/anatomy.md` "Tiers" (`subject/docs/anatomy_Tiers.md`). Lean
identity: the `lean/` tree as it stood at 2026-11-04T22:23:03Z, toolchain
`leanprover/lean4:v4.34.1`, Mathlib as pinned in `lean/lake-manifest.json`;
declarations `Collatz.L760.statement` and `Collatz.L760.claim`. Consumed rows:
none (no `depends_on`, manifest `depends: []`, the statement module imports
only Mathlib). The tree this record is filed in holds the same text at each of
these paths.

**Verdict and grade.** The reviewer (fresh-context reviewer, Claude Opus 5.5;
[report.md](report.md), examined 2026-11-04) returned **refutation-failed**:
"There is no fidelity defect." It disclosed three points: the closing clause
about the logarithmic-window contact scale is not rendered, since the field
defines neither the scale nor a counterexample there and the clause limits the
claim rather than asserting anything; "The polynomials are coprime" is read as
P and Q; and the assignment's statement that the statement module imports
`Collatz.Core` is wrong, since it imports only Mathlib. The grader (separately
spawned fresh-context grader, Claude Opus 5.5, distinct from the author and the
reviewer; [grade.md](grade.md), graded 2026-11-04) graded the report **PASS**
for L760 and asserted **tier 2** for L760 as of 2026-11-04T22:23:03Z, "bound to
the Lean tree of the frozen commit of that date", on five conditions, listed
under "The grade's conditions" below. The grader checked the declaration type
(the stored type is the constant `Collatz.L760.statement`), the axiom set
(`[propext, Classical.choice, Quot.sound]`), the 3-adic unit and congruence
readings against the junk value `padicValRat 3 0 = 0`, the contact of `QH-P`,
the reduced denominator and the floor clause; it ruled P and Q the faithful
reading of the coprime polynomials and the closing disclaimer interpretive and
unrendered without a fidelity defect; it ruled the assignment's import slip
immaterial, since the consumed-row list stays empty; and it closed the
reviewer's open check by exact rational Euclid, finding P, Q and H pairwise
coprime over the rationals, so every reading of the coprimality clause is
true.

**Exposure and ruling.** The report discloses no exposure, and the grader
found none by the content test: every substantive element of the report traces
to allowed material and the reviewer's own probes. The grader records that
standing repository instructions, generic memory notes and a git-status
listing of file paths were loaded into its own session context by default;
none carries L760 content, and it ruled them immaterial by the content test.

**What the record covers and does not.** A fidelity audit of types: the
declaration's type against the statement field, mapped clause by clause in
both directions, attacked for strengthening, weakening, junk values and
narrowing by the one auxiliary predicate `ZeroModThreePow`, with the axiom set
checked. Proof bodies were not audited; their correctness rests on the kernel
and the axiom audit. The card body was outside both read sets, so the reviewer
and the grader checked no sentence of the card's standing; the filer checked
each sentence that characterizes this record against the report and the grade.
The reviewer's probe and the grader's probe and rational computation were
scratch only and are not retained; the grade states each check it relied on
and how it was run, with `lake env lean` in a checkout of the frozen commit.

**Clean gate.** The non-author clean gate of 2026-11-04 that this record
relies on is filed once, under L786, at
`wiki/theory/g2_divergence/L786_local_row_storage_rigidity/evidence/verify/clean_gate/`:
`LEAN_NUM_THREADS=4 nice -n 10 /bin/bash lean/scripts/gate.sh --clean` over a
fresh archive of the `lean/` tree of the commit of 2026-11-04T22:23:03Z, the
frozen subject itself, run from 2026-11-04T22:30:17Z to 22:58:21Z (1684 s),
exit 0; receipt `clean_gate.json`, with "Build completed successfully (9701
jobs)." (log line 3525), the L760 statement and proof modules built at lines
332 and 1406, "audited 32286 constants in 770 modules, 139 claims, 0 compiler
axioms: AUDIT PASS" (line 3526) and "Lean clean gate passed." (line 3549) in
`clean_gate_log.txt`. The L760 row of `lean/Manifest.json` lists the axioms
`propext`, `Classical.choice` and `Quot.sound` and an empty `compiler` list.

**The grade's conditions.** The items on the card wait for promotion:

1. The non-author clean-checkout gate of the frozen commit passed, with no
   compiler axiom, as recorded under "Clean gate" above. Waiting for promotion:
   the card's Current standing cites that dated gate.
2. Waiting for promotion: the card's Current standing cites the report and the
   grade by role ("fresh-context reviewer", "fresh-context grader"), model
   (Claude Opus 5.5 for both), dates (examined and graded 2026-11-04, subject
   frozen at 2026-11-04T22:23:03Z) and the filed repository-relative paths of
   this folder's `report.md` and `grade.md`, and names no person, agent, session
   or harness.
3. Waiting for promotion: the card's Current standing, Roadmap and `tier:` field
   are reconciled with this record, and the filer checks each sentence on the
   card characterizing this review or grade against the filed report and grade.
   The card's sentence on what the Lean covers agrees with the graded readings:
   "The polynomials are coprime" as P and Q, and the closing disclaimer about
   the logarithmic-window contact scale as interpretive and unrendered.
4. This record is filed on the tree of the commit of 2026-11-04T22:23:03Z, with
   no change to the `statement:` field, to `Statement.lean` or any definition
   the statement reaches, or to the L760 row of `lean/Manifest.json`;
   `scripts/claim_carry_forward.py L760`, run on 2026-11-04 from that commit to
   the filing tree, reports clause (b) holding.
5. The card's `lean:` field names `Collatz.L760.claim`, whose statement is
   `Collatz.L760.statement`, and the card records no `assumes: compiler`.

**Filing edits.** `report.md` and `grade.md` are the reviewer's and the
grader's texts, returned as messages, with wiki front matter prepended and the
wiki separator after the title. Before filing, and before the grader received
the report, the filer replaced machine-local scratch paths and a tool-harness
name in them with neutral descriptions; nothing else changed. `assignment.md`
and `grade_assignment.md` are the commissioner's assignments with the same
kind of replacement: their absolute scratch and checkout paths read as the
commission's scratch area, the reviewer's or the grader's scratch folder and
`cd lean` in the frozen checkout, and the tool-harness name of the language
server reads as "language-server tools". Reviewer and grader are identified by
role and model only.

**Standing.** The card does not take the grade's tier-2 assertion and stays
at tier 0: the clean gate this record relies on checked the frozen tree before
it landed, and promotion waits for a non-author clean gate
(`lean/scripts/gate.sh --clean`) of the tree as landed, whose record names
that run's date and time. The conditions above that concern the card's
Current standing and Roadmap are to be met at that promotion.
