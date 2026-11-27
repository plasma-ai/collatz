---
name: theory/g1_tower/L3323_specialized_thue_shift_independence
desc: |
  Specialized quadratic Thue shifts are linearly independent over rational
  functions modulo the ordinary theta shifts and rational functions.
tags: []
sources: []
id: L3323
statement: |
  Put epsilon_n=(-1)^(binary digit sum of n). For every nonnegative integer
  b define F_b(Z)=sum_(n>=0) epsilon_n 4^n Z^(2n^2+bn) and
  Theta_b(Z)=sum_(n>=0) 4^n Z^(2n^2+bn). For finite subsets I,J of
  the nonnegative integers and rational functions P_b,Q_b,R in Q(Z),
  an identity sum_(b in I) P_b F_b+sum_(b in J) Q_b Theta_b=R
  in Q((Z)) implies P_b=0 for every b in I.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T10:00:00Z
updated: 2026-10-28T10:15:41Z
---

# theory/g1_tower/L3323_specialized_thue_shift_independence

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3323_specialized_thue_shift_independence/_proof|_proof]]: Quadratic supports split into collision classes; any nontrivial twisted
class would make the finite-valued Thue sequence eventually periodic.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) groups
quadratic support collisions and derives an impossible eventual recurrence
for the Thue signs. No numerical rank assumption is used.

**Scope.** This is a formal-series statement. It gives no rational
independence theorem for the dyadic values at $Z=2/3$. It also leaves
the binary identity outside its scope: those children change both the
quadratic coefficient and the amplitude $4^n$.

The
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/binary_repairs|binary-source analysis]]
states that distinction and the remaining priced auxiliary-form input.
The valid relations between the untwisted theta functions are retained.

**Verification.** Read the proof for the infinite conclusion. The
[finite evidence](../../../research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/evidence/_index.md)
checks a specialized operator matrix, its theta exceptions and the exact
binary amplitude identity. Its finite ranks are illustrative only.

## Roadmap

The stated formal independence is complete. A cofinal paid construction
may use growing order or the correctly rescaled binary family; neither
is excluded here. Arithmetic relations between evaluated values remain
a separate problem.
