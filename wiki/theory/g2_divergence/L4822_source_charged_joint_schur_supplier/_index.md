---
name: theory/g2_divergence/L4822_source_charged_joint_schur_supplier
title: "An open source-charged joint Schur supplier"
desc: "The source-dependent missing estimate asks the full mixed Schur credit to pay the constant-bank scale sum up to a permanent finite allowance."
tags: []
sources: []
id: L4822
statement: |
  For every positive integer n whose shortcut 3x+1 history is H2(V)
  for some finite V, there are increasing unbounded cuts N_j>=1 and
  C(n,V)<infinity with the following property. Form the original
  retained banks, close them under earlier scales as in L4820, and
  evaluate the full successor Q_(N_j)=s L F_(N_j) in those same spaces.
  At each scale lambda=4^(-r), use a basis 1,phi_1,... with all phi_i
  mean zero, and let G=(c,b*; b,H) be the full weighted Gram matrix,
  c=1+lambda N_j, t=b*H^(-1)b, and gamma_(j,r)=t/[c(c-t)].
  For the constant-only space take t=gamma=0. Put g_(j,r)=N_j/(N_j+4^r),
  L_j=ceil(log_4 N_j), and J_j=L_j+ceil(log_4(L_j+1))+2.
  Then sum_(r<J_j)gamma_(j,r)>=sum_(r<J_j)g_(j,r)-C(n,V).
  The single original source, all exact successor equations, all
  whole-future shallow restrictions and all earlier column coefficients
  are kept throughout the sequence of cuts.
status: open
depends_on: [L4820, L4405]
created: 2026-10-27T17:05:33Z
updated: 2026-10-27T17:05:33Z
---

# An open source-charged joint Schur supplier

[[theory/g2_divergence/_index|..]]

***

**Standing.** Open. No verification tier is claimed.

Here T(x)=x/2 on even x and (3x+1)/2 on odd x. Write
d_t=v2(T^t(n)+1). A full pd time k satisfies
d_(k+h)<=d_k+floor(2h/3) for every h>=0. H2(V) means that cofinally
many such times have d_k<=V.

The block formula uses the full original nonorthogonal Gram form. It is invariant under a change of mean-zero basis. Block inversion gives

    gamma_(j,r)=g_(j,r)-w_(j,r)>=0.

This nonnegative optimization credit is different from the signed source-phase correction C_N=W_N-M_N. No sign is assigned to that older correction or to the separate parity cross terms.

[[theory/g2_divergence/L4820_positive_scale_dissipation_budget/_index|L4820 supplies the prescribed spaces and the finite first-moment criterion]]. The displayed estimate is exactly a uniform bound on the total successor cost, equivalently on the paid first moment T_(N_j). It would bound M_(N_j). The retained [[theory/g2_divergence/L4405_orbit_hardy_interpolation_criterion/_index|L4405 consumer then forces boundedness using L4404]], at their author standing with focused refutation-failed, ungraded examination. Conversely L4820's bounded-history trial proves this supplier on every bounded H2 history.

Relative to those retained consumers, this is equivalent to L528 on the actual H2 class, not a strictly weaker keystone. [[theory/g2_divergence/L4821_persistent_source_mass_lower_bound/_index|L4821 shows why the allowance must depend permanently on the original source]]. No ternary arithmetic estimate of the joint credit has been proved. The three-quarter height factor certifies a fine spatial grid but does not bound these values.

## Roadmap

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/_index|The same-source budget sketch]] identifies the remaining arithmetic estimate needed for L528.
