---
name: theory/spine_potential/L8951_packet_excursion_implications/_proof
desc: "The packet bound lies between two different polynomial excursion bounds; neither reverse implication is asserted. Complete argument and scope."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-31T20:24:32Z
---

# theory/spine_potential/L8951_packet_excursion_implications/_proof

***

Use x_t=T^t(m) and let E_t be the product of 1+1/(3x_j) over
odd inputs j<t. Exact positive carry gives

```text
x_t=m lambda_t(m) E_t,          x_t+1>=lambda_t(m)(m+1).
```

On any finite distinct prefix x_0,...,x_L,
[[theory/spine_potential/L13350_distinct_prefix_carry_bound/_index|the distinct-prefix carry bound of L13350]]
gives E_t^6<=6(t+1) for every t<=L. Do not presume a finite
first-repeat time.

Assume EXC(gamma). For a path n->y, lambda<=(y+1)/(n+1)
and lambda<=C(n+1)^(gamma-1). Splitting lambda into powers 1/5 and
4/5 and using u(n)<13(n+1)^(-9/8) yields

```text
u(n)^4 lambda
 <=13^4 C^(1/5)(n+1)^((gamma-1)/5-53/10)(y+1)^(4/5).
```

The source exponent is nonpositive for gamma<=55/2, proving the
first implication on taking the supremum. Sources where u vanishes
cause no exception.

Conversely, L8945 gives v(m)lambda_t(m)^(1/4)<=K(x_t) for EVERY m,
and v(m)^4>=(m+1)^(-5). Under the bound on K,

```text
lambda_t <=P(m+1)^5(x_t+1)^(4/5),
x_t <=16P^5(m+1)^30 E_t^5
     <=D0 P^5(m+1)^30(t+1)^(5/6),    D0=16*6^(5/6).
```

Here x_t+1<=2x_t and x_t=m lambda_t E_t were used before raising
to the fifth power. For M_L=max_(t<=L)x_t, distinct positive integers
give L+1<=M_L. Applying the estimate to every t<=L gives

```text
M_L <=D0 P^5(m+1)^30(L+1)^(5/6),
L+1, M_L <=D0^6 P^30(m+1)^180.
```

An infinite distinct orbit is impossible. Every later value after the
first repeat already occurs in the bounded prefix. Increasing the
constant by one converts the maximum bound to EXC's maximum-plus-one
convention. In particular no exception for 3 dividing m+1 is needed.

The precise arrows are EXC(55/2) => PACKET => EXC(180) => L529.
They do not give PACKET => EXC(55/2), EXC(180) => PACKET, or
L529 => PACKET. This is a conditional consumer, not a method barrier.
