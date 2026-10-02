---
name: library/korec_1994_density_estimate
desc: |
  Korec (1994): the set of n whose trajectory dips below n^theta has density
  1, for every theta > log 3 / log 4.
tags: []
sources: []
license: reserved
created: 2026-07-23T19:53:05Z
updated: 2026-09-11T06:52:17Z
---

# library/korec_1994_density_estimate

[[library/_index|..]]

[[library/korec_1994_density_estimate/evidence/_index|evidence/]]: Retained Korec source-statement records and their exact subjects.

[[library/korec_1994_density_estimate/korec_1994_density_estimate.pdf|korec_1994_density_estimate.pdf]]: ...

[[library/korec_1994_density_estimate/theorem_1|theorem_1]]: Korec's Theorem 1: for each real c > log_4 3, a density-one set of
nonnegative initial values has a shortcut-map iterate below its cth power.

***

## Source

[[library/korec_1994_density_estimate/korec_1994_density_estimate.pdf|korec_1994_density_estimate.pdf]] is the canonical source.

The held DML-CZ copy identifies Ivan Korec, *A density estimate for the
3x+1 problem*, *Mathematica Slovaca* **44** (1994), no. 1, 85–89. Its cover
prints the persistent reference `http://dml.cz/dmlcz/133225`. The copy contains
six PDF pages: the repository cover is PDF page 1 (zero-based index 0), and
journal pages 85–89 are PDF pages 2–6 (indices 1–5). This identity and page map
were inspected on the primary page images.

Held as [korec_1994_density_estimate.pdf](korec_1994_density_estimate.pdf):
383,521 bytes, SHA-256
`3111bcc638a563fa4395d8a090a4b563116f1ffe30aee136f6e24a76d4d97c77`. The
repository cover (PDF page 1) prints "© Mathematical Institute of the Slovak
Academy of Sciences, 1994" and journal page 85 (PDF page 2) prints "©1994",
quoted as printed; the card infers no license from them. Theorem 1, display
(2), is on journal page 85 (PDF page 2, index 1), together with the map,
iteration, domain and asymptotic-density definitions needed to state it. Its
proof begins on page 87 and ends on page 88 (PDF pages 4–5, indices 3–4). These
are location checks; they do not verify the proof.

## Digest and reading status

[[library/korec_1994_density_estimate/theorem_1|Theorem 1, display (2), gives the canonical eventual power-descent statement]].
For each fixed real $c>\log_4 3$, a set of nonnegative initial values of
asymptotic density one has some shortcut-map iterate below the $c$th power
of its initial value. The endpoint $c=\log_4 3$ is excluded. The original
statement has no upper restriction $c<1$, and its iteration convention
includes $T^0(y)=y$. The canonical page states the precise map, set and
density definition.

**Author-recorded read status: claims checked**, limited to Theorem 1 and display (2), with
the nonnegative-integer domain, shortcut map, iteration and asymptotic-density
definitions on journal page 85 (PDF page 2, zero-based index 1). These were
read clause by clause and compared with the primary page image. The cover
and journal page images were inspected for identity and page locations.
The proof location was checked, but the proof was not verified. Lemmas,
examples, proof-preparation results and cited sources are outside this
statement check. No alternative edition or erratum was consulted.

**Retained source-statement review:** The
[[library/korec_1994_density_estimate/evidence/verify/theorem_1/_index|focused independent review records PASS]]
for the selected literal statement, explicit definitions, labeled elementary
convention translations and commissioned source-facing consumer clauses at
`4bcaa6e8b30b87502bf24033c4c96118cbcd785d`. It supplies no proof, actual
consumer-dependency, pointwise-convergence or tier warrant. This filing notice
and later generated metadata are outside that reviewed pin. The earlier
reading account remains an author report of activity.

The [[library/reading_routes|ensemble-theorem reading route]] uses Korec for
a descent comparison. The corresponding passage in
[[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]] explicitly cites
Korec only as comparison, not as a proof dependency. Its positive-integer
shortcut map has the same formula; the source's inclusion of zero does not
affect the asymptotic-density conclusion. Density one allows an exceptional
set and does not give a pointwise conclusion or prove that every positive
integer reaches $1$.

For related work on L32's exponent, see the
[[research/g2_divergence/b2/class_a_statistics_l32/doors/sharper_constants/_index|dormant sharper-constants route]].
[[theory/g2_divergence/bx/L71_counting_grade_nogo/_index|L71 records a limitation of the class-A counting input grade]].
These contextual links are outside the source-statement reading recorded above.
