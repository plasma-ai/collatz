---
name: theory/models_computation/growing_burst_arithmetic/L8183_selected_near_basis_rigidity/_refutation
title: "Argument for L8183"
desc: "Exact counterexample to the statement and its scope."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T00:55:24Z
---

# Argument for L8183

***

This statement is false. Take the 32-digit word

```text
10000100110001111111110101101001
```

The exact integral rows are retained in the shared evidence asset
`assets/near_bases.json`. At (m,J)=(8,18),(9,20),(10,22) they have
dimensions 10,11,12, full rational kernel rank, and maximum l1 norms
40,47,58. Every row has strictly nonzero evaluation at rho and satisfies
the stated rational near inequality. The leading minors are -4, -6 and -17,
checked from the literal word.

The evidence independently checks all row equations, all ranks, all
evaluations and the exact norm limits. It also retains full dominant
comparison bases for the same kernels. Thus nearness of a selected basis
is not a basis-independent condition and does not force degeneracy.

This is a finite formal-word counterexample. It makes no assertion that
every affordable relation is near, that one unchanged small positive
integer realizes all these scales, or that an infinite native trajectory
exists. Those stronger source-conditioned premises are not refuted.
