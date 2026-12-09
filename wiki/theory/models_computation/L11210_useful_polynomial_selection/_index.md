---
name: theory/models_computation/L11210_useful_polynomial_selection
title: "Useful coefficient selection for the complete Thue source"
desc: "The open inhomogeneous polynomial coefficient bound retaining the actual binary direction after specialization."
tags: []
sources: []
id: L11210
statement: |
  In L11207's complete source take epsilon_k=popcount(k) mod 2.
  For n>=1 set d=ceil(3n/2), J=floor(9n/4), D=ceil(21n^2/25).
  There exist constants C>=0, 0<=eta<9781/3280, and n0>=1 such that
  for every n>=n0 an integral polynomial tuple P of degree at most D
  satisfies K*P=0 and coefficient supremum at most 2^(eta*n^2+C*n),
  and its specialization (z0^(-j)P_j(q0))_j is nonzero with primitive
  integral representative whose n-th coordinate is odd.
status: open
depends_on: [L11207]
created: 2026-10-29T00:00:00Z
updated: 2026-12-09T06:46:49Z
---

# Useful coefficient selection for the complete Thue source

[[theory/models_computation/_index|..]]

***

**Standing.** Open. This is an actual-source selection problem, with no
independently confirmed weaker-keystone classification. Its all-binary-tape version,
with the same constants, would be stronger and is not presumed.

[[theory/models_computation/L11207_polynomial_quadratic_kernel/_index|The homogeneous coefficient theorem]]
constructs a short nonzero specialization but does not preserve this parity.
Its average degree estimate does not bound every polynomial basis degree.
[[theory/models_computation/L11208_polynomial_specialization/_index|The exact specialization quotient]]
shows why large coefficient dimension need not give many evaluated directions.

The [[theory/models_computation/L11209_polynomial_value_consumer/_index|fully paid consumer]]
would turn this statement into irrationality of the complete Thue source.
That consequence still acquires no arbitrary native itinerary or other source
language. No equivalence with L11182's different weighted coset, the
second-largest-minimum problem, or the interval product supplier is claimed.

## Roadmap

[[research/models_computation/source_arithmetic_tools/mahler/polynomial_selection|The proposed repair]]
selects in the actual binary class and retains complete image cancellations.
Its six finite tests establish solvability and useful image forms, not this
uniform coefficient bound. A source-specific coset representative estimate,
or a different paid source-line escape, is required.
The [[theory/models_computation/L11213_newton_useful_selection/_index|Newton-pivot variant]]
uses a sufficient vector predicate implied by this one. No strict
separation of the existential height statements has been proved.
