---
name: theory/g2_divergence/L10285_higher_order_endpoint_relations
title: "Higher-order endpoint relations and original-background controls"
desc: "Primitive higher-order phase relations distinguish the useful-scale ternary and quinary signs; actual older rows and mixed blocks defeat local accumulation."
tags: []
sources: []
id: L10285
statement: |
  On the normalized two-torus let F_N=sum_(t<N)s^t u^(x_t), m_N=s^N u^(x_N),
  Y_N=|F_N|^2 and
  c_lambda(y)=(1+lambda(y+1)+sqrt((1+lambda(y+1))^2-4lambda^2 y))/2.
  For lambda>0 define Xi_N(lambda)=integral[log(1+lambda|F_N+m_N|^2)
  minus log c_lambda(Y_N)]. Let eta_j be the jth moment of |F_N+m_N|^2
  minus that of |F_N+v m_N|^2 with an additional independent Haar phase v.
  For four integer states
  x_j=A(a/2)^j+B, j=0,1,2,3, with odd integer a>=1 and real A!=0,
  the primitive count/time/space relation is d=(-a,2a+2,-a-4,2).
  Its order k=2a+4 is the first nonzero endpoint-moment difference,
  eta_k=2(k!)^2/[a!(2a+2)!(a+4)!2!], and eta_j=0 for j<k.
  At lambda=2^(-4k-8), Xi_3(lambda)<0. At lambda=1 the actual four-row
  polynomial reduces by Haar-preserving shear/covering to
  u^2+s+s^2+s^3 u^a. Its corrections satisfy Xi_3<-1/6500 for a=1,
  Xi_3<-1/320000 for a=3, and Xi_3>1/20000000 for a=5.
  These four-row examples have no nontrivial same-lag pair coincidence.
  For a positive ternary OOE block starting at n=8m+3, integer m>=0,
  the primitive relation is (-15m-7,28m+13,-11m-5,-2m-1), of odd order
  28m+13. Its first endpoint correction is positive at sufficiently small
  lambda; for n=3 it is >1/2000000000 at lambda=1.
  On the original ternary source72, Xi_8(1)>1/2000 although the last
  four rows 7,11,17,26 have the negative isolated ternary correction.
  Its endpoint moment differences are eta_2=0, eta_3=36; cut9 is full pd
  of depth1, but this prefix fails the strict-count filter.
  On source27, D_2(2)=D_2(56)=-15, with final predecessor pair122,92
  both even, so a coincidence may first appear on a diagonal step.
  The numerical inequalities have the explicit analytic and binary64
  certificates in the proof. None is a permanent logarithmic supplier.
status: proved
tier: 0
depends_on: [L4848, L4849]
created: 2026-10-28T06:54:34Z
updated: 2026-10-28T07:07:30Z
---

# Higher-order endpoint relations and original-background controls

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10285_higher_order_endpoint_relations/_proof|_proof]]: Exact relation lattices, original-source background and pair-transport controls, and certified Haar signs.

***

**Standing.** Author-recorded proof, tier 0. There is no independent
examination or formal verification. Numerical signs have an analytic
quadrature bound, rational phase/logarithm enclosures and an explicit
binary64 arithmetic allowance.

[[theory/g2_divergence/L4848_endpoint_phase_curvature_corrector/_index|L4848 supplies the actual endpoint factorization used to define the correction]].
The higher-order relation is present before any pair coincidence; this does
not remove the necessary global collision price.
[[theory/g2_divergence/L4823_lag_collision_price_and_finite_lifts/_index|L4823 still requires a large collision count if logarithmic mass is bounded]].
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/audits|The control analysis distinguishes isolated signs from payment with the original background]].

## How to verify

Read [_proof.md](_proof.md), then run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/evidence/main.py
```

The relation lattices and all-order first-relation statements are proved
algebraically. The executable recomputes the fixed relations, original
orbits and every numerical sign with its error bound.

## Roadmap

The stated finite controls are proved at author standing.
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/construction|The same-source cumulative estimate remains open]].
