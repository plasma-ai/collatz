---
name: theory/g0_cycles/L2003_constant_height_phase_bounds
desc: "Exact paired run sharing and the full sum coordinate bound the depth profile and each fixed reversal count."
tags: []
sources: []
id: L2003
statement: |
  Use an ordinary positive integer forcing-one source and the notation
  of L2005. At run k, v_2(l_k-sigma_k)=E_k=A_k-H. Put kappa=a/t,
  Lambda=2^a/3^t, psi_i=sum_(j<i)alpha_j-i*kappa, and
  d_k=max_i psi_i-psi_(i_k) at the run start. Define
  Omega=log2(1+2^(-H))+log2(t/3)+log2(Lambda/(Lambda-1)) and
  Omega_F=Omega-log2(F). Then E_k<d_k+H+Omega_F at every run start.
  If kappa<2, gamma_F=(kappa-1)Omega_F-(2-kappa)H>0 and
  a<gamma_F/(kappa-1)*(sum_(j=1)^r kappa^j-r)+r*(2H+Omega_F).
  These statements have no height or period cutoff.
status: proved
tier: 0
depends_on: [L2005]
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T07:51:32Z
---

# theory/g0_cycles/L2003_constant_height_phase_bounds

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2003_constant_height_phase_bounds/_proof|_proof]]: Exact run sharing, the backward sum expansion, and the cyclic maximum-profile inequalities.

***

**Dependency role.**
[[theory/g0_cycles/L2005_constant_height_normalized_return_ring/_index|L2005 supplies exact run sharing and the positive integer normalized quotient]].
The [proof](_proof.md) inserts this lower bound into the actual backward
sum, then follows the periodic profile from a global maximum.

**Standing.** Author-recorded, tier 0. The inequalities use the real sum
and ordinary integrality of the same source. They do not exclude unbounded
reversal count: the
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/controls|retained relaxed controls]]
show the limits of dropping the integer input or the profile multiplicity.

## Roadmap

The phase inequalities are complete at author standing.
[[theory/g0_cycles/L2004_constant_height_seventeen_reversal_exclusion/_index|L2004 consumes them to exclude at most seventeen reversals at height at least 35]].
The unbounded-count numerator problem remains in the
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/_index|full-source sketch]].
