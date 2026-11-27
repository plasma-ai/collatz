---
name: theory/g1_tower/L3748_haar_selector_counterexample
desc: "The actual source 5 violates the Haar-averaged half-branch estimate, certified with polynomial residuals, the entire inverse tail and a spatial quadrature bound."
tags: []
sources: []
id: L3748
statement: |
  Let x_t be the actual positive shortcut 3x+1 orbit from 5, so
  x_0,x_1,x_2,x_3=5,8,4,2 and x_(2j)=1, x_(2j+1)=2 for j>=2.
  Put F_4(s,u)=u^5+s u^8+s^2 u^4+s^3 u^2 and
  W=1+|F_4(s,u)|^2+|F_4(s,u^3)|^2 on normalized Haar T^2.
  Let b be its time outer reciprocal with |b|^2=1/W and b(0,u)>0,
  q=bF_4(s,u), w=bF_4(s,u^3), and e_j=1-2(x_j mod 2).
  Then the complete Haar selector excess
  E=integral_u (1/2)sum_(j>=0)e_j(|q_j(u)|^2-|w_j(u)|^2)
  satisfies 811/1000000<E<1407/1000000.
  Thus the universal Haar-averaged half-branch inequality is false,
  with the actual infinite selector and every Hardy product tail included.
  This bounded source is not a counterexample to a divergent H1 supplier.
status: proved
tier: 0
depends_on: [L3746]
created: 2026-10-28T15:12:13Z
updated: 2026-10-28T15:21:04Z
---

# theory/g1_tower/L3748_haar_selector_counterexample

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3748_haar_selector_counterexample/_proof|_proof]]: Residual control of zero-free spectral factors and inverse polynomials pays the entire Hardy tail; a derived second-derivative bound pays the circle quadrature.

[[theory/g1_tower/L3748_haar_selector_counterexample/evidence/_index|evidence/]]: A reproducible Arb residual certificate pays every inverse tail and the spatial quadrature error for the source-5 Haar counterexample.

***

**Standing.** Author-recorded, tier zero. The [proof](_proof.md) and
[interval evidence](evidence/_index.md) together give the stated enclosure.
The mathematical bridge and the checker have not received independent
adversarial review; execution alone does not supply that review.

**Dependency roles.** [[theory/g1_tower/L3746_reference_cost_and_outer/_index|L3746 supplies the common time outer factor and its complete joint energy identity]].
The counterexample here concerns its Haar half-energy substitute, without
altering the validity of that construction.

## Roadmap

The fixed-source half-energy counterexample is closed at author standing.
The [[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/reference_cost|all-level H1 cost estimate]] remains open.
A complete-return or cumulative estimate allowing local losses is outside
the counterexample's quantifiers.
