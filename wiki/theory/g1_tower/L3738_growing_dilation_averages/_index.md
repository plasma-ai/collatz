---
name: theory/g1_tower/L3738_growing_dilation_averages
title: Growing dilation averages with paid full-energy overhead
desc: Uniform averages over consecutive integer dilation scales give normalized complete corrections, explicit fixed-cut excess bounds, and an exact cumulative mass decomposition; binary savings have no uniform coercivity.
tags: []
sources: []
id: L3738
statement: |
  Let N>=1 and F_N=sum_(t<N)s^t u^x_t be a finite positive integer graph,
  W_(N,d)=1+|F_N(s,u^d)|^2 and M_N=integral log W_(N,1).
  For odd a>=3 and K>=1, set d_j=2^(K-j)a^j and
  P_K f=(K+1)^(-1)sum_(j=0)^K f(s,u^d_j). The geometric mean
  (product_(j=0)^K A_(N,d_j))^(1/(K+1)), divided by A_(N,2^K),
  followed by its normalized time-only outer correction, has zero
  integrated logarithmic normalization and full energy
  e_K=exp(integral_s log integral_u exp(P_K log W_(N,1))).
  At each fixed cut e_K tends to exp(M_N). If Delta=max x_t-min x_t>0,
  an integer m>=1, U=N^2+1, J=8m(N+1)(N^2+2), R=J Delta,
  B=bitlength(U), b=bitlength(R), and
  K=64m^2(N+1)^2(1+2b)(B+1)^2, then
  exp(M_N)<=e_K<=exp(M_N+1/(32m^2)). For Delta=0 the time-only
  correction already attains exp(M_N). The corresponding complete-return
  iteration has log e_i=M_(N_i)+chi_i, chi_i>=0, with centered log
  weights propagated by the explicit dilation averages. Binary averaging,
  time correction and time-only restart have no uniform positive saving
  fraction of the excess above exp(M_M), even on one ordinary complete
  return. Increasing the width repairs that declared counterexample.
  These are parameter-Hardy constructions, not a cofinal H1 mass bound.
status: proved
tier: 0
depends_on: [L3737]
created: 2026-10-28T04:00:27Z
updated: 2026-10-28T04:00:27Z
---

# Growing dilation averages with paid full-energy overhead

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3738_growing_dilation_averages/_proof|_proof]]: Complete geometric products preserve normalization, Fourier correlations pay their finite-cut overhead, and a long frequency chain defeats uniform binary coercivity without refuting a source-dependent H1 estimate.

[[theory/g1_tower/L3738_growing_dilation_averages/evidence/_index|evidence/]]: Exact rational Fourier convolutions check the correlation identity, long-chain counterexample and growing-width repair, while integer bounds verify the explicit paid tail on actual graph prefixes.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the
construction, exact correlation identity, explicit Fourier tail and width
bound, cumulative decomposition, and a fixed-source counterexample to
uniform binary coercivity. The [evidence](evidence/_index.md) checks finite
Fourier convolutions and the exact width inequalities. Numerical source
experiments are separately labeled diagnostics.

**Dependency roles.**
[[theory/g1_tower/L3737_relative_return_transport/_index|L3737 supplies the canonical time factors, Jensen lower bound and paid time normalization]]
used here for complete forced weights. The product over growing scales
and the quantitative overhead bound are established below.

**Scope.** All factors use the same original finite source. Spatial
scales may grow, but Haar invariance bounds the original M_N. No
changing-source rationality premise is used. The constructions need
only odd a and positive graph states; they do not contain a
ternary-specific estimate for the remaining signed source mass.

## Roadmap

The fixed-cut construction cost and stated coercivity counterexample are
closed. The
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/dilation_transport|cumulative same-source H1 estimate]]
still requires a bound on the signed full-return mass increments.
Fixed-cut optimality, even with an explicit width, does not give it.
