---
name: theory/models_computation/growing_burst_arithmetic/L8171_primitive_positive_grouping_bounds
title: "L8171: Product floors for positive burst grouping"
desc: "Product floors for positive burst grouping."
tags: []
sources: []
id: "L8171"
statement: "In the notation of L8170 let w_0=v_0/3^{v_3(v_0)}, A_r=sum_{i<r}k_i\nand C=sum_j U_j. If 2^{A_r-k_0}>=w_0, the primitive two-coordinate form\nproduct of (X,C), using coordinates at infinity and three and (X+C,C) at\ntwo, is at least (2^{e_0}-1)/(3^{k_0}v_0+2^{e_0}-1)>0. The hypothesis\neventually holds for every fixed original. If instead every intervening\ne_i=1 and k_i<=K, every partition of the offsets into m nonempty sets,\ncontiguous or otherwise, has primitive product at least w_0/(2^{m(K+1)}g^{m+1})\nand at least w_0 3^{sum_{i=1}^{r-2}k_i-(m-1)K}/(2^D g^{m+1}), where g\nis the full grouped gcd. These are bounds for these particular positive\ngroupings and forms, not for all arithmetic methods."
status: "proved"
tier: 0
depends_on: ["L8170"]
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T16:31:59Z
---

# L8171: Product floors for positive burst grouping

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8171_primitive_positive_grouping_bounds/_proof|_proof]]: Product floors for positive burst grouping; complete author proof and scope.

***

In the notation of L8170 let w_0=v_0/3^{v_3(v_0)}, A_r=sum_{i<r}k_i
and C=sum_j U_j. If 2^{A_r-k_0}>=w_0, the primitive two-coordinate form
product of (X,C), using coordinates at infinity and three and (X+C,C) at
two, is at least (2^{e_0}-1)/(3^{k_0}v_0+2^{e_0}-1)>0. The hypothesis
eventually holds for every fixed original. If instead every intervening
e_i=1 and k_i<=K, every partition of the offsets into m nonempty sets,
contiguous or otherwise, has primitive product at least w_0/(2^{m(K+1)}g^{m+1})
and at least w_0 3^{sum_{i=1}^{r-2}k_i-(m-1)K}/(2^D g^{m+1}), where g
is the full grouped gcd. These are bounds for these particular positive
groupings and forms, not for all arithmetic methods.

## Standing and verification

The [proof](_proof.md) is complete at author standing, tier 0. No independent
review or formal verification is claimed. The
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/_index|shared research evidence]] checks exact finite
instances and control cases, not the universal theorem by enumeration.
Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/evidence/main.py
```

## Roadmap

The statement is proved at the stated standing. Its use and limits in the
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/_index|one-source divergence sketch]] are explicit.
No exclusion of every divergent Collatz orbit follows from this claim alone.
