---
name: docs
desc: |
  Repository conventions and mathematical working methods for the Collatz
  corpus, extending AGENTS.md: corpus anatomy, verification, authoring,
  source use, and shared tooling.
tags: []
sources: []
created: 2026-07-23T11:29:42Z
updated: 2026-10-19T19:45:15Z
---

# docs

[[anatomy|anatomy]]: The corpus law: repository layout, precise claims,
free-form research, evidence, verification tiers, generated views, source
records, and naming, followed by the Collatz-specific area names and rules for
problem pages and the library. Binding for every contribution to wiki/ and
library/, regardless of the tools used.

[[approach_vetting|approach_vetting]]: Develop consequential proof routes with
editable arguments, shared provisional work, and targeted checks. Scope
countermodels and cost bounds to their actual hypotheses; use the corpus and
literature without treating existing decompositions as the research boundary.

[[compiler_trust|compiler_trust]]: Record a Lean proof that uses `native_decide`
as an accepted proof with the compiler as a stated assumption: the audit rule,
the manifest fields, the claim card, the views, and the pass owed at problem
closure.

[[evidence|evidence]]: Distinguish source claims, complete proofs, sketches,
independent review, formal verification, and unpublished research when recording
mathematics, with the Collatz-specific read record and obligation register in
their own section.

[[integration_gate|integration_gate]]: The optional mechanical screen for
coordinated contributions: the seven checks, what BLOCK, FLAG and BASELINE mean,
rehearsed-target-delta attribution across cross-merges, the verdicts the screen
cannot reach, and the merge facts a reader needs before treating a BLOCK as a
defect.

[[lean_authoring|lean_authoring]]: Mechanics of authoring Lean under lean/ on
the pinned toolchain: build loop, exploratory sources and accepted claim
surfaces, mathlib name drift, tactic patterns for kernel proofs, kernel-scale
decide, and statement fidelity and data discipline. Complements anatomy.md
(tiers/audit law); this page is the tooling how-to, with the Collatz-specific
module names, in-tree shapes, and bare-namespace refactor rule in their own
section.

[[lean_wall_layout|lean_wall_layout]]: Layout of the Wall area in the Lean
corpus: which claim folders exist, what Wall/Common.lean holds, where staged
shared vocabulary lives and when each staging promotes, and the build-cost
drivers a corpus-gate runner should expect. For the windowed-format (L175)
cluster specifics see lean_wall_windows.

[[lean_wall_windows|lean_wall_windows]]: The windowed level-3 format vocabulary
in the Wall Lean corpus: what the L175 claim folder carries as shared `namespace
Collatz` leaves, which parts of L160 those leaves do and do not formalize, and
the build gotchas of this cluster.

[[math_authoring|math_authoring]]: Mechanics of authoring pages under wiki/ and
docs/ with the wiki CLI: name normalization, link forms, generated stubs and
views, evidence hygiene, formatting conventions, and the update/lint cycle.
Complements anatomy.md (the law); this page is the tooling how-to, with the
Collatz-specific rules in their own section.

[[research|research]]: Advance each target along an editable proof sketch,
attempt boldly where known methods stall, keep the partial results and
obstructions met on the way, connect research to precise targets, source
results, and evidence, and state the lead page format, with the Collatz-specific
target identifiers, status words, and generated views in their own section.

[[tools|tools]]: The shared Python layer: the evidence harness, the ledger
generator, gate battery, evidence command, and one-off lead and license audit
contracts, how evidence code builds on them, and the boundary between structural
validation and mathematical verification, with the Collatz-specific library
(maps, orbit calculus, exact arithmetic) and the reference linter, display gate,
problem claims, merge screen, and hook installer contracts in their own section.

[[verification|verification]]: Selective independent review of pivotal
uncertainty, focused assessments, and whole-statement verification: exact
subjects, independence, warranted tiers, durable evidence, and the canonical
audit checklist, with the Collatz-specific gold pins and checklist item.

[[weaving|weaving]]: The weaving contract: how a labeled edge is written into
the corpus, what its label owes, where an edge may and may not live, the
dependency-row duty, the roadmap currency test, the library hook form, and
optional navigation diagnostics. Complements anatomy.md (the law of labeled
edges) and math_authoring.md (the CLI mechanics); this page is the weaving
how-to, with the Collatz-specific rules in their own section.

***

This wiki extends the root `AGENTS.md` with repository rules and conventions. It
is independent of any execution harness. [[anatomy]], [[verification]],
[[evidence]], [[research]], [[approach_vetting]], [[math_authoring]],
[[lean_authoring]], [[tools]], [[weaving]] and [[compiler_trust]] carry a text
shared with a sibling research corpus, and each ends in a section of rules
specific to this repository. Start with [[anatomy]] for corpus structure and
[[verification]] for what claim tiers warrant; use [[math_authoring]] and
[[lean_authoring]] while writing the respective layers.

[[approach_vetting]] explains mathematical tests for research proposals,
[[weaving]] explains honest connections between results and sources, and
[[tools]] and [[integration_gate]] describe the shared checks. The mathematics
lives in the separate wiki under `wiki/` and its sources in the `library/` wiki
beside it. Keep reusable repository guidance here and mathematical statements,
proofs, sources, and research there.
