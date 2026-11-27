---
name: theory/g1_tower/L3924_uniform_completion_comparison/_proof
desc: The unshifted odd-input product gives an all-length coefficient bound and the shifted completion comparison.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g1_tower/L3924_uniform_completion_comparison/_proof

***

For each odd input x, T(x)=(3/2)x(1+1/(3x)); for an even
input T(x)=x/2. Multiplication gives the exact identity

```text
P*v = u*product_(i<L, x_i odd)(1+1/(3x_i)).
```

Every factor is at least one. By log(1+z)<=z and the finite
distinct-segment reciprocal estimate of
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000]], the product is at most
exp((K/3)*M^(-1/40))=C_M. This proves both inequalities without
a path-length or maximum-height parameter.

On a divergent positive orbit the points are distinct. L6000 bounds
the increasing reciprocal sums uniformly, so the infinite product
converges to a positive finite Q. Write A_t=3^s_t/2^t. The identity
y_t/A_t=u*Q_t and y_t tending to infinity imply A_t tending to
infinity. Consequently (y_t+1)/A_t has the same limit uQ and
Phi(u)<=C_M*u. In shifted coordinate Y=x+1 an odd step scales
Y by 3/2, while an even step maps it to (Y+1)/2. Therefore

```text
(y_t+1)/A_t
  = (u+1)*product_(i<t, x_i even)(1+1/(x_i+1)) >= u+1.
```

Taking limits proves the lower bound.

If m is the least positive member of a divergent common-future
component, every source and every orbit value in the component is
at least m. A donor u with Phi(u)<Phi(m) must satisfy
u+1<Phi(m)<=C_m*m. Under numerical minimality its possible values
are therefore in the finite interval [m,C_m*m), of width
O(m^(39/40)) as m tends to infinity. This is only a pool bound;
it does not show that any such donor exists.

The full common-future phase relation remains
Phi(u)=lambda*Phi(n). A bounded-factor comparison does not make
these orders equal. A blanket comparison for every proper
prefix-reading height would be false, for example for (u+1)^2.
Only Phi and the exact inverse coefficient are bounded here.
