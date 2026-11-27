---
name: theory/g1_tower/L3688_proportional_gap_reverse_exact_value
desc: "Strictly convex projected reverse coefficients give exact nonzero primitive bank values and decade covariance."
tags: []
sources: []
id: L3688
statement: "For odd a>=3 and eta=+/-1, let Phi, f_m and gamma_m be the finite reverse source of the proportional-gap tape. Set alpha(j)=ceil((13j^2+282j-3)/20), D(j)=alpha(j)-alpha(j-1). For p>=q>=1 and m>=p+q+2 the contact A Phi-B=O(Z^(p+q+1)), deg A<=q, deg B<=p, A(0)=1 is normal. After full primitive scaling, Q=c[A(Z)x-(A(Z)f_m-gamma_m B(Z))] has both coefficients odd and exact finite value v2(Q(rho))=alpha(m-p)+q D(m-p). Replacing (m,p) by (m+10,p+10) gives the identical evaluated rational output pair and primitive Q. No cofinal ordinary-height bound is asserted."
status: proved
tier: 0
depends_on:
- L3650
- L3663
- L3684
created: 2026-10-28T03:45:00Z
updated: 2026-10-28T03:55:13Z
---

# theory/g1_tower/L3688_proportional_gap_reverse_exact_value

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3688_proportional_gap_reverse_exact_value/_proof|_proof]]: Strictly convex projected reverse coefficients give exact nonzero primitive bank values and decade covariance. Proof and scope.

***

**Standing.** Author-recorded, tier 0. No independent verification or fixed-tape exclusion is claimed.

[[theory/g1_tower/L3688_proportional_gap_reverse_exact_value/_proof|Proof, hypotheses and limitations]].

**Dependencies.** [[theory/g1_tower/L3650_proportional_gap_normalization/_index|L3650]], [[theory/g1_tower/L3663_proportional_gap_rational_image/_index|L3663]], [[theory/g1_tower/L3684_proportional_gap_full_content_certificate/_index|L3684]]. Their roles are identified in the proof.

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|Exact finite evidence]] reconstructs the retained cases; it proves no cofinal height bound.

## Roadmap

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/reverse_pade|The remaining input is the full primitive ordinary height on the same sequence]]. Exact bank nonvanishing needs no separate root guard under the hypothesis M=rho.
