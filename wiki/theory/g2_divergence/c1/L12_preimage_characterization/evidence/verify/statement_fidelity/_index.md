---
name: theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/statement_fidelity
desc: |
  Independent whole-statement fidelity audit of `Collatz.L12.claim` as of
  2026-11-04T22:23:03Z: the reviewer's report (verdict refutation-failed)
  and the separate grader's grade (PASS, tier 2 asserted), both fresh-context
  and identified by role and model, with their assignments; the non-author
  clean gate of 2026-11-04 it relies on is filed under L786.
tags: []
sources: []
created: 2026-11-04T23:07:08Z
updated: 2026-11-11T19:42:53Z
---

# theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/statement_fidelity

[[theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/_index|..]]

[[theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/statement_fidelity/assignment|assignment]]: The reviewer's assignment for the L12 whole-statement fidelity audit as of 2026-11-04T22:23:03Z: the refutation charge, the frozen extraction's paths, the consumed rows (none), the checks allowed, the exclusions and the report's sections.

[[theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/statement_fidelity/grade|grade]]: Grade of the L12 whole-statement fidelity audit by a separately spawned fresh-context grader (Claude Opus 5.5): assignment, contract and independence checks, the proof-term and tactic-line displays ruled immaterial, and the grader's own re-mapping and elaboration check; grade PASS, tier 2 asserted for L12 as of 2026-11-04T22:23:03Z on the conditions it lists.

[[theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/statement_fidelity/grade_assignment|grade_assignment]]: The grader's assignment for the L12 whole-statement fidelity audit: the inputs, the checks and the grade's sections.

[[theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/statement_fidelity/report|report]]: Whole-statement fidelity audit of `Collatz.L12.claim` against the L12 statement field as of 2026-11-04T22:23:03Z, by a fresh-context reviewer (Claude Opus 5.5): clause-by-clause mapping in both directions, the two-preimage reading of the backward C-tree, junk values of natural subtraction, division and `ncard`, the declaration type and axiom set, an integer-image probe; verdict refutation-failed.

***

**Subject.** L12 as of 2026-11-04T22:23:03Z, the commit that replaced the
Lean proofs of L786, L12 and L760 with shorter ones, read from a frozen
extraction that the commissioner built to the cut of `docs/verification.md`
"Independence and the assignment". The report, the grade and the assignments
call it `subject/`; it was a folder of the commission's scratch area, every
file in it a byte copy of the repository path it stands for, and it is not
filed. Paths audited: the `statement:` field of
`wiki/theory/g2_divergence/c1/L12_preimage_characterization/_index.md` with its
`[map: C]` convention (`subject/statement_field.txt`; the card has no separate
Conventions or Scope paragraph);
`lean/Collatz/G2Divergence/L12_PreimageCharacterization/Statement.lean` whole
and the header, the declaration names and their types in its `Proof.lean`;
`lean/Collatz/Core.lean` and `lean/Collatz/Core/*.lean`; the L12 row of
`lean/Manifest.json` with the pretty-printer options
(`subject/lean/Manifest_excerpt.json`); `lean/lean-toolchain` and
`lean/lake-manifest.json`; `docs/verification.md` whole and `docs/anatomy.md`
"Tiers" (`subject/docs/anatomy_Tiers.md`). Lean identity: the `lean/` tree as
it stood at 2026-11-04T22:23:03Z, toolchain `leanprover/lean4:v4.34.1`, Mathlib
as pinned in `lean/lake-manifest.json`; declarations `Collatz.L12.statement`
and `Collatz.L12.claim`. Consumed rows: none (no `depends_on`, manifest
`depends: []`, the statement module imports only `Mathlib.Data.Set.Card` and
`Collatz.Core`). The tree this record is filed in holds the same text at each
of these paths.

**Verdict and grade.** The reviewer (fresh-context reviewer, Claude Opus 5.5;
[report.md](report.md), examined 2026-11-04) returned **refutation-failed**:
"No defect found. The Lean statement is logically equivalent to the whole
statement field." Its one interpretive choice, that branching in the backward
C-tree means two preimages, is disclosed in the rendering notes of
`Statement.lean` and is the reading the field's own "Consequently" requires.
The grader (separately spawned fresh-context grader, Claude Opus 5.5, distinct
from the author and the reviewer; [grade.md](grade.md), graded 2026-11-04)
graded the report **PASS** for L12 and asserted **tier 2** for L12,
`Collatz.L12.claim`, "as of the frozen commit of 2026-11-04T22:23:03Z", on five
conditions, listed under "The grade's conditions" below. The grader checked
the declaration type (the stored type is the constant `Collatz.L12.statement`),
the axiom set (`[propext, Classical.choice, Quot.sound]`), the preimage sets
against an integer-valued map of its own, the natural-number division, the
`ncard` junk value and the mod-18 coverage, and agreed with the reviewer on the
two-preimage reading.

**Exposure and ruling.** The report discloses two displays beyond the strict
read instruction, both subject material: the proof term that
`#print Collatz.L12.claim` printed, and the first tactic lines of some proof
bodies shown through a grep context window. The grader ruled them
**immaterial** by the content test: neither is excluded material; the only
echo in the report is the tactic shape of the reviewer's own scratch lemma;
every fidelity conclusion of the report can be derived from the statement
field, `Statement.lean`, Core and elaboration output alone; and neither display
bears on the direction of an attack or the strength of the refutation charge.
No other exposure is disclosed or apparent.

**What the record covers and does not.** A fidelity audit of types: the
declaration's type against the statement field, mapped clause by clause in
both directions, attacked for strengthening, weakening, junk values, vacuity
and narrowing by auxiliary definitions, with the axiom set checked. Proof
bodies were not audited; their correctness rests on the kernel and the axiom
audit. The card body and `evidence/` were outside both read sets, so the
reviewer and the grader checked no sentence of the card's standing; the filer
checked each sentence that characterizes this record against the report and
the grade. The reviewer's two probes and the grader's probe were scratch only
and are not retained; the grade states each check it relied on and how it was
run, with `lake env lean` in a checkout of the frozen commit. The tier-1
refutation review of 2026-09-18 in the folder `refutation_review/` beside this
one is a separate record and stays filed.

**Clean gate.** The non-author clean gate of 2026-11-04 that this record
relies on is filed once, under L786, at
`wiki/theory/g2_divergence/L786_local_row_storage_rigidity/evidence/verify/clean_gate/`:
`LEAN_NUM_THREADS=4 nice -n 10 /bin/bash lean/scripts/gate.sh --clean` over a
fresh archive of the `lean/` tree of the commit of 2026-11-04T22:23:03Z, the
frozen subject itself, run from 2026-11-04T22:30:17Z to 22:58:21Z (1684 s),
exit 0; receipt `clean_gate.json`, with "Build completed successfully (9701
jobs)." (log line 3525), the L12 statement and proof modules built at lines 174
and 471, "audited 32286 constants in 770 modules, 139 claims, 0 compiler
axioms: AUDIT PASS" (line 3526) and "Lean clean gate passed." (line 3549) in
`clean_gate_log.txt`. The L12 row of `lean/Manifest.json` lists the axioms
`propext`, `Classical.choice` and `Quot.sound` and an empty `compiler` list,
so the card records no `assumes: compiler`.

**The grade's conditions.** The items on the card wait for promotion:

1. The non-author clean-checkout gate of the frozen commit passed, with no
   compiler axiom, as recorded under "Clean gate" above. Waiting for promotion:
   the card's Standing cites it with its UTC date, run window and the tree it
   checked.
2. Waiting for promotion: the card's Standing cites the report and the grade by
   role, model, date and repository-relative path (this folder's `report.md` and
   `grade.md`), filed together with the reviewer's assignment (`assignment.md`),
   and spells the verdict **refutation-failed** in full.
3. Waiting for promotion: the card's Standing is reconciled with this record,
   and the filer checks under "Verifier quotations are claims" that each
   sentence on the card characterizing this review or grade matches the filed
   report and grade; its Roadmap and `tier:` field record the tier.
4. This record is filed on the tree of the commit of 2026-11-04T22:23:03Z, with
   no change to the `statement:` field, to the definitions of `Statement.lean`,
   to `Collatz.collatzC` in Core or to the L12 row of `lean/Manifest.json`;
   `scripts/claim_carry_forward.py L12`, run on 2026-11-04 from that commit to
   the filing tree, reports clause (b) holding.
5. This page mentions the two displays and states the grader's ruling that they
   are immaterial. Waiting for promotion: the card's Standing does the same.

**Filing edits.** `report.md` and `grade.md` are the reviewer's and the
grader's texts, returned as messages, with wiki front matter prepended and the
wiki separator after the title, and one blank line inserted in `grade.md`
before the nested list under "Two minor points, neither a defect:", which
the wiki linter otherwise reads as a wrapped list marker. Before filing, and before the grader received
the report, the filer replaced machine-local scratch paths and a tool-harness
name in them with neutral descriptions; nothing else changed. `assignment.md`
and `grade_assignment.md` are the commissioner's assignments with the same
kind of replacement: their absolute scratch and checkout paths read as the
commission's scratch area, the reviewer's or the grader's scratch folder and
`cd lean` in the frozen checkout, and the tool-harness name of the language
server reads as "language-server tools". Reviewer and grader are identified by
role and model only.

**Standing.** The card does not take the grade's tier-2 assertion and stays
at tier 1: the clean gate this record relies on checked the frozen tree before
it landed, and promotion waits for a non-author clean gate
(`lean/scripts/gate.sh --clean`) of the tree as landed, whose record names
that run's date and time. The conditions above that concern the card's
Current standing and Roadmap are to be met at that promotion.
