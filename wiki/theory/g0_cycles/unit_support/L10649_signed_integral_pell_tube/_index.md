---
name: theory/g0_cycles/unit_support/L10649_signed_integral_pell_tube
desc: |
  With the integer divisibility guards, sharp signed approximation inequalities are equivalent to the two original Pell defects being one.
tags: []
sources: []
id: L10649
statement: |
  Let g>=2,c>=2 be integers, and r,s positive odd integers. Set
  C=3g^s+1,D=cg^r-1,Gs=g^((s-1)/2),Gr=g^((r-1)/2),
  alpha=sqrt(3g^s/C),beta=sqrt(cg^r/D),
  delta1=Gs^2/C,delta2=Gr^2/D,kappa1=delta1/(2alpha),
  kappa2=delta2/(1+beta). For positive integers t,R,S with Gs|t and Gr|t,
  put u=Gs R,v=Gr S. Then CR^2-3g t^2=1 and cg t^2-DS^2=1
  if and only if 0<u-alpha t<kappa1/t and
  0<beta t-v<=kappa2/t. Full indices and cyclic matching are additional
  conditions, not conclusions of this equivalence.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T20:35:48Z
---

# theory/g0_cycles/unit_support/L10649_signed_integral_pell_tube

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L10649_signed_integral_pell_tube/_proof|_proof]]: With the integer divisibility guards, sharp signed approximation inequalities are equivalent to the two original Pell defects being one.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) states
all hypotheses. No independent examination or whole-cycle exclusion is claimed.
The finite witnesses and computational reductions are rebuilt by [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_constraints/evidence/_index|the exact junction evidence]].

## Roadmap

The [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_constraints/integral_lattice|dual-lattice formulation]] can now
retain exact signed defects instead of a coarse necessary tube. It still
needs an all-parameter exclusion using the full source guards.
