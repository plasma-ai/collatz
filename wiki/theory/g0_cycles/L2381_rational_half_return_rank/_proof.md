---
name: theory/g0_cycles/L2381_rational_half_return_rank/_proof
desc: "A rational-function intertwiner of the formal quadratic half return cannot shorten the odd period. Argument and exact scope."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2381_rational_half_return_rank/_proof

***

Translate the fixed point of F to the origin. Since mu!=1, subtract the
fixed point nu/(1-mu) from P as well. The resulting nonzero rational
function R satisfies

```text
R(Lambda*u,-Lambda*v)=mu*R(u,v).
```

Squaring gives R(q*u,q*v)=mu^2*R(u,v), where q=Lambda^2=3^K/2^A is a
positive rational different from 1. Regard R(u,tu) as a rational function
of u over E(t). A nonzero finite zero or pole would have the infinite orbit
q^Z times that zero or pole, contradicting finiteness of the divisor.
Thus R(u,tu)=c(t)*u^n for an integer n, and mu^2=q^n. Prime valuations give
2k=nK and 2a=nA. Since at least one of K,A is odd, n=2l. Since k>0, l>0.
This proves the stated rank constraint.

The proof needs neither positivity nor ordinary integrality; this explains
why it also holds for the natural sign and multiplier controls. Replacing
three by five gives the identical multiplier-five statement. It supplies no
ordinary-source obstruction by itself.
