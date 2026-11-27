---
name: theory/g2_divergence/L4699_relative_source_deposit_budget
title: Primitive source centers and a relative-deposit product budget
desc: Primitive source-center ratios equal completed deposits, while a summable relative-cost envelope supplies a nonnegative budget without a geometric record-rate hypothesis.
tags: []
sources: []
id: L4699
statement: |
  Let y_t be the actual positive shortcut orbit of a positive integer m, P_y(t)=3^ell(t)/2^t and L_y(t)=(y_t+1)/P_y(t). At any increasing cofinal integer cuts t_j, set Y_j=y_(t_j)+1, G_j=P_y(t_(j+1))/P_y(t_j), A_j=Y_(j+1)/G_j-Y_j>=0 and z_j=A_j/Y_j. Then L_y(t_(j+1))=L_y(t_j)(1+z_j), and L_y has a finite limit exactly when sum_j z_j is finite. If z_j<=e_j with e_j>=0 and sum_j e_j finite, then Q_j=product_(k>=j)(1+e_k) and V_j=Y_j(Q_j-1) satisfy V_j>=0 and A_j+V_(j+1)/G_j<=V_j. Finite completion implies that the actual positive orbit y_t tends to infinity. Separately, if m=(129n-239)/256 is a positive integer for a positive integer n, write y_t=(3^ell m+B_t)/2^t. The primitive original center whose source word ends at -1 has Vraw=129*3^ell, Uraw=-239*3^ell+256(B_t+2^t), g=gcd(Vraw,Uraw)=gcd(129*3^ell,y_t+1), U=Uraw/g and V=Vraw/g. Then nV+U=2^(t+8+d(y_t))*oddpart(y_t+1)/g and U/V=(256/129)L_y(t)-n. A source odd step leaves the primitive pair and quotient unchanged; an even step increases U/V by (256/129)/P_y(t). No whole-input negative guard is asserted by this second identity. These statements supply no summable envelope from a hypothetical minimum, no arbitrary-H2 acquisition, no cofinal output H2 and no strictness result among actual Collatz sources relative to a geometric completion-rate condition.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T10:24:00Z
updated: 2026-10-28T10:32:35Z
---

# Primitive source centers and a relative-deposit product budget

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4699_relative_source_deposit_budget/_proof|_proof]]: The pre-step even-deposit recurrence yields an exact product, a conditional remaining-deposit budget and the full primitive original center.

***

The [proof](_proof.md) is author-recorded, tier 0. The product budget
is a conditional construction for one unchanged actual source.
Bounding the projective center alone is exactly the completion problem,
not an independent supply of capital. Full primitive coordinates remain
available for a stronger argument.

## How to verify

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/adaptive_original_charge/evidence/main.py
```

The `relative_charge` helper reconstructs 102 complete positive input
cylinders and their unchanged originally paid sources, checks 8864
completed first-passage groups and finite product budgets, and checks
primitive transport on six declared paths. Native positive and signed
cycle costs are replayed in their own coordinates. Finite products
do not certify an infinite summable envelope.

## Roadmap

[[theory/g2_divergence/L4696_first_passage_source_charge/_index|The quadratic first-passage budget has a geometric rate requirement that this product construction does not impose]].
[[theory/g2_divergence/L4698_guarded_reset_original_height/_index|A complete first F reset has an explicit negative-power relative cost]].
[[research/g2_original_source_carry/adaptive_original_charge/relative_costs|Extending that bound along one original and proving cofinal full-depth coverage remain open]].
