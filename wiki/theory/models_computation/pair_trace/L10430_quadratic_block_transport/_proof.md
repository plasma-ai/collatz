---
name: theory/models_computation/pair_trace/L10430_quadratic_block_transport/_proof
desc: "Actual four-suffix propagation gives an exact signed quadratic forcing and a summable fair error."
tags: []
sources: []
created: 2026-10-28T15:30:00Z
updated: 2026-10-28T15:30:00Z
---

# theory/models_computation/pair_trace/L10430_quadratic_block_transport/_proof

***

The biased child law is mu_(n+2)=J_p^2 mu_n. Expanding its square
gives exactly the fair packet energy plus Gamma; the V^2 term is
retained. For a positive state measure, J shifts one of the two
ideal phase children t/2,(t+1)/2 right by exactly 1/(6q). Thus its
CDF is bounded above by that of the ideal fair split Bcal. This split
preserves stochastic order. Applying twice gives
F_(J^2 mu)<=F_(Bcal^2 mu). Below 1/4 the latter is F_mu(4t)/4.
Substitution u=4t preserves the critical square integral there.
Above 1/4 the CDF is at most one, and integral_(1/4)^1 t^(-3)dt=15/2.
This proves the recurrence with the actual carry still inside Gamma.

Every missing source in D_old is at least 3*2^n, hence every pair
involving it has max(theta_m,theta_l)>=3*2^n. The complete mass is
sum_{M_(n+2)}w=(2*kappa)^(n+2). Bounding all such pairs, including
cross terms, by the square of that mass proves the displayed bound.
The analogous one-step bound is (4/9)kappa^(2n+2).

Summable old-pair error bounds D. The alternative forcing inequality
gives E_(n+2)<=[1+a/(n+1)]E_n+summable nonnegative error.
On either parity subsequence the products are O(n^(a/2)), so
E_n=O(n^(a/2)). Since a/2<2/9, L10429 and L10427 exclude an unbounded
fixed source. Every positive start reaches the canonical class at the
output of its first odd step; this is a fixed integer for that orbit.

Here are the exact rows used for source cuts. Set a_i=kappa^n mu_n(i),
E_n(i)=a_i sum_j a_j P(t_i,t_j). For each actual two-letter suffix v,
let alpha_iv=kappa^(n+2)mu_n(i)c^o(v)/(1+c)^2 and
beta_iv=kappa^(n+2)mu_n(i)/4 at the same actual child phase t_iv.
For any child mass vector z set U_z(t)=sum_(j,w)z_jw P(t,t_jw).
Define

    Gamma_n(i)=sum_v[alpha_iv U_alpha(t_iv)-beta_iv U_beta(t_iv)],
    R_n(i)=Gamma_n(i)-(1-kappa^4)E_n(i).

Summing all rows gives Gamma_n-(1-kappa^4)E_n exactly. Each prefix's
total alpha mass equals its total beta mass; this cancels the terminal
subtraction in Gamma, but not in E. All second-copy companion sources
remain in both U functions. These formulas do not imply a rowwise sign.

## Verification

Author-recorded; no independent verification. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/evidence/_index|The exact evidence record]] gives the checked clauses and finite domains. Computation does not prove the universal supplier.
