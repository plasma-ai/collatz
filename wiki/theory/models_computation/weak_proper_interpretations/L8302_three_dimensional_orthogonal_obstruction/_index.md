---
name: theory/models_computation/weak_proper_interpretations/L8302_three_dimensional_orthogonal_obstruction
desc: "Every real three-dimensional orthogonal affine digit pair fails the native weak length-plus-squared-norm inequalities."
tags: []
sources: []
id: L8302
statement: |
  For arbitrary R_0,R_1 in O(3), s,c_0,c_1 in R^3, and actual digit states
  z(1)=s, z(2m+b)=R_b z(m)+c_b, the value
  W(n)=floor(log_2 n)+||z(n)||^2 fails W(T(n))<=W(n) for some n>=3,
  where T is the shortcut 3x+1 map.
status: proved
tier: 0
depends_on: [L8301]
created: 2026-10-28T03:02:10Z
updated: 2026-10-28T04:03:29Z
---

# theory/models_computation/weak_proper_interpretations/L8302_three_dimensional_orthogonal_obstruction

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8302_three_dimensional_orthogonal_obstruction/_proof|_proof]]: Carry-section rigidity excludes irreducible O(3) pairs; complement tails and a scalar cycle exclude reducible pairs.

***

The [proof](_proof.md) treats real-irreducible and reducible pairs
separately. In the first case coherent carry sections force an impossible
six-edge trace identity. In the second, complement tails force the odd drift
to be common-fixed, and a positive scalar cycle gives a contradiction.
Weakness of separate quadratic summands is never assumed.

**Dependency roles.** [[theory/models_computation/weak_proper_interpretations/L8301_native_carry_variance_obstruction/_index|L8301 excludes the irreducible pairs once their strict carry contraction is proved]].
The reducible argument and its scalar cycle are reproduced in the proof.
All standing is author-recorded, tier 0. The exact carry and trace checks are
in L8301's [evidence](../L8301_native_carry_variance_obstruction/evidence/_index.md);
these finite checks do not independently verify the classification argument.

## Roadmap

The stated O(3) exclusion has an author proof. The separate
[[theory/models_computation/weak_proper_interpretations/L8307_orthogonal_carry_martingale_obstruction/_index|balanced carry-martingale exclusion]]
covers every finite dimension. The
[[research/models_computation/weak_proper_interpretations/signed_affine_construction|whole construction sketch]]
still needs a weak proper interpretation outside the excluded classes.
