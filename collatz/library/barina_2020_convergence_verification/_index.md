---
name: library/barina_2020_convergence_verification
desc: |
  Barina (2020): the historical verification report below 2^68,
  with source maps, descent semantics and an inclusive-endpoint limitation.
tags: []
sources: []
license: unstated
created: 2026-07-25T02:24:57Z
updated: 2026-09-17T09:26:49Z
---

# library/barina_2020_convergence_verification

[[library/_index|..]]

[[library/barina_2020_convergence_verification/barina_2020_convergence_verification.pdf|barina_2020_convergence_verification.pdf]]: ...

[[library/barina_2020_convergence_verification/evidence/_index|evidence/]]: Retained source-statement examination record for Barina (2020) and its exact
examined inputs.

[[library/barina_2020_convergence_verification/historical_verification_scope|historical_verification_scope]]: Barina's unnumbered Section 5 historical report for positive starts below
2^68, with descent semantics and the inclusive-endpoint consumer gap.

***

## Source and held version

David Barina, *Convergence verification of the Collatz problem*,
J. Supercomput. 77 (2021), 2681–2688; online 2020. This is the inherited
bibliographic citation for the eight-page author manuscript/postprint held
from the Brno University of Technology FIT publication repository.

[[library/barina_2020_convergence_verification/barina_2020_convergence_verification.pdf|The unchanged held PDF]]
is the canonical primary text. Its first page confirms the title, author,
Journal of Supercomputing manuscript heading and FIT affiliation. The manuscript
number and received/accepted dates are placeholders. The final volume, journal
pagination and online-publication date above are inherited metadata, not
confirmed by that page; FIT-repository custody is also inherited from the source
record. The held copy is not journal-paginated 2681–2688: its first file page
has no printed numeral, and its inspected subsequent pages use manuscript
numerals 2, 3, 6 and 7.

The PDF has eight file pages. The copy's URL and retrieval date were not
recorded. Held as
[barina_2020_convergence_verification.pdf](barina_2020_convergence_verification.pdf):
205,829 bytes, SHA-256
`6df53d8f2a41d032f215209f06a021d35e447f6bdf222f1d557be730b64409dc`. The author
manuscript prints no copyright or license statement, and no publisher page
applies to it; the term is unstated.

## Historical result and reading status

[[library/barina_2020_convergence_verification/historical_verification_scope|The canonical historical verification scope]]
records the unnumbered statement in Section 5, “Performance Evaluation,”
across printed pages 6–7 (file pages 6–7; zero-based PDF indices 5–6).
Barina reports that the project verified the conjecture for all numbers
**below** $2^{68}$ during September 2019–May 2020. Sections 1 and 3 give the
positive-integer domain and convergence to the cycle through 1. Section 2
describes descent below a start as the stopping criterion, distinguishing it
from counting all iterates to 1. The result page retains that distinction and
the strict endpoint; this is a historical finite-range report.

The following preserves the author-recorded reading account at revision
`b8fdc81b0f4a0eb2a4965c50904598fde5388dec`; it is distinct from the
independent review retained below.

**Read status: claims checked**, limited to the following clauses, inspected
against primary page images:

- First file page (PDF index 0, no printed numeral): identity and manuscript
  placeholders; Section 1's positive domain, ordinary map and cycle-through-1
  convergence convention.
- Section 2, printed/file page 2 (PDF index 1): stopping time/glide as descent
  below the initial start; total stopping time/delay as iterates to 1; the
  author's stated focus on the first kind of verification.
- Section 3, printed/file page 3 (PDF index 2): domain and convergence
  convention; ordinary and shortcut map displays (1) and (2), including their
  parity branches and the source's introduction of the modified formulation.
- Section 5, printed/file pages 6–7 (PDF indices 5–6): historical project
  attribution, September 2019–May 2020 interval, and strict range below $2^{68}$.

This coverage replaces the prior unread status only for those clauses. No
source proof, algorithm, computation or performance audit is recorded. The
inspected stopping-time paragraph does not specify a separate $n=1$ base-case
rule; it is not read as a universal strict-descent certificate for every
positive start. Proofs, implementation, evidence of full computational coverage,
path records and file pages 4, 5 and 8 remain outside this reading coverage.

The [[library/barina_2020_convergence_verification/evidence/verify/historical_verification_scope/_index|retained independent review]]
records a scoped historical source-statement and explicit-definition fidelity
PASS for that frozen revision. Its complete permitted-page context exposure is
recorded separately and does not rewrite the author account above. It verifies
neither the computation nor an inclusive endpoint or convention bridge, consumer
application, later-source assertion or tier. This filing and its new status
links are outside the reviewed pin and receive no new verdict.

## Consumer scope and the distinct later publication

[[theory/g0_cycles/L46_records_are_rungs/_index|L46's T7 consumes a named finite-convergence hypothesis]]
$H(V)$ for every positive integer **at most** $V$, under shortcut $T$.
Its $V=2^{68}$ hypothesis includes an endpoint the source's strict historical
range omits. The result page names the separate endpoint justification and
convention identification still needed; it proves neither an endpoint bridge
nor the reported computation. L46's conditional standing is unchanged.

This paper does **not** supply the later $2^{71}$ floor. The
[[library/barina_2025_improved_verification_limit/_index|distinct 2025 source card owns the later publication's coverage]]:
its existing record identifies claims-checked coverage of Section 6's finite
convergence statement and Table 10's dated bound, with the computation not
independently verified or rerun. That prior record is preserved as separate
coverage; neither those pages nor the 2025 source were re-examined for this
historical extraction.

[[theory/g0_cycles/L4_conditional_cycle_length_floor/_index|L4's later-floor provenance paragraph]]
attributes its $2^{71}$ hypothesis to a later published figure while linking
this historical card. The strict historical statement must be distinguished
from that later provenance. The card's inherited attribution also associates
$X_0=2^{71}-1$ with the W92* chain, from
[[theory/g0_cycles/L227_w92_cor5_population/_index|L227's inherited population hook]]
through
[[theory/g0_cycles/L230_w92_closing_price/_index|L230's inherited closing-price hook]],
and names L9 and L83 among floor consumers. Those additional consumer claims
and their proof chains are not covered by this reading. None acquires a
$2^{71}$ warrant from the present source or the historical extraction.
