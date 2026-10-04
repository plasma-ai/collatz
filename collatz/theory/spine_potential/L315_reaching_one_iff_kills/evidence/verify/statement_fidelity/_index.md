---
name: theory/spine_potential/L315_reaching_one_iff_kills/evidence/verify/statement_fidelity
desc: |
  Independent whole-statement fidelity audit of `Collatz.L315.claim` as of
  2026-09-17T18:18:48Z: the reviewer's report (verdict refutation-failed)
  and the separate grader's grade (PASS, tier 2 asserted), both by
  fresh-context sessions identified by role and model, with the non-author
  clean-checkout Lean gate recorded at filing.
tags: []
sources: []
created: 2026-09-17T20:45:00Z
updated: 2026-10-03T03:18:12Z
---

# theory/spine_potential/L315_reaching_one_iff_kills/evidence/verify/statement_fidelity

[[theory/spine_potential/L315_reaching_one_iff_kills/evidence/verify/_index|..]]

[[theory/spine_potential/L315_reaching_one_iff_kills/evidence/verify/statement_fidelity/grade|grade]]: Grade of the L315 whole-statement fidelity audit by a separately spawned fresh-context session (Claude Fable 5.1): contract and independence checks and the grader's own re-mapping and elaboration check; grade PASS, tier 2 asserted for L315 as of 2026-09-17T18:18:48Z on the clean-gate and filing conditions it lists.

[[theory/spine_potential/L315_reaching_one_iff_kills/evidence/verify/statement_fidelity/report|report]]: Whole-statement fidelity audit of `Collatz.L315.claim` against the L315 statement field as of 2026-09-17T18:18:48Z, by a fresh-context session (Claude Fable 5.1): clause-by-clause mapping in both directions, strengthening and weakening attacks, the axiom set and declaration type, shared-definition narrowing; verdict refutation-failed.

***

**Subject.** L315 as of 2026-09-17T18:18:48Z, read at a clean read-only
worktree of the repository as it stood at that time. Paths audited: the
`statement:` field of
`collatz/theory/spine_potential/L315_reaching_one_iff_kills/_index.md` with
its `[map: C/T]` convention, and the `statement:` fields of the L526, L527
and L528 cards it names (each `[map: T]`), with the L529 `statement:` field
for the meaning of "divergent";
`lean/Collatz/SpinePotential/L315_ReachingOneIffKills/Statement.lean` whole
and the `claim` declaration of its `Proof.lean`; the Statement modules of
L526, L527, L528 and L529; `lean/Collatz/Core.lean`, `Core/Maps.lean` and
`Core/Orbits.lean`; the L315 entries of `lean/Manifest.json`;
`lean/lean-toolchain` and `lean/lake-manifest.json`; the L25, L315 and
L526--L529 rows of `collatz/lemmas.md` and `collatz/standing.md`. Lean
identity at that time: the `lean/` subtree and the L315 module folder
`lean/Collatz/SpinePotential/L315_ReachingOneIffKills` as they stood on
2026-09-17T18:18:48Z, toolchain `leanprover/lean4:v4.32.0-rc1`, Mathlib pin
`79aee35d9696d759b73eed71d7dde666750bc35e`; declarations
`Collatz.L315.statement` and `Collatz.L315.claim`.

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable 5.1)
returned **refutation-failed**: "`Collatz.L315.claim` has type
`Collatz.L315.statement`, which is `CollatzConjectureC ↔ (L526.statement ∧
L527.statement ∧ L528.statement)`, and each of those four Lean statements
renders its card statement faithfully under the `[map: C/T]` and `[map: T]`
conventions with the corpus's C and T. Axioms are exactly `propext`,
`Classical.choice`, `Quot.sound`." The grader (separately spawned
fresh-context session, Claude Fable 5.1) graded the report **PASS** and
asserted **tier 2** for L315 as of 2026-09-17T18:18:48Z on three conditions:
the non-author clean-checkout gate at filing (met below); citation of report
and grade by role and model, revision and paths (this page and the card's
Standing); and reconciliation of the card's Standing prose, which was
outside the audit's read set, in the same change (done).

**What the record covers and does not.** A fidelity audit of types: the
declaration's type against the statement field, mapped clause by clause in
both directions, attacked for strengthening, weakening, convention and
domain changes and off-by-one errors, with the axiom set and the shared
Core definitions checked for silent narrowing. Proof bodies were not read;
their correctness rests on the kernel and the axiom audit. The card body
(Standing, Route to a proof, Roadmap, Research) was outside the read set,
so verifier quotations on the card are not checked by the report. The
reviewer's elaboration check is a scratch Lean file reproduced in full under
the report's Attack 3; rerun it from `lean/` as it stood on
2026-09-17T18:18:48Z with `lake env lean <file>` after `lake exe cache get
&& lake build`. It is not a separate leg. The reviewer disclosed two
read-set expansions (the L529 `statement:` field; one-line grep fragments of
card bodies); the grader ruled them non-contaminating.

**Clean-checkout gate.** Run by a non-author at filing from the repository
root:

```sh
(cd lean && bash scripts/gate.sh --clean <the tree as it stood on 2026-09-17T20:31:07Z>)
```

Exit code 0. Last output line: `self-test stamp fresh`, preceded by
`audited 11323 constants in 556 modules, 32 claims: AUDIT PASS` and
`Build completed successfully (9211 jobs).` The filing tree of
2026-09-17T20:31:07Z has the same `lean/` subtree as the tree of
2026-09-17T18:18:48Z, so the gate kernel-checked the audited Lean bytes; the
warrant bound to the clean gate over the default branch's Lean tree as it
stood on 2026-09-17T20:31:07Z until the rebinding below.

**Rebinding of 2026-10-04.** A non-author ran the same clean-checkout gate over the
default branch's Lean tree as it stood on 2026-10-04T22:49:57Z (`bash scripts/gate.sh
--clean`, exit 0; last lines `Build completed successfully (9211 jobs).`,
`audited 11323 constants in 556 modules, 32 claims, 0 compiler axioms: AUDIT PASS`, `Lean gate passed.`). The statement declaration and
its import closure are unchanged since the reviewed text of 2026-09-17; the
warrant binds to this gate and covers that tree.

**Dependency reading at filing** (`collatz/standing.md` as of
2026-09-17T20:31:07Z). L25: proved, tier 0, no stale mark -- lowered from
tier 2 on 2026-09-17T20:31:07Z because no fidelity record of its own is
retained; it is consumed only through its kernel declaration
`Collatz.L25.claim` in the L315 proof, which the same gate checks, and the
L315 statement does not mention it. L526, L527, L528, L529: open, entering
the statement as identification targets and definitional material, not as
premises. Stale marks in the table: L302 and L303 only. The statement field
is byte-identical to the reviewed text; the change of 2026-09-17T20:31:07Z
changed only the card's `desc:`, `tier:` line, Standing and Roadmap.

**Filing edits.** `report.md` and `grade.md` are the reviewer's and the
grader's texts with wiki front matter prepended; the one edit inside the
text is the grade's citation of the report, which named a scratch location
and now names `report.md` in this folder. Reviewer and grader are identified
by role and model only.
