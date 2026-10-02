---
name: library/bell_coons_2017_transcendence_tests
desc: |
  Eigenvalue and finite Hankel-rank tests after an exact Mahler equation is known.
tags: []
sources: []
license: reserved
created: 2026-09-05T00:00:00Z
updated: 2026-09-17T09:26:49Z
---

# library/bell_coons_2017_transcendence_tests

[[library/_index|..]]

[[library/bell_coons_2017_transcendence_tests/bell_coons_2017_transcendence_tests.pdf|bell_coons_2017_transcendence_tests.pdf]]: ...

***

Jason P. Bell and Michael Coons, *Transcendence tests for Mahler functions*,
Proceedings of the American Mathematical Society **145** (2017), 1061–1070.
The working text is [arXiv:1511.07530v1](https://arxiv.org/abs/1511.07530v1),
[versioned PDF](https://arxiv.org/pdf/1511.07530v1), carrying the arXiv stamp
24 November 2015. Its first page also prints “Date: April 17, 2018”; these two
labels are retained as a version discrepancy, not silently reconciled. A DOI
and identity with the published text have not been checked. No explicit
redistribution license was established. Held as
[bell_coons_2017_transcendence_tests.pdf](bell_coons_2017_transcendence_tests.pdf):
165,145 bytes, SHA-256
`80829e1a53d2f3cb8d58ecd0bc186f51032c631b2f0f5bdd69840d679341d78f`. The arXiv
record names arXiv's non-exclusive distribution license (arXiv:1511.07530),
every other right reserved.

Read status: **unread** at theorem-consumption depth. The abstract, setup, and
Figures 1–2 on manuscript pp. 1–2 were inspected for orientation. No test is
extracted as an executable specification, and the formula thresholds and proofs
have not been verified.

The paper offers two useful prospective mechanisms. One associates a
characteristic polynomial and an eigenvalue to a Mahler equation and tests
whether their behavior is compatible with a rational function. The other uses
a finite matrix of coefficients, with dimensions controlled by the equation,
to distinguish rationality from transcendence. Before implementation, the
precise nonvanishing, root, convergence, and rank conditions must be read in
the chosen version and translated faithfully.

Such a test starts with a known exact Mahler equation. A finite coefficient
sample cannot establish that an arbitrary Collatz-derived series satisfies
that equation. The output is function transcendence over the complex rational
function field, not transcendence of every special value. This source therefore
fits after construction of a finite functional grammar and before a separate
regular-point value-transfer argument.
