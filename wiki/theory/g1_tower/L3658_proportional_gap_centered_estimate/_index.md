---
name: theory/g1_tower/L3658_proportional_gap_centered_estimate
desc: The proved centered-grid estimates have a negative sufficient rate at every linear center.
tags: []
sources: []
id: L3658
statement: |
  Use a=3 and eta in {1,-1}. Set N(c)=c^2-11c+121/3 for c>=0.
  Put Q(c)=((1-c)^2+9(1-c)+27)/42-(1-c)^3/189 for 0<=c<=1,
  Q(c)=(10-c)^3/1134 for 1<=c<=10, and Q(c)=0 for c>=10.
  The tropical valuation minimum
  of the centered determinant D_(n,-cn+O(1)) equals
  T(c)n^3+O(n^2), where T(c)=299/240-13c/40 for c<=1/2,
  T(c)=299/240-13c/40-13(c-1/2)^3/630 for 1/2<=c<=11,
  and T(c)=-(13/20)N(c) for c>=11. This minimum bounds
  v2(D_(n,s)(rho)) below, without asserting equality.
  For alpha=log2(3), the sufficient
  margin coefficient F(c)=T(c)-(alpha/2-13/20)N(c)
  +alpha Q(c)+5alpha/27 is less than -3/2 for every c>=0.
  This is a negative lower estimate, not an upper bound on the
  actual primitive margin.
status: proved
tier: 0
depends_on: [L3650, L3656, L3657]
created: 2026-10-27T01:40:00Z
updated: 2026-10-27T01:52:51Z
---

# theory/g1_tower/L3658_proportional_gap_centered_estimate

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3658_proportional_gap_centered_estimate/_proof|_proof]]: Tropical packet optimization and an exact Bernstein certificate for the sufficient rate.

***

Use the rational centered determinants $D_{n,s}$ and bank $\rho$ of
[[theory/g1_tower/L3650_proportional_gap_normalization/_index|L3650]],
with the raw norm from
[[theory/g1_tower/L3656_proportional_gap_centered_nonvanishing/_index|L3656]]
and the proved content divisors from
[[theory/g1_tower/L3657_proportional_gap_centered_content/_index|L3657]].
The [proof](_proof.md) gives the least-packet calculation and the
rational sign certificate.

**Standing.** Author-recorded all-order estimate, tier 0.
The sign certificate exhausts a finite interval partition using exact
rational Bernstein coefficients, with a separate proof on the tail.
The
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|evidence]]
reconstructs it and the finite packet counterexample.

**Scope.** $F(c)$ is a coefficient of a lower estimate for the
normalized margin. Its negativity is not an upper bound on the
actual primitive margin, nor a theorem against the centered family.

## Roadmap

The stated estimate is proved at author standing. Additional content,
additional cancellation, and structured combinations of distinct
minors remain outside it. The fixed-tape exclusion is open.
