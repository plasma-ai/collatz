---
name: barina_2020_convergence_verification
title: "Barina (2020): Convergence verification of the Collatz problem"
desc: |
  Barina (2020): the historical verification report below 2^68,
  with source maps, descent semantics and an inclusive-endpoint limitation.
tags: []
sources: []
license: unstated
created: 2026-07-25T02:24:57Z
updated: 2026-10-07T22:28:38Z
---

# Barina (2020): Convergence verification of the Collatz problem

[[_index|..]]

[[barina_2020_convergence_verification/barina_2020_convergence_verification.pdf|barina_2020_convergence_verification.pdf]]: ...

[[barina_2020_convergence_verification/evidence/_index|evidence/]]: Retained source-statement examination record for Barina (2020) and its exact
examined inputs.

[[barina_2020_convergence_verification/historical_verification_scope|historical_verification_scope]]: Barina's unnumbered Section 5 historical report for positive starts below
2^68, with descent semantics and the inclusive-endpoint consumer gap.

***

## Source and held version

David Barina, *Convergence verification of the Collatz problem*,
J. Supercomput. 77 (2021), 2681–2688; online 2020. This is the inherited
bibliographic citation for the eight-page author manuscript/postprint held
from the Brno University of Technology FIT publication repository.

[[barina_2020_convergence_verification/barina_2020_convergence_verification.pdf|The unchanged held PDF]]
is the canonical primary text. Its first page confirms the title, author,
Journal of Supercomputing manuscript heading and FIT affiliation. The manuscript
number and received/accepted dates are placeholders. The final volume, journal
pagination and online-publication date above are inherited metadata, not
confirmed by that page; FIT-repository custody is also inherited from the source
record. The held copy is not journal-paginated 2681–2688: its first file page
has no printed numeral, and its inspected subsequent pages use manuscript
numerals 2, 3, 6 and 7. The later
[[barina_2025_improved_verification_limit/_index|2025 article]] cites this
paper as its reference [4] (printed page 14 of 14) with the same volume and
pages, issue 3 and DOI 10.1007/s11227-020-03368-x.

The PDF has eight file pages. The copy's URL and retrieval date were not
recorded. Held as
[barina_2020_convergence_verification.pdf](barina_2020_convergence_verification.pdf):
205,829 bytes. The author manuscript prints no copyright or license statement,
and no publisher page applies to it; the term is unstated.

## Historical result and reading status

[[barina_2020_convergence_verification/historical_verification_scope|The canonical historical verification scope]]
records the unnumbered statement in Section 5, “Performance Evaluation,”
across printed pages 6–7 (file pages 6–7; zero-based PDF indices 5–6).
Barina reports that the project verified the conjecture for all numbers
**below** $2^{68}$ during September 2019–May 2020. Sections 1 and 3 give the
positive-integer domain and convergence to the cycle through 1. Section 2
describes descent below a start as the stopping criterion, distinguishing it
from counting all iterates to 1. The result page retains that distinction and
the strict endpoint; this is a historical finite-range report.

The following preserves the author-recorded reading account as of
2026-09-11; it is distinct from the independent review retained below.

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

The [[barina_2020_convergence_verification/evidence/verify/historical_verification_scope/_index|retained independent review]]
records a scoped historical source-statement and explicit-definition fidelity
PASS for that frozen revision. Its complete permitted-page context exposure is
recorded separately and does not rewrite the author account above. It verifies
neither the computation nor an inclusive endpoint or convention bridge, consumer
application, later-source assertion or tier. This filing and its new status
links are outside the reviewed pin and receive no new verdict. On 2026-10-07 the
consumer paragraph closing this card was rewritten to name the W92* cards, L9
and L83 directly, and the 2025 article's citation of this paper was added
under the source record; the source clauses the review compared are
unchanged.

## Consumer scope and the distinct later publication

[[../wiki/theory/g0_cycles/L46_records_are_rungs/_index|L46's T7 consumes a named finite-convergence hypothesis]]
$H(V)$ for every positive integer **at most** $V$, under shortcut $T$.
Its $V=2^{68}$ hypothesis includes an endpoint the source's strict historical
range omits. The result page names the separate endpoint justification and
convention identification still needed; it proves neither an endpoint bridge
nor the reported computation. L46's conditional standing is unchanged.

This paper does **not** supply the later $2^{71}$ floor. The
[[barina_2025_improved_verification_limit/_index|distinct 2025 source card owns the later publication's coverage]]:
its existing record identifies claims-checked coverage of Section 6's finite
convergence statement and Table 10's dated bound, with the computation not
independently verified or rerun. That prior record is preserved as separate
coverage; neither those pages nor the 2025 source were re-examined for this
historical extraction.

[[../wiki/theory/g0_cycles/L4_conditional_cycle_length_floor/_index|L4's literature paragraph]]
links the historical result page and keeps its $2^{71}$ hypothesis on the later
publication. Of the W92* cards whose hypothesis C2 is the floor
$X_0=2^{71}-1$,
[[../wiki/theory/g0_cycles/L227_w92_cor5_population/_index|L227]] links this
card for C2's computational provenance and places the $2^{71}$ figure on the
2025 publication, while
[[../wiki/theory/g0_cycles/L229_w92_window/_index|L229]] and
[[../wiki/theory/g0_cycles/L230_w92_closing_price/_index|L230]] link only the
2025 card. This paper supplies no such floor; the $2^{71}$ figure is the 2025
card's.
[[../wiki/theory/g2_divergence/b1/L9_bad_set_structure/_index|L9]] states its
floor as every $n\le 2^{68}$ reaching 1 under $C$: it attributes to this paper
only the strict-range descent report of pages 6-7 and states itself the two
bridging steps to the inclusive endpoint (strong induction below $2^{68}$, and
68 halvings at $2^{68}$), and
[[../wiki/theory/g2_divergence/b1/L83_asymptotic_size_floor/_index|L83]]
consumes that floor through L9. These consumer claims and
their proof chains are not covered by this reading, and none acquires a
$2^{71}$ warrant from the present source or the historical extraction.
