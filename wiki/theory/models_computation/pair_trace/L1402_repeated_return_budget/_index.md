---
name: theory/models_computation/pair_trace/L1402_repeated_return_budget
desc: "Repeated rational adjacent returns exclude a common quadratic height budget, including signed state-dependent quadratic discounted reservoirs."
tags: []
sources: []
id: L1402
statement: |
  For the shortcut 3x+1 map and the configurations and two positive
  integer families defined below, no finite stationary potential V and
  constants c>0, C_0,C_1>=0 satisfy V_t>=c*d_t^2-C_0 and
  V_(t+1)-V_t<=C_1 for every positive adjacent start and every t>=0,
  while a single real beta satisfies V=beta*L^2+o(K^2) at the initial
  configurations of n=2^K-18 and at both specified endpoints of the
  repeated-return family n=(2^K*b_K-2124746)/117733. In particular,
  this excludes the signed state-dependent quadratic reservoir families
  stated below, with their stated discount ranges.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T19:10:00Z
updated: 2026-10-24T21:07:24Z
---

# theory/models_computation/pair_trace/L1402_repeated_return_budget

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L1402_repeated_return_budget/_proof|_proof]]: Unequal-frequency shadows force positive height cost, whereas repeated expanding adjacent returns force the same cost to be nonpositive.

[[theory/models_computation/pair_trace/L1402_repeated_return_budget/evidence/_index|evidence/]]: Exact finite rational-return and mixed-cycle certificates for L1402.

[[theory/models_computation/pair_trace/L1402_repeated_return_budget/reservoir_bounds|reservoir_bounds]]: Finite step and run discounts, logarithmic exponential reservoirs, and their bounded tails on the repeated rational-return witnesses.

***

## Statement and conventions

Let T(x)=x/2 for even x and (3x+1)/2 for odd x. At time t from a positive
integer adjacent start (n,n+1), write X=T^t(n), Y=T^t(n+1),
d=A_t(n)-A_t(n+1), and L=log((X+1)(Y+1)). Here A counts odd entries,
and log is natural. The state is Omega=(X,Y,d). Set

~~~text
a(x)=v_2(x+1), Q=(d+a(X)-a(Y))^2+(a(X)-a(Y))^2,
s=(d,I), I=X-3^d Y if d>=0, and I=3^(-d)X-Y if d<0.
~~~

All adjacent configurations with d=0 have s=s_0=(0,-1). For each
sufficiently large K, let b_K be the unique member of {1,...,117733}
such that 2^K b_K=2124746 modulo 117733. The two endpoints specified in
the statement are times 0 and 22 floor(K/88) of this positive start:

~~~text
n_K=(2^K b_K-2124746)/117733.
~~~

The little-o assertions concern these three configurations as K tends to
infinity. The same beta must work at all three; no uniformity over any
other starts is assumed.

The following stationary families satisfy that common-beta hypothesis:

1. For any fixed 0<theta<1, put F(x)=sum theta^j a(T^j x) and
   W(x)=sum theta^j a(T^j x)^2, Z=(L,F(X),F(Y)). The family is
   V=Q+Z^T M(s)Z+h(s).Z+G(s)+rho_X(s)W(X)+rho_Y(s)W(Y).
   Every coefficient is finite real; M is symmetric, and no sign
   restriction is imposed on either rho or on M.
2. The same family with F,W replaced by the odd-run reservoirs defined
   in [the reservoir bounds](reservoir_bounds.md), for
   0<theta<(log_2 3)^(-2).
3. Set S(x)=sum 8^(-j) 2^(a(T^j x)), U(x)=log S(x),
   Z=(L,U(X),U(Y)), and Q_U=(d+U(X)-U(Y))^2+(U(X)-U(Y))^2.
   The family is V=Q_U+Z^T M(s)Z+h(s).Z+G(s), with arbitrary finite
   real coefficients.

In all three cases beta=M_00(s_0). The series are finite without assuming
positive convergence. The proof checks their tails at the repeated returns;
boundedness at fixed positive anchors alone would not suffice.

## Standing and significance

Author-recorded proof, tier 0. [The proof](_proof.md) uses two explicit
positive integer families. [The reservoir bounds](reservoir_bounds.md)
establish the corollaries. [Executable evidence](evidence/_index.md)
checks the finite rational cycles and positive lifts; it does not independently
verify asymptotic estimates. No imported analytic theorem is used.

This excludes proposed pointwise suppliers for the
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/_index|fixed-annulus signed-reset argument]].
It extends the named quadratic families excluded by
[[theory/models_computation/pair_trace/L1401_discounted_potential_obstruction/_index|L1401]]
to arbitrary signed state-dependent second-moment coefficients. The proof
here recomputes the return, so L1401 is contextual rather than a premise.

A leading term L^2 f(F(X),F(Y)) with dependence on the unscaled bounded
reservoir values may have different limiting coefficients on the two
families. Such functions, general endpoint dependence, time-dependent
coefficients, and original-annulus averaging are not excluded. These
changing-start witnesses do not refute any estimate on one fixed annulus.
The additional prefixed-shadow construction in
[[theory/models_computation/pair_trace/L1406_prefix_coefficient_obstruction/_index|L1406]]
excludes continuous fixed-discount reservoir coefficients under its stated
remainder and congruence hypotheses. It does not turn the common-beta
theorem here into an obstruction to arbitrary endpoint functions.

## Roadmap

The stated exclusion and its three corollaries have author proofs. The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/endpoint_payments|remaining arithmetic constructions]]
must supply a finite coercive budget and transition payments outside the
common-beta hypothesis; no such supplier is asserted here.
