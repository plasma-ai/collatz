---
name: theory/g1_tower/L3978_dyadic_defect_source_irrationality
desc: Full Taylor valuations and two coefficient divisors exclude rational sources for defects at every power of two.
tags: []
sources: []
id: L3978
statement: |
  Put epsilon_i=1 exactly at i=1,2,4,8,... and zero elsewhere,
  and concatenate the complete shortcut blocks
  1^(7+5i+epsilon_i)0(11010)^(5+i), i>=0. The compatible two-adic
  source, also after any fixed complete prefix, is irrational.
  For dyadic N, complete-head determinants of degree N at one of
  the offsets c=2N and c=2N+1 have nonzero exact source values
  and fully paid primitive gain at least
  (1499/125000)N^3-O(N^2 log N). All earlier defects and the
  next defect at 4N are retained. This excludes this aperiodic
  formal H1 word from every positive integer orbit, without an
  arbitrary-H1 selection assertion.
status: proved
tier: 0
depends_on: [L3969, L3976, L3977]
created: 2026-10-28T21:03:33Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L3978_dyadic_defect_source_irrationality

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3978_dyadic_defect_source_irrationality/_proof|_proof]]: A mixed moment expansion pays the earlier prefix, exact Taylor coefficients handle the later defect, and cyclotomic content makes the cubic gain positive.

[[theory/g1_tower/L3978_dyadic_defect_source_irrationality/evidence/_index|evidence/]]: Formal coefficient divisors, complete ordinary-source polynomials, exact Taylor valuations, rational cubic bounds, controls and the TM rank boundary.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) retains
the complete prefix, the later-defect perturbation, and the full
coefficient content. No independent verification is claimed.

**Dependency roles.**
[[theory/g1_tower/L3969_bounded_defect_coefficient_lift/_index|L3969 identifies the actual complete source and formal H1 word]].
[[theory/g1_tower/L3976_lacunary_defect_source_irrationality/_proof|L3976 supplies the two-mode moment orders and the source perturbation identity]].
[[theory/g1_tower/L3977_clean_recurrence_cyclotomic_content/_index|L3977 supplies the additional odd cyclotomic content]].
The proof below derives a stronger formal-base divisor and all Taylor
coefficient valuations; it does not assume future-tail stability.

The [evidence](evidence/_index.md) rebuilds complete primitive
original-source polynomials, checks their values from ordinary words
at two precisions, and tests the formal coefficient divisors. The
infinite conclusion follows from the written argument.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/_index|whole-source sketch]]
still lacks a paid family for general recurrent defects and selection
on arbitrary H1. This family exclusion does not close L527.

## Roadmap

The stated rational-source exclusion for power-of-two defects is closed at author standing (tier 0; no independent review or Lean formalization). Constructing a paid family for general recurrent defects and arbitrary H1 selection in [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/_index|the whole-source sketch]] remains open.
