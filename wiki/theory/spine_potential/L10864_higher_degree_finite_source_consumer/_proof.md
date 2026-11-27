---
name: theory/spine_potential/L10864_higher_degree_finite_source_consumer/_proof
desc: "Author argument for L10864 at its stated scope."
tags: []
sources: []
created: 2026-10-29T04:27:30Z
updated: 2026-10-29T04:27:30Z
---

# theory/spine_potential/L10864_higher_degree_finite_source_consumer/_proof

***

The finite identity used in [[theory/spine_potential/L10854_polynomial_age_head_reduction/_index|L10854]] applies to any nonnegative sequence V
and the displayed theta. In full it is

```text
sum_(g<N)[theta_g-(4/5)theta_(g+2)]V_g
 =V_0+theta_1V_1-theta_NV_N-theta_(N+1)V_(N+1)
  +sum_(g<N)theta_(g+2)(V_(g+2)-(4/5)V_g).
```

Let rho=((G+2)/G)^p and kappa=1-(4/5)rho>0. Keeping both outgoing
boundaries until dropping their nonpositive contribution gives

```text
kappa sum_(g<N)theta_g V_(H,g)
 <=W_H+theta_1 V_(H,1)+rho sum_(g<N)theta_g D_(H,g).
```

[[theory/spine_potential/L10854_polynomial_age_head_reduction/_index|L10854]] supplies V_(H,1)<=C W_H2^(H/4). [[theory/spine_potential/L10851_head_moment_decoupling/_index|L10851]] supplies
w(z)>=2^(-7(H+1)/4) and W_H<=8*2^(-3H/4).
The endpoint-floor and carry estimate in [[theory/spine_potential/L10859_finite_source_horizon_consumer/_index|L10859]] is unchanged by the age
weight: if H>=4096 and gamma(z)>=N_H, then
lambda_tau_g(z)^r>1/4 for g<N_H. Therefore this one original forces

```text
sum_(g<N_H)theta_g V_(H,g)/W_H
 >=c_(p,G)2^((5(p+1)/8-1)H),
```

using sum_(g<N)(1+g/G)^p>=(N-1)^(p+1)/((p+1)G^p).
The hypothesis and the upper energy bound contradict this for large H
in S, since 1/4<5(p+1)/8-1. All prices and half thresholds are those
of the original z; the positive part is after the complete band sum.

To deduce nondivergence from infinitely many bands, suppose a positive
orbit is nonperiodic. Its values are distinct and tend to infinity.
It has infinitely many forward minima. If m<m' are consecutive such
values, then m'<=T(m)<2m for m>1. Thus the increasing forward minima
meet every sufficiently large dyadic band. Each such minimum z has
gamma(z)=infinity, a contradiction on a sufficiently large H in S.

When the estimate holds on all large bands, repeated actual half-descents
bring every starting value to a fixed finite core. A cycle cannot have
minimum outside that core. There are consequently finitely many cycles;
no enumeration of the unknown core is needed.

**Verification record.** Complete conditional author argument, tier 0,
consuming the stated author bounds in [[theory/spine_potential/L10851_head_moment_decoupling/_index|L10851]], [[theory/spine_potential/L10854_polynomial_age_head_reduction/_index|L10854]] and [[theory/spine_potential/L10859_finite_source_horizon_consumer/_index|L10859]]. No
uniform supplier or strict weakening of [[theory/spine_potential/L529_no_divergent_orbit/_index|L529]] is proved.
