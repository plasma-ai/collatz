---
requires_approval: false
effort: high
timeout: {{ work_timeout }}
---

## Inventory

Build a bounded inventory of the commissioned literature and its uses. Read
existing source cards and search source titles, author/year variants, editions,
original theorem labels, and consumer citations before proposing new records.
Identify one canonical home for each result and distinguish actual consumers
from prospective applications. Record gaps and priorities by mathematical use,
not by a target count of PDFs or pages.

Inspect each selected local artifact before treating it as held primary text. A
Git LFS pointer starts with `version https://git-lfs.github.com/spec/v1`; its
object ID and size describe a missing object, not a readable PDF. Record that
pointer identity and the missing-text limitation. Neither a tracked `.pdf` path
nor setup success establishes that its content is present. Do not pass pointer
text to extraction or claim source-reading coverage from it. Hydrate only the
commissioned objects when acquisition and network access are authorized; do not
run an unrestricted `git lfs pull` or fetch merely to clear a setup warning.
After authorized acquisition, verify the object identity and inspect the actual
source bytes before relying on them.

Within the commissioned acquisition authority, inspect the held primary text
first and obtain missing text through permitted publisher, repository, or author
sources. Confirm the downloaded object is the intended complete source, not a
landing page, abstract, broken file, or unannounced different version. Record
citation, stable public reference, edition/version, the URL and retrieval date
of the file obtained, the license or usage terms observed and where they were
read, local holding if allowed, and usable page numbering. Reconcile errata,
addenda, and alternate versions explicitly rather than combining their claims.
For a new tracked full text, preserve the source bytes and record attribution
and edition or version under the library holding policy. An arXiv paper the
library does not hold is brought in under `campaign/guides/sources.md` "Bring
in a paper as an admiral" when the commission grants the paper work, and
asked of the admiral through the clarification route otherwise.

When access is unavailable, record the reachable bibliographic reference, what
was actually inspected, the access limitation, and the affected extraction or
consumer obligation. Do not bypass access restrictions or imply paid access from
the task. A personal copy may inform an authorized reading; retain or
redistribute it only within the actual permission for that source. Keep
committed records readable without machine-local acquisition logs, and pass the
exact inspected inputs to commissioned reviewers within their scope. Preserve
source bytes and any pre-existing custody boundaries.

For each item, identify the statements to extract, relevant definitions and
dependencies, exact source locations, current read depth, and needed consumer
changes. Keep the working inventory in private scratch. Update source cards
within scope with durable provenance and access facts, including `unread` for
statements not checked against the primary text, and pass the reachable exact
inputs to EXTRACT.
