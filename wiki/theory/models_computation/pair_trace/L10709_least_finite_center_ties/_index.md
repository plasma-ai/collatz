---
name: theory/models_computation/pair_trace/L10709_least_finite_center_ties
desc: "Conditional least-center reduction to finitely many divergent ties, all outside every finite endpoint-window bank."
tags: []
sources: []
id: L10709
statement: |
  Assume L6000 and existence of a divergent positive integer shortcut orbit.
  Write x_n(j)=T^n(j), lambda_n(j)=3^o_n(j)/2^n and theta_n(j)=x_n(j)/lambda_n(j).
  The finite limiting centers Z(j)=lim theta_n(j) have an attained minimum Z_*,
  with a finite nonempty tie set T_*. Every j in T_* is 3 or 7 modulo 12,
  and lambda_k(j)>1 for every k>0. If T^r(q)=x_k(j) for positive q,
  then lambda_r(q)<=lambda_k(j). Among canonical sources s=2 modulo 3,
  the least finite center is z_*=(3/2)Z_* and its tie set is S_*=T(T_*).
  Let M_n(z) be all positive canonical s with theta_n(s)<=z and put
  A_n(z)=sum_(s in M_n(z)) lambda_n(s)^(1/4). The mask M_n(z_*) is eventually exactly S_*;
  every smaller fixed cut is eventually empty. Each surviving tie has
  lambda_n tending to infinity and slack e_n=lambda_n z_*-x_n
  equal to sup_K phi_K(x_n), strictly greater than every finite phi_K(x_n),
  where phi_K is the endpoint window of L10707.
  There are infinitely many even-odd-odd inputs on each tie, with e_n>10/9
  at their starting times. Eventually the full fixed-cut current has no exit
  term and is d(O_n-E_n)=A_(n+1)-kappa A_n at z_*, where O_n,E_n are its
  odd/even masses, kappa=((3/2)^(1/4)+2^(-1/4))/2 and
  d=((3/2)^(1/4)-2^(-1/4))/2. This is a finite-tie reduction,
  not a singleton assertion or an exclusion of all history-dependent correctors.
status: proved
tier: 0
depends_on: [L6000, L10706, L10707]
created: 2026-10-29T01:50:00Z
updated: 2026-10-29T02:04:07Z
---

# theory/models_computation/pair_trace/L10709_least_finite_center_ties

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10709_least_finite_center_ties/_proof|_proof]]: Minimality of the finite real center gives congruences, backward maximality and an exact finite critical mask.

***

[The proof](_proof.md) preserves the complete finite tie population and the
full current. All conclusions are conditional on a divergent ordinary integer
source; no such source is constructed or inferred from finite experiments.

## Standing and verification

Author-recorded, tier 0. There is no independent review or Lean warrant.
The premise [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000]]
is used at its retained standing. No numerical sample certifies the existence
or structure of the hypothetical least center.

## Roadmap

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/_index|The fixed-cut argument]]
still needs a signed estimate on these ties. Relations between different ties,
their full histories and nonzero finite-window values remain available data.
The reduction alone does not rule out any such estimate.
