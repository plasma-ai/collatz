---
name: theory/spine_potential/L13350_distinct_prefix_carry_bound/_proof
desc: "On a distinct shortcut orbit prefix the odd-step carry factor satisfies E_t^6<=6(t+1), bounding each state by its coefficient times a slowly growing factor. Complete argument and scope."
tags: []
sources: []
created: 2026-10-31T20:24:32Z
updated: 2026-10-31T20:24:32Z
---

# theory/spine_potential/L13350_distinct_prefix_carry_bound/_proof

***

An even step halves x, and an odd step gives
(3x+1)/2=(3/2)x(1+1/(3x)). Multiplying over the first t steps gives
the exact carry identity

```text
x_t=m lambda_t(m) E_t,
E_t=product_(j<t, x_j odd)(1+1/(3x_j)).                 (1)
```

Assume x_0,...,x_t are distinct. The odd values among x_0,...,x_(t-1)
are r<=t distinct positive odd integers y_1<...<y_r, so y_i>=2i-1.
For x>1,

```text
(1+1/(3x))^6 < (x+1)/(x-1),
(3x)^6(x+1)-(3x+1)^6(x-1)
 =243x^5+675x^4+405x^3+117x^2+17x+1>0.                (2)
```

Bound the first factor by 4/3, since y_1>=1. For i>=2,
y_i>=2i-1>1, and (x+1)/(x-1) decreases in x, so the sixth power of
the factor from y_i is less than i/(i-1). These telescope, giving
E_t^6<=(4/3)^6 r<=6(t+1), since (4/3)^6<6 and r<=t. If r=0, E_t=1
gives the same bound. Substituting into (1) gives
x_t<=m lambda_t(m)[6(t+1)]^(1/6). The argument uses distinct integers;
it does not apply to a dense sequence of real or 2-adic states.
