---
name: theory/models_computation/pair_trace/L7500_source_cylinder_boundary_identity
desc: "Source-cylinder summation by parts retains interval, killing and cut boundaries; its far-partner limit gives an exact conductor split."
tags: []
sources: []
id: L7500
statement: |
  Use the shortcut map, original interval I_N, first-descent times tau_m,
  actual return cuts q_m, and branch advantages D_(u,H) of L7001.
  Fix t<=u<H and a source cylinder n_j=r+j*2^u whose intersection with
  I_N has indices a<=j<=b. Put epsilon_j=1_(T^u(n_j) odd)-1/2,
  s_j=1_(tau_(n_j)>u), alpha_j=1_(q_(n_j)<=u), D_j=D_(u,H)(n_j),
  taking alpha_j=0 for starts killed by t. Then epsilon_j=epsilon_a*(-1)^(j-a).
  For E_j=sum_(h=a)^j (-1)^(h-a), the cylinder sum of epsilon_j*alpha_j*s_j*D_j
  equals epsilon_a times [E_b*alpha_b*s_b*D_b
  +sum_(j=a)^(b-1) E_j*alpha_j*s_j*(D_j-D_(j+1))
  +sum_(j=a)^(b-1) E_j*alpha_j*(s_j-s_(j+1))*D_(j+1)
  +sum_(j=a)^(b-1) E_j*(alpha_j-alpha_(j+1))*s_(j+1)*D_(j+1)].
  Let o_v(m) count odd steps before time v and define sigma_m as the first
  v>=1 with 3^o_v(m)<2^v. With P0_l(o,u)
  the fair homogeneous survival probability defined in the proof and
  F0_u(m)=1_(sigma_m>u)*(P0_(H-u-1)(o_u+1,u+1)-P0_(H-u-1)(o_u,u+1)),
  one has 1_(tau_n>u)*D_(u,H)(n)=F0_u(m) whenever n=m+j*2^u>3^H.
  If R_H={m in I_N:tau_m>t,tau_m>q_m}, mu0=sum_(m in R_H)
  1_(sigma_m>q_m)*P0_(H-q_m)(o_(q_m),q_m), and C_N(H)=#{m in I_N:sigma_m>H},
  then S_N(H)-mu_A=(C_N(H)-mu0)+((S_N(H)-C_N(H))-(mu_A-mu0)),
  with S_N(H)>=C_N(H) and mu_A>=mu0>=0. These identities supply no bound
  on either signed summand.
status: proved
tier: 0
depends_on: [L7001]
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T10:18:27Z
---

# theory/models_computation/pair_trace/L7500_source_cylinder_boundary_identity

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7500_source_cylinder_boundary_identity/_proof|_proof]]: A finite alternating antiderivative exposes every selected-cylinder boundary and separates the homogeneous and additive defects.

***

The interval and all killing and selection masks belong to the original
starts. At depths exceeding the interval's information horizon, each
occupied cylinder is a singleton, so its endpoint term remains.

**Dependency role.**
[[theory/models_computation/pair_trace/L7001_adaptive_signed_supplier_equivalence/_index|L7001 supplies the actual-cut telescope]].
The proof below derives the cylinder identity and homogeneous subtraction
without a conditional fair-parity assumption.

## Verification

Author-recorded, tier 0. Read [the proof](_proof.md). The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/source_discrepancy/evidence/_index|exact finite checks]]
exercise the identity, a nonzero cut boundary, both controls, and every
selected term in the three stated test windows. They do not prove an
infinite-horizon discrepancy estimate.

## Roadmap

The stated identities are proved at author standing. Their two unresolved
arithmetic suppliers are distinguished in
[[theory/models_computation/pair_trace/L7501_split_supplier_equivalence/_index|L7501]]
and the [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/source_discrepancy/_index|source-discrepancy argument]].
