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

The [verbatim report](assets/REPORT.md) and [clause map](assets/SOURCE_MAP.md)
record a fresh-context source-attribution examination by the Codex surveyor
identified in the report as `main.f2_dm_source_fidelity_v2`, using
`gpt-6-astra` at `max` effort. The result is **COMPLETE_WITH_FINDINGS**.
This is an accepted focused comparison of literal source clauses, with no
verification tier. Neither the source proof nor L17's argument was examined.

The exact subject is commit `6655b1716df715c0c7e36b51b1c4d3f763bec682`, tree
`d171f031f7c235b7330dc8dcd179c8854989bbb9`: the source card and Theorem 2.1
account, plus bytes `[5756,6344)` of the L17 card. The 588-byte consumer
slice has SHA-256
`f5573698233838adf607ff8cb00767a9e6275efd3ba09144d547dfe1be64e7cc`.
Only relative bytes `[0,447)` received attribution assessment; `[447,588)`
were context. The whole consumer remained opaque and is not part of this
retained read set. The [input identities](assets/INPUT_IDENTITIES.json) and
exact snapshots under `assets/artifacts/inputs/` reconstruct the subject
without that historical commit or any private workspace.

The primary was the held 196655-byte manuscript, SHA-256
`72ddd0fbecb7b023a44c2b85b66d5163288701ddeac2fb76ce015ea1467ba9bc`.
Only PDF file pages **1, 2, 5, 6, 7 and 8** were admitted. The
[read record](assets/PRIMARY_READ_RECORD.json) distinguishes images rendered,
displayed, actually read and assessed. The reviewer read both source accounts
and the entire slice, generated its own page images and page-limited text aids,
and used the images for decisive symbols and layout. Full-page context reading
does not verify the proofs or other results appearing on those pages.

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

Astra's integration accepts the completed literal comparison and retains every
qualification. Its custody checks and selected visual spot checks are not a
second whole-source examination. No mathematical inference, proof, claim tier
or general Collatz result is accepted or rejected on the strength of this report.

## Independence and preservation

The reviewer attests that it neither authored nor collaborated on the subject,
and began without construction history, prior review, author reasoning or root
intake discussion. Its selected controls were blind and sealed, with no sync,
children or retries. It reports no peer messages, excluded aids, consumer proof
or surrounding consumer reads. These are specific current-context facts and
attestations, not a certification of provider history.

The report, clause map, examined source bytes, exact consumer slice and own
primary views are retained verbatim. The JSON read and identity records are
**portable metadata editions**: selected-page commands have mechanically rebased
paths and tool basenames; runtime-only manifest provenance is omitted. The
[retention manifest](assets/RETENTION.json) gives every file hash, the original
metadata identities and an explicit list of reductions and path changes.
Neither the scientific observations nor the report's verdict was rewritten.
No launch record, allocation, process snapshot or private session material is
needed for the comparison.

## Rechecking the retained subject

From the repository root, with the shared tools installed:

```sh
uv run --no-sync python collatz/library/de_mol_2008_tag_systems_collatz/evidence/main.py
```

This checks retained bytes and scope metadata only. It performs no mathematical
verification and does not turn cached views into evidence of a proof. For a
fresh literal comparison, use the held PDF and the clause locators. The report
gives Poppler 26.07.0 commands for one selected page at a time; run them on a
copy or direct their outputs to scratch so that the preserved views stay intact.
