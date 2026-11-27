---
name: theory/g2_divergence/L4813_collision_transport_lifetime/_proof
desc: "Author proof of L4813: Positive integer branch algebra bounds the lifetime of a transported nonzero lag collision; its normalized displacement gain does not imply Gram-norm contraction."
tags: []
sources: []
created: 2026-10-27T14:18:00Z
updated: 2026-10-27T14:29:14Z
---

# theory/g2_divergence/L4813_collision_transport_lifetime/_proof

***

Put D_delta(x)=T(x+delta)-T(x). If delta is even, both endpoints
have the same parity and D_delta(x)=a^(x mod 2)*delta/2. Since delta
is nonzero and a>1, equality at x,y is equivalent to their parities
being equal.

If delta is odd, direct expansion gives

```text
2D_delta(x) = (a-1)x+a delta+c       when x is even,
            -(a-1)x+delta-c        when x is odd.
```

Within one parity this is injective. Equality across parities would
require x+y+delta=-2c/(a-1). Positivity of the four states gives
x+y+delta>=2, whereas the right side is at most 1. It is impossible.

While a collision persists the two starts remain distinct: they
have the same parity and T is injective on either parity class.
Their common difference after j successful shifts is
a^(o_j)*delta/2^j. Its valuation falls by one at each shift, and at
odd difference the next shift fails. Thus at most v2(abs(delta))
successful shifts, or v2(abs(delta))+1 consecutive equalities, are
possible. Zero differences and repeated starting states are excluded;
periodic histories remain allowed.

On replacing Q by 2Q, the normalized displacement ratio is a^e/4.
The odd ratios are 3/4 for a=3 and 5/4 for a=5. This statement is
about the displacement, not an operator or logarithmic norm.

For the counterexample, on source 27 the states at times 6,14,66,74
are 107,103,5,1. Their lag-eight difference is -4 at both starts.
The successors are 161,155,8,2, with common difference -6.
Starts 6,7,66,67 are full pd of depth at most 2; the exact periodic
completion in the shared evidence certifies the infinite condition.
Both frequencies belong to S_(80,3) of
[[theory/g2_divergence/L4807_positive_mixed_filter_budget/_index|L4807's support]].
Every torus monomial chi has modulus one. Time orthogonality gives
||F_80||^2=80, hence ||chi||^2+(1/64)||F_80 chi||^2=9/4 for both
columns. A strict inherited-column Gram contraction is therefore false.

More generally, a nonsingular column rescaling R changes Schur data
to R* Sigma R and R* z, leaving z* Sigma^(-1)z invariant. A smaller
displacement weight alone cannot create an invariant Schur gain.
This obstruction does not refute a signed multi-window bound on one
original source. The local algebra also holds for the signed and
quinary controls, so it supplies no ternary mass theorem by itself.
