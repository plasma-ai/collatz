---
name: applegate_lagarias_2003_total_stopping_time
title: "Applegate–Lagarias (2003): Lower bounds for the total stopping time of 3x+1 iterates"
desc: |
  Infinitely many long convergent trajectories; preprint Theorem 1.1 checked.
tags: []
sources: []
license: reserved
created: 2026-09-05T00:00:00Z
updated: 2026-10-27T03:09:19Z
---

# Applegate–Lagarias (2003): Lower bounds for the total stopping time of 3x+1 iterates

[[_index|..]]

[[applegate_lagarias_2003_total_stopping_time/theorem_1_1|theorem_1_1]]: A ones-ratio of at least 14/29 infinitely often, and the resulting total-stopping-time lower bound.

***

David Applegate and Jeffrey C. Lagarias, *Lower bounds for the total stopping
time of 3x+1 iterates*, Mathematics of Computation **72** (2003), 1035–1049,
[DOI 10.1090/S0025-5718-02-01425-4](https://doi.org/10.1090/S0025-5718-02-01425-4).
The inspected [full text](https://arxiv.org/pdf/math/0103054v1) is
[arXiv:math/0103054v1](https://arxiv.org/abs/math/0103054v1), deposited March 8,
2001 and internally dated March 7. References below use this preprint's pages
and labels, not assumed journal pagination. The published citation is also
listed in the
[author's bibliography](https://websites.umich.edu/~lagarias/3x%2B1.html). The
legacy arXiv license supplies no verified general redistribution permission. The
copy read was `applegate_lagarias_2003_total_stopping_time.pdf`
(214,665 bytes).

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

**Read status: claims checked for Theorem 1.1, preprint p. 4**, with the map,
total stopping time, stopping-time ratio, and ones-ratio definitions on pp. 1–2.
The proof route was located; its computational certificates for
Theorem 1.1 were not rerun or independently verified. Separately, the
36 displayed rows of Table 2, preprint p. 11, were checked against
the page image. Their residue partition, unit guards and path
properties are re-derived and checked in
[[../wiki/theory/models_computation/pair_trace/L6027_monotone_guarded_code_graft/_index|L6027's finite guarded-code construction]].
This does not verify Theorem 3.1 or the larger certificates used for
Theorem 1.1.

The source constructs infinitely many inputs that do reach 1 but take a
provably large number of shortcut steps relative to the logarithm of the input.
Its [[applegate_lagarias_2003_total_stopping_time/theorem_1_1|Theorem 1.1]]
expresses the bound through the proportion of odd steps in the complete
convergent trajectory. This is useful for evaluating proposed uniform upper
bounds and for separating worst-case lower bounds from typical-orbit heuristics.

The argument uses inverse-tree certificates and a finite search, with an
infinite conclusion supplied by the paper's extension theorem. A report of that
search is not a fresh execution of its evidence. The source's stochastic
predictions are motivations of different standing from its certificate-based
theorem, and neither establishes convergence for arbitrary starting integers.
