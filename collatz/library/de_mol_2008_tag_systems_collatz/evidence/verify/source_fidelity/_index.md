---
name: library/de_mol_2008_tag_systems_collatz/evidence/verify/source_fidelity
desc: |
  Focused independent comparison of De Mol's printed Theorem 2.1 and construction
  with two source accounts and a bounded L17 citation. Literal comparisons
  complete; map and endpoint interpretations unresolved, no proof or tier warrant.
tags: []
sources: []
created: 2026-09-14T06:29:28Z
updated: 2026-09-14T06:29:28Z
---

# library/de_mol_2008_tag_systems_collatz/evidence/verify/source_fidelity

[[library/de_mol_2008_tag_systems_collatz/evidence/verify/_index|..]]

***

## Subject and standing

The [report](assets/REPORT.md.txt) and [clause map](assets/SOURCE_MAP.md.txt)
record a source-attribution examination by an isolated fresh-context reviewer
(Codex, gpt-6-astra). The result is **COMPLETE_WITH_FINDINGS**. This is an
accepted focused comparison of literal source clauses, with no verification
tier. Neither the source proof nor L17's argument was examined. The report and
clause map are the reviewer's documents, findings theirs; under convention 9
their digest sentences, the byte counts and blob id of repository files, the
reviewer's deployment identifier and the operating-context sentences were taken
out, and they were renamed to the sibling records' names; the findings, locators
and verdict are unchanged. The [retention manifest](assets/RETENTION.json) lists
each edit.

The exact subject is commit `6655b1716df715c0c7e36b51b1c4d3f763bec682`, tree
`d171f031f7c235b7330dc8dcd179c8854989bbb9`: the source card and Theorem 2.1
account, plus bytes `[5756,6344)` of the L17 card, a consumer slice. Only
relative bytes `[0,447)` received attribution assessment; `[447,588)` were
context. The whole consumer remained opaque and is not part of this retained
read set. That commit is not in the repository's history, so the exact
reviewed pages are preserved as plain files under
`assets/artifacts/inputs/`: the source card
[`_index.md`](assets/artifacts/inputs/collatz/library/de_mol_2008_tag_systems_collatz/_index.md),
the account
[`theorem_2_1.md`](assets/artifacts/inputs/collatz/library/de_mol_2008_tag_systems_collatz/theorem_2_1.md)
and the consumer slice
[`consumer_excerpt.txt`](assets/artifacts/inputs/consumer_excerpt.txt),
kept byte for byte (the card snapshot includes its own provenance line for
the held PDF as it stood at that commit). The
[input identities](assets/INPUT_IDENTITIES.json) record their Git modes, blob
ids, paths and slice offsets.

The primary was the held manuscript, the
[PDF on the source card](../../../de_mol_2008_tag_systems_collatz.pdf).
Only PDF file pages **1, 2, 5, 6, 7 and 8** were admitted. The
[read record](assets/PRIMARY_READ_RECORD.json) distinguishes images rendered,
displayed, actually read and assessed. The reviewer read both source accounts
and the entire slice, generated its own page images and page-limited text aids,
and used the images for decisive symbols and layout. Those images and text aids
are not retained; they are reproducible from the held PDF with the recorded
commands. Full-page context reading does not verify the proofs or other
results appearing on those pages.

## Findings and disposition

Rows L01–L39 and the literal portions of C01–C04 preserve the required printed
theorem, definitions, productions, parity displays, counts and locators.
No contradicted literal clause or missing required comparison was found.
The source's convention for zero in the natural numbers and its final `C_n`
notation remain unspecified in the compared packet.

The theorem and surrounding prose print `C`; the parity displays do not label
their outputs `C-prime` or `T`. Identifying those displays with the shortcut map
is the account's interpretation. Similarly, the source prints a length-based
halting rule but does not separately state the account's `n = 1`, time-zero or
no-following-block exception. The reviewer classified these as mathematical
inferences outside the examination's authority, without evaluating even their
elementary reasoning.

Consumer rows C05–C06 record compressed attribution that can blur the printed
clauses and the account's interpretations. This is an **unresolved attribution
ambiguity**, not a demonstrated misquotation, disproof or failed consumer proof.
The current source digest and L17 citation now state that distinction explicitly.
Those editorial clarifications are not retroactively covered by the frozen
report. The original examined pages and slice remain byte-exact in the assets.

The filing accepts the completed literal comparison and retains every
qualification. Its custody checks and selected visual spot checks are not a
second whole-source examination. No mathematical inference, proof, claim tier
or general Collatz result is accepted or rejected on the strength of this report.

## Independence and preservation

The reviewer attests that it neither authored nor collaborated on the subject,
and began without construction history, prior review or author reasoning. It
reports no messages, excluded aids, consumer proof or surrounding consumer
reads, and no delegation. These are specific current-context facts and
attestations, not a certification of provider history.

The report, clause map, examined source pages and exact consumer slice are
retained. The reviewer's page images and text aids of the held PDF are not:
the examination read the held PDF on the source card at the recorded revision,
and the commands that produced those views (pages and resolution) are kept in
the read record and `artifacts/PRIMARY_COMMANDS.json`. The JSON read and
identity records are **portable metadata editions**: selected-page commands
have mechanically rebased paths and tool basenames, byte-count and digest
members are omitted, runtime-only manifest provenance is omitted, and the
primary is the held PDF on the source card rather than a duplicate copy. The
[retention manifest](assets/RETENTION.json) lists every retained file and an
explicit list of reductions and path changes. Neither the scientific
observations nor the report's verdict was rewritten. No launch record,
allocation, process snapshot or private material is needed for the comparison.

## Rechecking the retained subject

From the repository root, with the shared tools installed:

```sh
uv run --no-sync python collatz/library/de_mol_2008_tag_systems_collatz/evidence/main.py
```

This checks that the retained files are present and that the scope metadata
agree across records. It performs no mathematical verification. For a fresh
literal comparison, use the held PDF and the clause locators. The report gives
Poppler 26.07.0 commands for one selected page at a time; direct their outputs
to a directory outside the repository. Those commands name the PDF at its
delivered input path, which is not retained; substitute the held PDF on the
source card.
