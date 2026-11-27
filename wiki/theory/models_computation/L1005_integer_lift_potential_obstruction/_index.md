---
name: theory/models_computation/L1005_integer_lift_potential_obstruction
title: "L1005: integer-lift potential obstruction"
desc: "Exact lift transfer and genuine fixed-probability paths exclude the stated arithmetic potentials; conductor completion spends its initial exponent."
tags: []
sources: []
id: L1005
statement: "For q=3^N and a primitive centered residue r, put E_q(r)=sum_(k in Z) 2^(tau v2(r+kq))/|r+kq|^sigma, where sigma>1 and 0<tau<sigma. This series converges and satisfies 2^(tau v2(r))|r|^(-sigma)<=E_q(r)<=C_(sigma,tau)|r|^(-(sigma-tau)). Let K_N f(r)=sum_(b>=2)(b-1)2^(-b) phi_(N-2)(r_b)f(r_b), r_b=center_(3^(N-2))(r 2^(-b)), choosing consistently either phi_N(r)=exp(-sin^2(pi r/3^N)/4) or phi_N(r)=1-sin^2(pi r/3^N)/4. Write K_N^[m]=K_N K_(N-2)...K_(N-2m+2). For every fixed m>=1, kappa in R and p!=0, W_N=e^(kappa N)E_(3^N)^p has unbounded ratios (K_N^[m]W_(N-2m))(r)/W_N(r) over N>=2m+1 and primitive r. For w>0 define P_N(r)=sum_(j=0)^floor((N-1)/2) w^j E_(3^(N-2j))(center_(3^(N-2j))(r)). If W_N is any nonempty finite sum of c_i e^(kappa_i N)P_(i,N), with fixed c_i>0 and fixed admissible sigma_i,tau_i,w_i, its uniform upper exponent is theta=max_i(kappa_i+max(0,log(w_i)/2)); an all-state inequality K_N^[m]W_(N-2m)<=e^(-delta)W_N forces delta/(2m)<=theta. Finally W_N=e^(kappa N)P_N^p with fixed p<0 has unbounded ratios when 0<w<1; when w>=1 its uniform exponent is theta=kappa+p log(w)/2 and the same inequality forces delta/(2m)<=theta. All these statements concern the specified positive phase kernel, not the truth of its global decay estimate."
status: proved
tier: 0
depends_on: [L1004]
created: 2026-10-25T00:40:01Z
updated: 2026-10-25T00:40:01Z
---

# L1005: integer-lift potential obstruction

[[theory/models_computation/_index|..]]

[[theory/models_computation/L1005_integer_lift_potential_obstruction/_proof|_proof]]: Convergent lift sums, an exact change of conductor, forced row-ratio failures and a coherent-corridor completion ceiling.

[[theory/models_computation/L1005_integer_lift_potential_obstruction/evidence/_index|evidence/]]: Finite rational lift sums, independently reindexed operators, and actual direct, reciprocal and completed-reciprocal paths.

***

**Standing: author-recorded, tier 0.** The [proof](_proof.md) keeps every
ordinary integer lift and every phase factor. It establishes the stated
obstruction, not exponential mixing, nonmixing, or Collatz convergence.

## Statement

For q=3^N and a primitive centered residue r, put E_q(r)=sum_(k in Z) 2^(tau v2(r+kq))/|r+kq|^sigma, where sigma>1 and 0<tau<sigma. This series converges and satisfies 2^(tau v2(r))|r|^(-sigma)<=E_q(r)<=C_(sigma,tau)|r|^(-(sigma-tau)). Let K_N f(r)=sum_(b>=2)(b-1)2^(-b) phi_(N-2)(r_b)f(r_b), r_b=center_(3^(N-2))(r 2^(-b)), choosing consistently either phi_N(r)=exp(-sin^2(pi r/3^N)/4) or phi_N(r)=1-sin^2(pi r/3^N)/4. Write K_N^[m]=K_N K_(N-2)...K_(N-2m+2). For every fixed m>=1, kappa in R and p!=0, W_N=e^(kappa N)E_(3^N)^p has unbounded ratios (K_N^[m]W_(N-2m))(r)/W_N(r) over N>=2m+1 and primitive r. For w>0 define P_N(r)=sum_(j=0)^floor((N-1)/2) w^j E_(3^(N-2j))(center_(3^(N-2j))(r)). If W_N is any nonempty finite sum of c_i e^(kappa_i N)P_(i,N), with fixed c_i>0 and fixed admissible sigma_i,tau_i,w_i, its uniform upper exponent is theta=max_i(kappa_i+max(0,log(w_i)/2)); an all-state inequality K_N^[m]W_(N-2m)<=e^(-delta)W_N forces delta/(2m)<=theta. Finally W_N=e^(kappa N)P_N^p with fixed p<0 has unbounded ratios when 0<w<1; when w>=1 its uniform exponent is theta=kappa+p log(w)/2 and the same inequality forces delta/(2m)<=theta. All these statements concern the specified positive phase kernel, not the truth of its global decay estimate.

Here a uniform upper exponent theta means
sup_r log W_N(r)=theta N+o(N). The scalar delta and all parameters are
fixed independently of N and r. The contracting inequality is required
at every N>=2m+1 and every primitive centered residue. A positive net
rate would require delta/(2m)>theta, so these certificates supply none.
The direct and reciprocal failures are stronger: their fixed-block row
ratios are not even uniformly bounded. They use different genuine paths,
which are never concatenated into a fictitious common-frequency path.

**Dependency roles.**
[[theory/models_computation/L1004_continuous_profile_potential_obstruction/_index|L1004's proof supplies the original-law coherent corridor]]
used for the conductor-completion ceiling. The lift estimates and
forced-return identities are derived directly here; they do not assume
that the lift sum has L1004's continuous profile.

## Roadmap

The specified obstruction is proved. Arbitrary signed combinations,
mixtures of inverse completions, and a bound on a justified reached law
are outside its scope. The
[[research/models_computation/height_preserving_phases/integer_lift_potentials|actual-prefix recurrence]]
retains the original normalization but has no proved global contraction.

## Verification

From the repository root:

    uv run --no-sync python wiki/theory/models_computation/L1005_integer_lift_potential_obstruction/evidence/main.py

The [evidence description](evidence/_index.md) states the finite exact
domains. The analytic proof, rather than any finite partial lift sum,
carries the infinite conclusions. No independent review or Lean proof
is claimed.
