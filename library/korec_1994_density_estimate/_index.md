---
name: korec_1994_density_estimate
title: "Korec (1994): A density estimate for the 3x+1 problem"
desc: |
  Korec (1994): the set of n whose trajectory dips below n^theta has density
  1, for every theta > log 3 / log 4.
tags: []
sources: []
license: reserved
created: 2026-07-23T19:53:05Z
updated: 2026-11-25T05:13:14Z
---

# Korec (1994): A density estimate for the 3x+1 problem

[[_index|..]]

[[korec_1994_density_estimate/evidence/_index|evidence/]]: Retained Korec source-statement records and their exact subjects.

[[korec_1994_density_estimate/theorem_1|theorem_1]]: Korec's Theorem 1: for each real c > log_4 3, a density-one set of
nonnegative initial values has a shortcut-map iterate below its cth power.

***

## Source

The DML-CZ copy read identifies Ivan Korec, *A density estimate for the
3x+1 problem*, *Mathematica Slovaca* **44** (1994), no. 1, 85–89. Its cover
prints the persistent reference `http://dml.cz/dmlcz/133225`. The copy's URL and
retrieval date were not recorded. The copy contains
six PDF pages: the repository cover is PDF page 1 (zero-based index 0), and
journal pages 85–89 are PDF pages 2–6 (indices 1–5). This identity and page map
were inspected on the primary page images.

The copy read was `korec_1994_density_estimate.pdf`
(383,521 bytes). The repository cover (PDF page 1) prints "© Mathematical
Institute of the Slovak Academy of Sciences, 1994" and journal page 85 (PDF
page 2) prints "©1994", quoted as printed; the card infers no license from
them. Theorem 1, display (2), is on journal page 85 (PDF page 2, index 1),
together with the map, iteration, domain and asymptotic-density definitions
needed to state it. Its proof begins on page 87 and ends on page 88 (PDF pages
4–5, indices 3–4). These are location checks; they do not verify the proof.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Digest and reading status

[[korec_1994_density_estimate/theorem_1|Theorem 1, display (2), gives the canonical eventual power-descent statement]].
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
[[korec_1994_density_estimate/evidence/verify/theorem_1/_index|focused independent review records PASS]]
for the selected literal statement, explicit definitions, labeled elementary
convention translations and commissioned source-facing consumer clauses. It supplies no proof, actual consumer-dependency,
pointwise-convergence or tier warrant. This filing notice and later generated
metadata are outside that reviewed pin. The earlier reading account remains an
author report of activity.

The [[reading_routes|ensemble-theorem reading route]] uses Korec for
a descent comparison. The corresponding passage in
[[../wiki/theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]] explicitly cites
Korec only as comparison, not as a proof dependency. Its positive-integer
shortcut map has the same formula; the source's inclusion of zero does not
affect the asymptotic-density conclusion. Density one allows an exceptional
set and does not give a pointwise conclusion or prove that every positive
integer reaches $1$.

For related work on L32's exponent, see the
[[../wiki/research/g2_divergence/b2/class_a_statistics_l32/doors/sharper_constants/_index|dormant sharper-constants route]].
[[../wiki/theory/g2_divergence/bx/L71_counting_grade_nogo/_index|L71 records a limitation of the class-A counting input grade]].
These contextual links are outside the source-statement reading recorded above.

## Outside formalization

Azad and Shastri L. Nimmagadda's
[korec-lean](https://github.com/azadveersingh/korec-lean) repository, under
Apache-2.0 and created 2026-10-03, holds a Lean development of Theorem 1,
`Collatz.korec_density_one` in `formal/Collatz/Korec.lean`; its README calls
it the code of the two authors' paper *A short formal proof of Korec's
density theorem for the 3x+1 map* (2026), which was not located here. At the
README's tag v1, the statement, read as text on 2026-11-25 against
[the Theorem 1 page](theorem_1.md), says that for every real θ > log 3/log 4
the proportion of n < N with T^k(n) < n^θ for some k tends to 1 as N → ∞,
with T the shortcut map on the nonnegative integers and k = 0 allowed. With
θ for the source's c, these are the source's domain, iteration convention,
strict cutoff and natural density.
That is an author reading, outside the review record above, not a fidelity
audit. The same file derives the case θ = 1 as `terras_density_one`. The
README states that the code contains no `sorry` and that `#print axioms`
reports only `propext`, `Classical.choice` and `Quot.sound`; the folder's
`formal/lean-toolchain` pins `leanprover/lean4:v4.34.1`, with Mathlib
v4.34.1. The advisory of 2026-08-02 on a Lean 4 kernel soundness defect
(https://openwall.com/lists/oss-security/2026/08/02/1) states the affected
range as all Lean 4 versions up to and including v4.31.0, with nightlies
through 2026-07-27, and the fix as nightly-2026-07-29; v4.34.1 lies outside
that range. The development has not been built, replayed or audited here:
these are the authors' checks, reported and not counted, the read status
above is unchanged, and no corpus page consumes it.
