---
name: library/barina_2020_convergence_verification/evidence/verify/historical_verification_scope
desc: Scoped historical source-statement and definition fidelity PASS, with strict endpoint and computation/application limits preserved.
tags: []
sources: []
created: 2026-09-11T06:09:31Z
updated: 2026-09-11T06:13:10Z
---

# library/barina_2020_convergence_verification/evidence/verify/historical_verification_scope

[[library/barina_2020_convergence_verification/evidence/verify/_index|..]]

***

**Recorded verdict: scoped historical source-statement and explicit-definition
fidelity PASS.** The [original report](assets/REPORT.md.txt) records a failed
attempt to refute the commissioned fidelity claim. It does not verify the
historical computation, proofs, consumer applications, numerical choices or
mathematical tier. The [original source map](assets/SOURCE_MAP.md.txt)
retains the comparison locations, exact inputs, complete contextual exposure
and unresolved matters.

## Exact subject and filing boundary

The reviewed subject is revision `b8fdc81b0f4a0eb2a4965c50904598fde5388dec`.
That revision is not in the repository's history, so the two full source-page
subjects, including their metadata and qualification-only consumer hooks, are
preserved as plain files under [`assets/subject/`](assets/subject/), at their
repository-relative paths of that revision:
[`_index.md`](assets/subject/collatz/library/barina_2020_convergence_verification/_index.md.txt)
and
[`historical_verification_scope.md`](assets/subject/collatz/library/barina_2020_convergence_verification/historical_verification_scope.md.txt).
The snapshots are kept byte for byte, with `.txt` appended to each filename,
including the source card's own provenance line for the held PDF as it stood at
that revision. The held PDF is the one on the source card.

The filing preserves the reviewed source bodies except narrow status/retention
additions and replacement of the stale assertion that no independent record
was attached. The author-reading account remains a historical account, distinct
from the independent review's wider permitted-page contextual exposure. The
two consumer files are exactly the reviewed blobs; the filing changes none of
their formulas, frontmatter, proof or conditional standing. New status links,
this wrapper and generated navigation are outside the reviewed revision and
receive no new fidelity verdict. A later changed statement does not inherit
this PASS by keeping its filename.

Consumer reading was restricted to the following inclusive ranges at the
subject pin. Both consumer files at the reviewed revision are byte-identical
to their copies at main revision `cd9b45d8ea23`, so
`git show cd9b45d8ea23:<path>` recovers them. Whole-file identity is not
permission to read whole consumer bodies.

| Consumer | Permitted lines | Assessed source-facing portions |
| --- | --- | --- |
| `collatz/theory/g0_cycles/L46_records_are_rungs/_index.md` | 31–37 | Context only: inclusive hypothesis and conditional setting. |
| Same L46 page | 103–118 | Historical attribution and strict range; descent/convergence and unresolved endpoint/convention qualification within 108–118. |
| Same L46 page | 161–171 | Historical Barina-facing 161–166 and separation from later-source warrant. |
| `collatz/theory/g0_cycles/L4_conditional_cycle_length_floor/_index.md` | 139–145 | Historical attribution and separation from the later bound, source-facing 139–144. |

The remaining permitted context includes formulas, conditional-bound claims,
T5/T6/T7 correctness/standing assertions, Eliahou/Halbeisen and inherited
derivation/proof-path remarks. None receives a mathematical verdict. Excerpt
boundary sentences were not completed by reading omitted neighbors, and linked
targets were not followed.

## Supported historical clauses and unresolved seams

The reviewer compares the Section 5 report that the distributed project verified
the conjecture during September 2019–May 2020 for numbers **below** `2^68`,
with the positive-integer domain supplied by Sections 1 and 3. The resulting
literal range is `1 <= n < 2^68`. Its inclusive integer-range spelling ending
at `2^68 - 1` is treated as notation, not an additional computation or bound.
The split sentence begins at the bottom of printed/file page 6 and continues
immediately below Table 1 on printed/file page 7. It is unnumbered historical
prose, not a theorem numbered by the map displays.

The reported comparison covers the explicit ordinary `C` and shortcut `T`
parity formulas in displays (1) and (2), the positive domain and the source's
cycle-through-1 convergence convention. It does not prove equivalence of the
maps or identify every consumer convention through an unstated argument.
The Section 2 definitions distinguish stopping time/glide, stopping on an
iterate below the original start, from total stopping time/delay, counting
iterates to 1. The source says it targets the former kind of verification.

No separate `n=1` rule is given in the inspected definition paragraph. A
universal strict-descent certificate, base-case treatment and aggregation from
descent certificates to the entire finite range are not established. The
historical convergence report and the described per-start stopping criterion
remain distinct. No algorithm, implementation, per-start trace, work-unit
check or coverage proof was audited.

The consumer's `H(V)` includes every positive integer **at most** `V` under its
shortcut convention. The historical sentence therefore does not establish
inclusive `H(2^68)`: endpoint convergence and convention identification remain
separate obligations. No endpoint orbit or induction was supplied, no parameter
was replaced, and no resulting floor or numerical consequence was assessed.
The distinct 2025 publication, its existing coverage and later `2^71`
attribution remain outside the review. Additional W92*, L227/L230, L9/L83 and
other hooks were checked only for explicit separation, not opened or accepted.
Neither source reading nor this PASS supplies a computation or application
warrant or changes a claim tier.

## Held primary identity and complete exposure

The primary is David Barina, *Convergence verification of the Collatz problem*,
the [held PDF](../../../barina_2020_convergence_verification.pdf) on the source
card. The reviewer reports seeing the title, author, Journal of Supercomputing
manuscript heading, manuscript-number and received/accepted placeholders, and
FIT/Brno affiliation. The first page has no printed numeral; the other
inspected pages bear numerals 2, 3, 6 and 7.

The final journal volume/page span, online-publication date, FIT-repository
custody, editorial history and asserted complete eight-page extent were not
independently authenticated from the five selected images. No journal-to-held
pagination map, additional edition or omitted page was examined to settle them.
The exact PDF identity does not itself establish historical custody.

The actual primary reading consisted of **whole one-based file pages 1, 2, 3,
6 and 7**, including all context on those pages. The five own PNGs were rendered
with `pdftoppm 26.07.0` at 200 DPI, 1654 × 2339 pixels, and displayed whole at
original detail. No crops, OCR, text extraction or author-provided images were
used. The complete contextual exposure is preserved in the original map; in
particular:

- Page 1 included the manuscript/contact block, abstract and its algorithm,
  performance and path-record claims, keywords and full Section 1 discussion.
- Page 2 included introduction continuation on factorization, tag systems and
  algorithms; the two verification definitions; performance comparisons and
  the opening Roosendaal paragraph/URL.
- Page 3 included continued related-work and BOINC discussion, prior records and
  performance figures, both map displays, following factorization prose and URLs.
- Page 6 included the opening fragment, sieve/compression/work-unit discussion,
  hardware/arithmetic, path records, work-checks, performance/open-source text
  and the historical project paragraph. The opening fragment depends on an
  omitted preceding page and remains unresolved; page 5 was not read to complete it.
- Page 7 included all Table 1 headings, six rows and caption, the historical
  continuation, path-record definition/prediction/display (7)/starting-value
  material, conclusion and acknowledgment.

Contextual algorithms, literature, computations, tables, path records and
proof-bearing assertions receive no verification credit and supply no missing
definition, premise or closure. Citations and URLs were not followed. File
pages 4, 5 and 8 remained outside the reading set. A later mechanical rebuild
rendered the same five pages again; its byte-identical second image set was not
displayed and added no semantic reading. No excluded page or accidental excluded
exposure is reported.

## Independence and historical disclosures

The reviewer reports an isolated context with no authorship, collaboration or
private author context, and no prior report, private notes, sibling work or
external-source exposure. No author communication, delegation or source-link
expansion occurred. It reports checking the twelve Git input identities and
five separately labeled excerpts before the relevant reads and at later
boundaries.

The original report/map distinguish operating-document reads from source
assessment and record redisplays recovering a truncated combined operating
response. The root rules were read as supplied; the matching frozen root
AGENTS copy was identity-checked without a separate display. The full exposure
inventory remains a reviewer disclosure, not a newly certified history or an
independent proof by this filing.

This filing read the complete original report/map and the selected documentary
source text. Original PDF, image and helper bytes were handled only as opaque
retained data. No primary rendering/reading, helper execution, fresh
mathematical examination or new fidelity verdict was performed for this filing.

## Preserved records

The [original report](assets/REPORT.md.txt) and [source
map](assets/SOURCE_MAP.md.txt) are the examiner's documents; every comparison,
excerpt range, read-scope statement and finding is theirs. The source map's
input inventory lists the mathematical inputs by path and reading depth; the
repository pages the examiner read as operating context (README, wiki
conventions and campaign guides at the subject revision) are named in prose as
isolation facts and omitted from the inventory because they are not mathematical
inputs. Under convention 9 the following were taken out of both documents:
per-file SHA-256 columns and hash sentences; byte counts and Git blob ids of
repository files, manifests and slices; the reviewer's deployment identifiers,
so that the reviewer is named by role and model only; the inventory of the
reviewer's own deployment files; and the passages recording the reviewer's
operating context and delivery state, which `wiki/verification.md` excludes from
the durable record. The sentences that described the delivered input copies,
page images, helpers and records as retained were put in the past tense, so that
they describe the original return. The subject revision, paths, read scopes,
comparisons, findings and PASS verdict are unchanged. The reviewed source pages
are preserved under `assets/subject/` as described above.

The examiner's five page images, the identity manifests, the coverage and
render records, the rebuild helper and the delivery records from the original
return are not retained. The report's mentions of them describe the original
delivery: the images are reproducible from the held PDF at the recorded pages
and resolution, and the helper's reported successful rebuild and
changed-manifest refusal remain the reviewer's reports, not rerun here.
Machine-local paths inside the original documents are historical provenance,
not fresh-clone dependencies. Reconstruction or byte equality alone is not a
source-fidelity or mathematical verdict.
