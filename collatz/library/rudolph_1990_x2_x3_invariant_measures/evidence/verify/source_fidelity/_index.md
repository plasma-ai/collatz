---
name: library/rudolph_1990_x2_x3_invariant_measures/evidence/verify/source_fidelity
desc: |
  Focused independent comparison of Rudolph's Theorem 4.9, Corollary 4.10 and
  required definitions with three source accounts and one citation slice.
  Literal comparisons complete; notation and mathematical interpretations qualified.
tags: []
sources: []
created: 2026-09-14T06:29:28Z
updated: 2026-09-14T06:29:28Z
---

# library/rudolph_1990_x2_x3_invariant_measures/evidence/verify/source_fidelity

[[library/rudolph_1990_x2_x3_invariant_measures/evidence/verify/_index|..]]

***

## Subject and standing

The [report](assets/REPORT.md.txt) and [clause map](assets/SOURCE_MAP.md.txt)
record the fresh-context examination by an isolated reviewer (Codex,
`gpt-6-astra` at `max` effort). They are the reviewer's documents, findings
theirs; the report's three SHA-256 lines (primary PDF, whole consumer object
and consumer slice), the clause map's PDF digest, the byte counts and Git blob
identifier of the held PDF and whole consumer object, the reviewer's node name
and the report's node-configuration, subscription-table and delivery-marker
sentences were taken out under convention 9, and the report's package
description no longer names the unretained page renders or the artifact hashes
and byte lengths its records do not carry; the reviewer is named by role and
model, and the subject revision, paths, slice bounds, coverage and verdict are
unchanged. The two documents carry the sibling records' `.md.txt` names. The
result is **COMPLETE_WITH_FINDINGS**: an accepted focused source-attribution
comparison, with no proof verification or claim-tier warrant.

The exact subject is commit `6655b1716df715c0c7e36b51b1c4d3f763bec682`, tree
`d171f031f7c235b7330dc8dcd179c8854989bbb9`: the source card, Theorem 4.9 and
Corollary 4.10 accounts, and only bytes `[12013,12792)` of the
`rj_affine_rigidity_program` card. All 779 bytes of that consumer slice were
assessed for source-facing attribution.
The whole consumer was handled opaquely; no surrounding argument was read.
That commit is not in this repository's history. The exact pages the reviewer
read are preserved as plain files under `assets/artifacts/subject/` at their
repository-relative paths, byte for byte as reviewed, including the source
card's own SHA-256 provenance line for the held PDF: the source card
`_index.md`, `theorem_4_9.md`, `corollary_4_10.md`, and the consumer slice as
`consumer_excerpt.txt`. The [input identities](assets/INPUT_IDENTITIES.json)
map each reviewed path and the consumer slice bounds to those snapshots.

The primary was the held
[PDF](../../../rudolph_1990_x2_x3_invariant_measures.pdf) on the
[source card](../../../_index.md).
Admitted file pages were **1, 2, 3, 4, 5, 10 and 11**, corresponding to printed
395–399, 404 and 405. On file page 10 only the named Lebesgue measure and the
opening projection notation received assessment. The
[read record](assets/PRIMARY_READ_RECORD.json) separates full-page exposure
from assessed regions, including incidental proof context. It records the
reviewer's own 200-dpi page images and a 400-dpi enlargement of the page-5
measure-class line; images controlled the hats and formulas that text
extraction lost. Those renders and their text aids are not retained: the
examination read the held PDF at the recorded revision, and the read record's
page-limited commands reproduce them from it.

## Findings and disposition

Rows A01–A07, B01–B09, D01–D23, K01–K07 and P01–P11 contain the required
literal comparisons. The numbered theorem retains the hatted measure, lifted
class and partition `P`. The distinct circle statement retains joint multiplier
invariance, generated-semigroup ergodicity and positive entropy for at least one
generator. The corollary's mixed hatted-class and unhatted-measure notation is
preserved. No contradicted literal clause or required missing comparison was
established.

Row I07 records a definite glyph difference: on printed page 399 the definition
of the lifted invariant-measure class uses plain `M`, followed by hatted `M_0`.
The account's explanatory table had supplied a hat on the former. Because the
table introduced explanatory notation, the reviewer did not treat this as a
proved mathematical error; it retained the unflagged normalization as an
interpretive-attribution issue. The current table now labels that normalization
explicitly. The original table and report remain unchanged in this record, and
the read record keeps the crop command for the enlarged witness; the later
clarification is not the subject of the earlier review.

The hatted-Lebesgue identification, typed projection identities, ergodicity
characterization, measurable-inverse explanation and point-mass reasoning remain
**unresolved as mathematical inferences** in this focused examination. It did
not prove or refute them. Likewise, the packet supports the account's stated
attribution boundary for “positive entropy for a semigroup element”; it does
not adjudicate the broader mathematical implication or other literature.

The selected consumer slice already disclaimed that broader attribution and
distinguished the circle statement from lifted Theorem 4.9. Its argument outside
the slice was not examined. The current consumer citation retains those
qualifications. No AIR+, affine-balance, integer-origin, point-mass or other
consumer law follows from accepting this source comparison.

This filing accepts completion of the literal comparison and retains the
qualifications. Scope checks and a selected visual check of the
measure-class witness are not a second whole-source examination. The source
accounts remain author-recorded, with this separately attributed focused review.

## Independence and preservation

The reviewer attests that it was neither author nor collaborator and began
without construction history, prior substantive review, root intake discussion
or another review's continuation. It reports isolated operation with no peer
communications or other jobs, no excluded aids and no subject drift. Its
scientific reads were the three accounts, exact slice and admitted primary
pages. These attestations support the identified context's independence;
they do not certify provider history or the author's earlier reading record.

The report and clause map are the reviewer's text apart from the lines named
above; the source snapshots and raw slice are the reviewer's, findings theirs.
The read and identity JSON files are **portable metadata editions**: they
identify the subject by its revision, its repository-relative paths and the
snapshots under `assets/artifacts/subject/`, carry no runtime-only manifest
provenance, name the reviewer by role and model, and each file's
`retention_edition` member states that standing. The read record's list of the
reviewer's own primary views is empty because those views are not retained; its
render commands remain and name the held PDF relative to the record's assets
directory, the same primary the reviewer read from a working copy that is not
kept. Scientific observations, coverage, independence and verdicts remain
attributed to the original reviewer. No launch commands, allocations, message
transcripts, process logs or private working files are retained or required.

## Rechecking the retained subject

From the repository root, with the shared tools installed:

```sh
uv run --no-sync python collatz/library/rudolph_1990_x2_x3_invariant_measures/evidence/main.py
```

This checks that the retained snapshots and scope metadata are present and
consistent, not mathematical truth.
To repeat the literal comparison, use the PDF, selected pages and clause map.
The report and portable read record give the Poppler 26.07.0 page-limited
commands and the page-5 crop parameters. Reproduce into scratch or on a copy;
successful rendering does not verify the printed proofs.
