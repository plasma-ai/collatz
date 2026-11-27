---
name: theory/models_computation/pair_trace/L1404_joint_valuation_reset
desc: "A joint 2-adic and 3-adic correction pays common-odd steps and discount increases, but no time-only scalar schedule pays its even resets."
tags: []
sources: []
id: L1404
statement: |
  For the shortcut 3x+1 map, define Q,L,B_theta,Xi_theta and
  P_(theta,beta)=Q+beta*(max(Xi_theta,0))^2 as below. For any
  prescribed sequences theta_t in (0,1) and finite beta_t>=0, there
  is no finite constant C with P_(theta_(t+1),beta_(t+1))(Omega_(t+1))
  -P_(theta_t,beta_t)(Omega_t)<=C for every positive adjacent start
  and every t>=0. Each potential is finite and at least d^2/2.
  At fixed beta, increasing theta at a fixed configuration never
  increases P; every common-odd transition also has nonpositive full
  drift when theta is nondecreasing and beta is nonincreasing.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T19:10:00Z
updated: 2026-10-24T21:07:24Z
---

# theory/models_computation/pair_trace/L1404_joint_valuation_reset

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L1404_joint_valuation_reset/_proof|_proof]]: Monotone discounted reset prediction supplies exact partial payments; powers of three force an unpaid quadratic jump.

[[theory/models_computation/pair_trace/L1404_joint_valuation_reset/evidence/_index|evidence/]]: Exact finite parameter and valuation-reset certificates for L1404.

[[theory/models_computation/pair_trace/L1404_joint_valuation_reset/return_tests|return_tests]]: Complete discount payment on delayed poles and an expanding return, and the separate failure of late reset payment.

***

## Definitions

At time t from an ordinary positive adjacent start (n,n+1), put
Omega=(X,Y,d)=(T^t(n),T^t(n+1),A_t(n)-A_t(n+1)), where A counts odd
entries and T is the shortcut 3x+1 map. All logs are natural. Define

~~~text
a(x)=v_2(x+1), b_3(x)=v_3(x+1), q(x)=x mod 2,
b_reset(x)=0 if x is odd, a(x/2) if x is even,
L=log((X+1)(Y+1)), r=a(X)-a(Y), Q=(d+r)^2+r^2,
F_theta(x)=sum_(j>=0) theta^j a(T^j x), kappa=log 2,
B_theta(x)=(1-theta)F_theta(x)+theta/(1-theta),
Xi_theta=L-kappa[B_theta(X)+B_theta(Y)]
             -log(3)[b_3(X)+b_3(Y)],
P_(theta,beta)=Q+beta*(Xi_theta_+)^2, u_+=max(u,0).
~~~

The sequences in the theorem depend on absolute time only, never on the
starting integer, current endpoints, discrepancy or valuations.

## Standing and significance

Author-recorded proof, tier 0. [The proof](_proof.md) gives the exact
parameter-change term and an explicit even-reset counterexample; it also
excludes scalar time schedules. [The return tests](return_tests.md)
show what the successful partial payment does and does not cover.
[Executable evidence](evidence/_index.md) checks the finite cycle sums,
congruences and reset witnesses, not the limiting proof independently.

The unbounded 3-adic coordinate pays the whole common-odd segment that
defeats the nonlinear moving-profile correction in
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/endpoint_payments|the endpoint-payment attempt]].
Its loss on a common-even step leaves an unpaid quadratic height budget.
This failure does not exclude state-dependent coefficients, future
3-adic prediction, or original-annulus amortization, and proves no
failure of the target conjecture.

## Roadmap

The stated family is excluded. The replacement of b_3 by a fixed
discounted predictor has its reset limits and constant-coefficient
obstruction in
[[theory/models_computation/pair_trace/L1405_future_valuation_obstruction/_index|L1405]].
Adaptive discounts or endpoint-dependent coefficients must retain the
full parameter interface and pay both binary and ternary resets; no
global supplier of that form is held.
