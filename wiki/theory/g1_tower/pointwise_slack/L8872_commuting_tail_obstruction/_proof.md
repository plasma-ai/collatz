---
name: theory/g1_tower/pointwise_slack/L8872_commuting_tail_obstruction/_proof
desc: |
  A common affine fixed point gives finite ordinary-source divisibility, with its zero branch handled at fixed dimension one.
tags: []
sources: []
created: 2026-10-28T19:44:41Z
updated: 2026-10-28T19:44:41Z
---

# theory/g1_tower/pointwise_slack/L8872_commuting_tail_obstruction/_proof

***

Each R_i is a nonzero integer prime to six. Since C_i too is prime
to six, the reduced signed numerator P and positive denominator Q of
their common ratio are odd. Multiplying an edge by Q gives

```text
2^K_i(Qm_(i+1)+P)=3^D_i(Qm_i+P).
```

Iterating from the one ordinary tail bank b proves the displayed
prefix identity. If U=Qb+P is nonzero, then Qm+P is nonzero and
even, so v2(U)=B+v2(Qm+P)>=B+1. A fixed finite v2(U) forbids
an infinite tail with K_i>=2.

If U=0, the identity forces Qm+P=0 for every bank, hence m=b
throughout. Each edge is now a self-loop. At delta=.01, its original
floor gives

```text
K-log b-log C-.01log(2^K b)
 >=.039K-1.01log b.
```

For this fixed b the right side eventually exceeds one as K tends
to infinity. But the
[[theory/g1_tower/pointwise_slack/L8863_fixed_length_clock_threshold/_index|fixed-length
threshold theorem]], at r=1 and its explicit published premise, makes
the left side strictly less than log2(2)=1 once K>=k(1,.01).
This contradiction excludes that branch under the stated growing
clock assumption. It uses no threshold at a varying dimension.

**Controls and verification record.** The source valuation is that
of one nonzero ordinary integer; a changing finite CRT source would
not give this obstruction. Repeated equal-clock C=1 words retain the
finite valuation bound. Native minus has 2^3=3^2-1 and native five
has 2^7=5^3+3 at the fixed bank one: both are zero branches with
bounded clocks and their actual signs or multipliers. No conclusion
about them follows from the positive-three growing-clock step.
This conditional proof is author-recorded, without independent review.
