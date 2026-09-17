---
name: collatz
desc: |
  Repository conventions and mathematical working methods: corpus
  anatomy, verification, authoring, source use, and shared tooling.
tags: []
sources: []
created: 2026-07-23T11:29:42Z
updated: 2026-09-17T08:42:31Z
---

# collatz

[[anatomy|anatomy]]: The corpus law: repository layout, precise claims,
free-form research, evidence, verification tiers, source records, and naming.
Binding for every contribution to collatz/, regardless of the tools used.

[[approach_vetting|approach_vetting]]: Develop consequential proof routes with
editable arguments, shared provisional work, and targeted checks. Scope
countermodels and cost bounds to their actual hypotheses; use the corpus and
literature without treating existing decompositions as the research boundary.

[[integration_gate|integration_gate]]: The optional mechanical screen for
coordinated contributions: the seven checks, what BLOCK, FLAG and BASELINE mean,
rehearsed-target-delta attribution across cross-merges, the verdicts the screen
cannot reach, and the merge facts a reader needs before treating a BLOCK as a
defect.

[[lean_authoring|lean_authoring]]: Mechanics of authoring claim folders under
lean/ on this toolchain: build-loop discipline, the WIP staging pattern that
keeps proved cards from surfacing partial triples, mathlib name drift on the
pinned version, proof-tactic patterns that recur in kernel masonry (omega's
cliffs, cast and atom discipline), the kernel-scale decide doctrine for big-data
proofs, and the statement-fidelity and data shapes that survive audit.
Complements anatomy.md (tiers/audit law); this page is the tooling how-to.

[[lean_wall_layout|lean_wall_layout]]: Layout of the Wall area in the Lean
corpus: which claim folders exist, what Wall/Common.lean holds, where staged
shared vocabulary lives and when each staging promotes, and the build-cost
drivers a corpus-gate runner should expect. For the windowed-format (L175)
cluster specifics see lean_wall_windows.

[[lean_wall_windows|lean_wall_windows]]: The windowed level-3 format vocabulary
in the Wall Lean corpus: what the L175 claim folder carries as shared `namespace
Collatz` leaves, the dedup/de-privatization decisions, and the build gotchas
future masons of this cluster (an eventual L160 owner and its siblings) need.

[[math_authoring|math_authoring]]: Mechanics of authoring claim pages under
collatz/ with the wiki CLI: name normalization, link forms, generated stubs,
formatting conventions, and the update/lint cycle. Complements anatomy.md (the
law); this page is the tooling how-to.

[[tools|tools]]: The shared Python layer: what tools/ provides (maps, orbit
calculus, exact arithmetic, the evidence harness), the ledger generator,
reference linter, display gate, gate battery, merge screen, and hook installer
contracts, and how evidence code builds on them.

[[verification|verification]]: Selective independent review of pivotal
uncertainty, focused assessments, and whole-statement verification: exact
subjects, independence, warranted tiers, durable evidence, and the canonical
audit checklist.

[[weaving|weaving]]: The weaving contract: how a labeled edge is written into
the corpus, what its label owes, where an edge may and may not live, the roadmap
currency test, the library hook form, and optional navigation diagnostics.
Complements anatomy.md (the law of labeled edges) and math_authoring.md (the CLI
mechanics); this page is the weaving how-to.

***

This wiki extends the root `AGENTS.md` with repository-specific conventions and
context. It is independent of any execution harness. Start with [[anatomy]] for
corpus structure and [[verification]] for what claim tiers warrant; use
[[math_authoring]] and [[lean_authoring]] while writing the respective layers.

[[approach_vetting]] explains mathematical tests for research proposals,
[[weaving]] explains honest connections between results and sources, and
[[tools]] and [[integration_gate]] describe the shared checks. The mathematical
record itself is the [Collatz corpus](../collatz/_index.md).
