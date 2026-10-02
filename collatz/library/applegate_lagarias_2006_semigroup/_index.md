---
name: library/applegate_lagarias_2006_semigroup
title: "The 3x+1 Semigroup"
desc: |
  Exact rational semigroup characterization; a proved weakening of the orbit problem.
tags: []
sources: []
license: reserved
created: 2026-09-05T00:00:00Z
updated: 2026-09-17T09:26:49Z
---

# The 3x+1 Semigroup

[[library/_index|..]]

[[library/applegate_lagarias_2006_semigroup/applegate_lagarias_2006_semigroup.pdf|applegate_lagarias_2006_semigroup.pdf]]: ...

[[library/applegate_lagarias_2006_semigroup/theorem_1_1|theorem_1_1]]: Exact characterization by absence of a factor 3 in the reduced denominator.

***

David Applegate and Jeffrey C. Lagarias, *The 3x+1 Semigroup*, Journal of Number
Theory **117**(1) (2006), 146–159,
[DOI 10.1016/j.jnt.2005.06.010](https://doi.org/10.1016/j.jnt.2005.06.010).
The inspected [primary full text](https://arxiv.org/pdf/math/0411140v2) is
[arXiv:math/0411140v2](https://arxiv.org/abs/math/0411140v2), deposited May 4,
2005 and internally dated April 20. Pages and labels here refer to that
prepublication version. A general redistribution grant was not verified under
its legacy arXiv license: the abstract page reads "assumed 1991-2003 license"
(https://arxiv.org/abs/math/0411140v2, read 2026-10-02), every other right
reserved. Held as
[applegate_lagarias_2006_semigroup.pdf](applegate_lagarias_2006_semigroup.pdf):
183,248 bytes, SHA-256
`284979b80aee8a86c688a6c604a800ee2e0aea812aea29673a3084d03300d9c3`.

**Read status: claims checked for Theorem 1.1, preprint p. 2**, including the
semigroup generators on p. 1 and the direction of implication from Collatz.
The proof is not independently verified.

The paper replaces an ordered trajectory by a commutative product of ratios
associated with inverse steps. It gives a complete arithmetic description of
which positive rational numbers occur. The extracted
[[library/applegate_lagarias_2006_semigroup/theorem_1_1|Theorem 1.1]]
therefore resolves the weak semigroup formulation and the companion wild-number
question. It is a useful example of a Collatz-related relaxation for which a
complete theorem is possible.

For corpus research, the important interface is the loss of compatibility
between successive factors. An actual convergent trajectory yields a
semigroup representation, but an arbitrary product need not encode such a
trajectory. Any attempt to lift the characterization back to Collatz must
supply that missing ordered-orbit construction. The companion
[[library/lagarias_2006_wild_wooley/_index|Wild and Wooley Numbers]]
explains the smaller semigroup without the halving generator and its
algorithmic behavior; its older conjectural language should be read alongside
this completed characterization, rather than treated as an additional open
obstruction to the same semigroup result.
