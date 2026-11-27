---
name: theory/g0_cycles/unit_support/L7852_independent_field_tensor_rigidity
desc: |
  An additive unit equation cannot mix simple multiplicative products from linearly disjoint fields.
tags: []
sources: []
id: L7852
statement: |
  Let k>=1 and let F_1,...,F_k be finite extensions of a field F whose tensor product over F
  is a field L. If x_i,y_i in F_i are nonzero and x=product x_i, y=product y_i
  satisfy x+y=1 in L, then x and y belong to one of the F_i. For number fields,
  if all x_i,y_i are algebraic integer units, x and y are units of that F_i.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T10:01:49Z
---

# theory/g0_cycles/unit_support/L7852_independent_field_tensor_rigidity

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7852_independent_field_tensor_rigidity/_proof|_proof]]: Self-contained author proof with its exact scope and limitations.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is not independently reviewed.

The tensor-product hypothesis is essential. For cubic fields over
$\mathbb Q(\zeta_3)$, joint independence of rational valuation vectors modulo
$3$ supplies it. Pairwise distinct projective directions alone do not.
The dependent configuration $(1,2),(2,3),(3,4),(8,9)$ has mixed solutions;
[[theory/g0_cycles/unit_support/L7850_integral_completion/_index|L7850 gives their polynomial identity]].
No assertion covers the division closure of the product group or the full
unit group of the compositum.

## Roadmap

The stated result is proved at author standing. [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/_index|The support-generation sketch]] retains the separate ordered-source growth gap; this result does not settle the positive periodic-point target.
