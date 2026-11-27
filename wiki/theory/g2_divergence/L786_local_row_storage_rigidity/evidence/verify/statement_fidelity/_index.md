---
name: theory/g2_divergence/L786_local_row_storage_rigidity/evidence/verify/statement_fidelity
desc: |
  Independent whole-statement fidelity audit of `Collatz.L786.claim` as of
  2026-11-04T22:23:03Z: the reviewer's report (verdict refutation-failed)
  and the separate grader's grade (PASS, tier 2 asserted), both fresh-context
  and identified by role and model, with their assignments; the grade
  resolves the omitted definition section of the proof as immaterial, and the
  non-author clean gate of 2026-11-04 is filed in clean_gate/.
tags: []
sources: []
created: 2026-11-04T23:07:08Z
updated: 2026-11-11T19:42:53Z
---

# theory/g2_divergence/L786_local_row_storage_rigidity/evidence/verify/statement_fidelity

[[theory/g2_divergence/L786_local_row_storage_rigidity/evidence/verify/_index|..]]

[[theory/g2_divergence/L786_local_row_storage_rigidity/evidence/verify/statement_fidelity/assignment|assignment]]: The reviewer's assignment for the L786 whole-statement fidelity audit as of 2026-11-04T22:23:03Z: the refutation charge, the frozen extraction's paths, the consumed rows (none), the checks allowed, the exclusions and the report's sections.

[[theory/g2_divergence/L786_local_row_storage_rigidity/evidence/verify/statement_fidelity/grade|grade]]: Grade of the L786 whole-statement fidelity audit by a separately spawned fresh-context grader (Claude Opus 5.5): assignment, contract and independence checks, the omitted definition section of the proof ruled resolved and immaterial, the disclosed exposure ruled immaterial, and the grader's own re-mapping and elaboration check; grade PASS, tier 2 asserted for L786 as of 2026-11-04T22:23:03Z on the conditions it lists.

[[theory/g2_divergence/L786_local_row_storage_rigidity/evidence/verify/statement_fidelity/grade_assignment|grade_assignment]]: The grader's assignment for the L786 whole-statement fidelity audit: the inputs, the assignment defect to resolve (the omitted definition section "The exact class" of the proof), the checks and the grade's sections.

[[theory/g2_divergence/L786_local_row_storage_rigidity/evidence/verify/statement_fidelity/report|report]]: Whole-statement fidelity audit of `Collatz.L786.claim` against the L786 statement field as of 2026-11-04T22:23:03Z, by a fresh-context reviewer (Claude Opus 5.5): clause-by-clause mapping in both directions, strengthening and weakening, junk-value and vacuity probes, the declaration type and axiom set, auxiliary-definition narrowing, with the definition section the field cites disclosed as unread; verdict refutation-failed.

***

**Subject.** L786 as of 2026-11-04T22:23:03Z, the commit that replaced the
Lean proofs of L786, L12 and L760 with shorter ones, read from a frozen
extraction that the commissioner built to the cut of `docs/verification.md`
"Independence and the assignment". The report, the grade and the assignments
call it `subject/`; it was a folder of the commission's scratch area, every
file in it a byte copy of the repository path it stands for, and it is not
filed. Paths audited: the `statement:` field of
`wiki/theory/g2_divergence/L786_local_row_storage_rigidity/_index.md` with its
`[map: shortcut T]` convention (`subject/statement_field.txt`; the card has no
separate Conventions or Scope paragraph);
`lean/Collatz/G2Divergence/L786_LocalRowStorageRigidity/Statement.lean` whole
and the header, the declaration names and the `claim` declaration of its
`Proof.lean`; `lean/Collatz/Core.lean` and `lean/Collatz/Core/*.lean`; the L786
row of `lean/Manifest.json` with the pretty-printer options
(`subject/lean/Manifest_excerpt.json`); `lean/lean-toolchain` and
`lean/lake-manifest.json`; `docs/verification.md` whole and `docs/anatomy.md`
"Tiers" (`subject/docs/anatomy_Tiers.md`). Read by the grader alone, to
resolve the assignment defect below: the section "The exact class" of
`wiki/theory/g2_divergence/L786_local_row_storage_rigidity/_proof.md`, up to
the next heading (`subject/proof_exact_class_section.md`). Lean identity: the
`lean/` tree as it stood at 2026-11-04T22:23:03Z, toolchain
`leanprover/lean4:v4.34.1`, Mathlib as pinned in `lean/lake-manifest.json`;
declarations `Collatz.L786.statement` and `Collatz.L786.claim`. Consumed rows:
none (no `depends_on`, manifest `depends: []`, the statement module imports
only `Collatz.Core` and Mathlib). The tree this record is filed in holds the
same text at each of these paths, the section "The exact class" included.

**Verdict and grade.** The reviewer (fresh-context reviewer, Claude Opus 5.5;
[report.md](report.md), examined 2026-11-04) returned **refutation-failed**:
"I found no defect." and "Every convention the field itself states is
rendered exactly." The grader (separately spawned fresh-context grader, Claude
Opus 5.5, distinct from the author and the reviewer; [grade.md](grade.md),
graded 2026-11-04) graded the report **PASS** for L786 and asserted **tier 2**
for L786 as of 2026-11-04T22:23:03Z, "bound to the Lean tree of the frozen
commit at that time", on four conditions and one recommendation, listed
under "The grade's conditions" below. The grader checked the declaration type
(`claim : statement`), the axiom set (`[propext, Classical.choice,
Quot.sound]`), the window endpoints and the sum range in Lean, and every cell
against its own from-scratch bit and carry implementation for x up to 3000.

**Assignment defect and its ruling.** The statement field defines the energy
"as defined in the proof", so the proof's definition section is part of the
statement's meaning, and the reviewer's assignment omitted it. The report
disclosed the omission as its one open point: the window shape, the carry
index convention and the top-marker index. The grader read that section and
no other part of `_proof.md`, checked each convention it fixes against
`Statement.lean` (binary length, the second row `T(x)`, bits zero at negative
indices and above the support, the carries of `z+2z+1` with `c_0=1` and their
index, zero carries in an even row, the window `[i-r, i+r]`, the only
observations, the coefficient form and column range, hypothesis (2) and the
lower bound), found each a match, and ruled: "The defect is resolved and not
material." The ruling rests on the reviewer's own attacks having pinned each of
the three open conventions to the one the section fixes, and on the section
adding no observation, hypothesis or range beyond what the reviewer mapped.

**Exposure and ruling.** The report discloses reading the `Proof.lean` header
comment, a proof-route sketch the assignment permits, the first definitions
after it and the `RowData` structure (about lines 784-794), slightly past the
allowed depth, and the four opening lines of the `claim` proof body. The grader
ruled the exposure **immaterial** by the content test: all of it is supplied
subject text, not excluded material; "Nothing in the report could only have
come from this text"; and neither the direction of the attacks nor the
strength of the refutation charge followed it. No excluded communication or
search exposure is reported or apparent.

**What the record covers and does not.** A fidelity audit of types: the
declaration's type against the statement field, mapped clause by clause in
both directions, attacked for strengthening, weakening, junk values, vacuity
and narrowing by auxiliary definitions, with the axiom set checked. Proof
bodies were not audited; their correctness rests on the kernel and the axiom
audit. The card body and `evidence/` were outside both read sets, so the
reviewer and the grader checked no sentence of the card's standing; the filer
checked each sentence that characterizes this record against the report and
the grade. The reviewer's probe and the grader's two probes were scratch only
and are not retained; the verdict rests on reading the definitions, and the
grade states each definitional check it relied on and how it was run, with
`lake env lean` in a checkout of the frozen commit. The reviewer records one
scratch example that failed on a wrong lemma name and could not be rerun when
the scratch volume ran out of space; the grader proved the fact it was meant
to show, that the orbit condition can be met for every `X>=1` and `M`.

**Clean gate.** The non-author clean gate of 2026-11-04 is filed at
`wiki/theory/g2_divergence/L786_local_row_storage_rigidity/evidence/verify/clean_gate/`:
`LEAN_NUM_THREADS=4 nice -n 10 /bin/bash lean/scripts/gate.sh --clean` over a
fresh archive of the `lean/` tree of the commit of 2026-11-04T22:23:03Z, the
frozen subject itself, run from 2026-11-04T22:30:17Z to 22:58:21Z (1684 s),
exit 0; receipt `clean_gate.json`, with "Build completed successfully (9701
jobs)." (log line 3525), "audited 32286 constants in 770 modules, 139 claims,
0 compiler axioms: AUDIT PASS" (line 3526) and "Lean clean gate passed." (line
3549) in `clean_gate_log.txt`. The L786 row of `lean/Manifest.json` lists the
axioms `propext`, `Classical.choice` and `Quot.sound` and an empty `compiler`
list, so the card records no `assumes: compiler`.

**The grade's conditions.** The items on the card wait for promotion:

1. The non-author clean-checkout gate of the frozen commit passed, as recorded
   under "Clean gate" above. Waiting for promotion: the card's Current standing
   cites it with its UTC date, run window and the tree it checked.
2. Waiting for promotion: the card's Current standing cites the report and the
   grade by role, model, date and repository-relative path (this folder's
   `report.md` and `grade.md`), and the frozen subject by its repository paths
   and its freeze time, including the section "The exact class" of `_proof.md`,
   for which `subject/proof_exact_class_section.md` stands.
3. Waiting for promotion: the card's Current standing states that the whole
   statement is covered by `Collatz.L786.claim`, its axiom set with no
   `assumes: compiler`, the omitted section and the grader's ruling, and the
   exposure and the grader's ruling; its Roadmap and `tier:` field record the
   tier.
4. This record is filed on the tree of the commit of 2026-11-04T22:23:03Z, with
   no change to the `statement:` field, to the section "The exact class", to
   `Statement.lean` or any definition it reaches, `collatzT` included, to the
   L786 row of `lean/Manifest.json` or to the pins;
   `scripts/claim_carry_forward.py L786`, run on 2026-11-04 from that commit to
   the filing tree, reports clause (b) holding.
5. The recommendation: the grade's two probe files were scratch only, as stated
   above.

**Filing edits.** `report.md` and `grade.md` are the reviewer's and the
grader's texts, returned as messages, with wiki front matter prepended and the
wiki separator after the title, and one blank line inserted in `report.md`
before the list item "**Two parities:**", which the wiki linter otherwise
reads as a wrapped list marker. Before filing, and before the grader received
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
