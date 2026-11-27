---
name: theory/g1_tower/L3665_proportional_gap_input_height
desc: The cleared rational-image input matrix has an explicit quadratic norm budget, conditional
  on escaping coefficients.
tags: []
sources: []
id: L3665
statement: 'Fix odd a>=3, eta in {1,-1}, and ell>=0. In L3663''s construction put

  m=5h+2ell. The common certified lower value is K=(221/10)h^2+O_ell(h).

  Every coordinate of the denominator-cleared rationality/output matrix

  has logarithmic absolute value at most (27/2)*log2(a)*h^2+O_(a,ell)(h).

  At a=3 the difference delta=221/10-(27/2)*log2(3) exceeds 0.703.

  At a=3, cofinal integral preimages satisfying rationality, with coefficient

  log-norm <=(delta-epsilon)h^2 for a fixed epsilon>0 and primitive

  integer nonvanishing (or two independent short images), would exclude

  one fixed positive integer original bank. Existence of such escaping

  preimages or images is not asserted.'
status: proved
tier: 0
depends_on:
- L3662
- L3663
created: 2026-10-27T12:29:05Z
updated: 2026-10-27T12:29:05Z
---

# theory/g1_tower/L3665_proportional_gap_input_height

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3665_proportional_gap_input_height/_proof|_proof]]: The cleared rational-image input matrix has an explicit quadratic norm budget, conditional on escaping coefficients. Proof and scope.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is a complete
argument at the stated scope; no independent review or formal verification is
claimed. Finite checks are supplied by the
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|re-runnable construction evidence]],
whose success does not establish a cofinal height theorem.

**Dependency roles.** [[theory/g1_tower/L3663_proportional_gap_rational_image/_index|L3663 supplies the complete denominator and dyadic lower value]]; [[theory/g1_tower/L3662_residue_escape_height/_index|L3662 supplies the integer nonvanishing and evaluation implication]].

## Roadmap

The input bound and conditional implication are closed at author standing. [[research/spine_potential/g1_tower_kill_l527/proportional_gap/rational_normalization|The source-dependent escaping-image norm is the exact open link]].
