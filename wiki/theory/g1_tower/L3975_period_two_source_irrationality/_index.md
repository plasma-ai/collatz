---
name: theory/g1_tower/L3975_period_two_source_irrationality
desc: Four-mode grouping and a finite-forcing polynomial divisor exclude rational sources for the complete alternating-defect mixed-gap word.
tags: []
sources: []
id: L3975
statement: |
  Put epsilon_i=i mod 2 and concatenate the complete shortcut words
  1^(7+5i+epsilon_i)0(11010)^(5+i), i>=0. The compatible two-adic
  source, also after any fixed complete prefix, is irrational. In
  particular no positive integer realizes this formal H1 word. The
  proof constructs degree-N integer polynomials for N in 4Z whose
  values at the one original source are nonzero and whose precision
  minus logarithmic coefficient 1-norm is at least
  (365/12-(1424/75)log_2(3))N^3-O(N^2 log N). The coefficient of
  N^3 is positive. Every coefficient, fixed prefix and full primitive
  content is included. No arbitrary-H1 selection is asserted.
status: proved
tier: 0
depends_on: [L3969]
created: 2026-10-28T20:19:31Z
updated: 2026-10-28T20:19:31Z
---

# theory/g1_tower/L3975_period_two_source_irrationality

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3975_period_two_source_irrationality/_proof|_proof]]: Four exact Gaussian components, unique least source valuation, a general finite-forcing divisor, and the complete cubic height comparison.

[[theory/g1_tower/L3975_period_two_source_irrationality/evidence/_index|evidence/]]: Exact grouped sources, shifted operator boundaries, clean-window valuations, full primitive original polynomials and cyclic controls for L3975 and L3976.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is an
elementary argument with no imported irrationality theorem. Neither
independent verification nor a proof of L527 is claimed.

**Dependency role.**
[[theory/g1_tower/L3969_bounded_defect_coefficient_lift/_index|L3969 supplies the complete block-source formula and formal H1 scope]].
The four-mode identity, valuation and coefficient divisor are derived here.
The finite-forcing divisor is also used in
[[theory/g1_tower/L3976_lacunary_defect_source_irrationality/_index|L3976's aperiodic clean-window application]].

Read the proof for the unrestricted conclusion. The common finite checks
are documented in [evidence](evidence/_index.md); they reconstruct each
tested source from ordinary complete blocks at two precisions.

## Roadmap

The stated family result has no open proof step at author standing.
The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/_index|whole-source sketch]]
still needs a cofinal paid construction for nonperiodic recurrent defects
and selection on arbitrary H1, including shallow and even gaps.
