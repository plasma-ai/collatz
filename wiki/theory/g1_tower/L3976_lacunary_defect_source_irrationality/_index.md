---
name: theory/g1_tower/L3976_lacunary_defect_source_irrationality
desc: A paid clean-window determinant and its exact source-stability radius exclude rational sources when binary defects occur at powers of four.
tags: []
sources: []
id: L3976
statement: |
  Put epsilon_i=1 exactly when i is a nonnegative power of four, and
  zero otherwise. Concatenate the complete shortcut words
  1^(7+5i+epsilon_i)0(11010)^(5+i), i>=0. The compatible two-adic
  source, also after any fixed complete prefix, is irrational; no
  positive integer realizes this aperiodic formal H1 word. At
  N=4^j, j>=1, determinants beginning at complete block c=N+1 have
  degree N, nonzero source values, and fully paid primitive gain at
  least (105/4-(440/27)log_2(3))N^3-O(N^2 log N). The leading
  coefficient is positive. Earlier defects, the original prefix, and
  the future defect at 4N are retained. No powers-of-two-defect or
  arbitrary-H1 selection theorem is asserted.
status: proved
tier: 0
depends_on: [L3969, L3975]
created: 2026-10-28T20:19:31Z
updated: 2026-10-28T20:19:31Z
---

# theory/g1_tower/L3976_lacunary_defect_source_irrationality

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3976_lacunary_defect_source_irrationality/_proof|_proof]]: Moment-minor bounds give the exact Taylor stability threshold, while shifted row operators pay the entire earlier defect prefix.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) includes
the clean-window source perturbation bound; a matrix head alone is not
treated as an infinite periodic tail. No independent verification is claimed.

**Dependency roles.**
[[theory/g1_tower/L3969_bounded_defect_coefficient_lift/_index|L3969 supplies the complete source and formal H1 grammar]].
The shifted finite-forcing divisor is proved in
[[theory/g1_tower/L3975_period_two_source_irrationality/_proof|L3975's coefficient-divisor lemma]],
whose [[theory/g1_tower/L3975_period_two_source_irrationality/_index|claim records the related periodic application]].

The common [finite evidence](../L3975_period_two_source_irrationality/evidence/_index.md)
includes clean-window orders 4, 8 and 16, full original polynomials,
and source evaluations rebuilt from complete words at two precisions.
The infinite conclusion follows from the proof, not these samples.

## Roadmap

The stated aperiodic family is closed at author standing. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/_index|whole-source sketch]]
still needs an affordable construction for uniformly recurrent defects
and an arbitrary-H1 selection argument.
