---
name: theory/g0_cycles/L7931_nontrivial_unit_diagonal_bracketing
desc: "Adjacent ordinary unit paths can bracket the diagonal with all odd cores greater than one while the corresponding fixed-point cell is empty."
tags: []
sources: []
id: L7931
statement: |
  For every positive integer t-word alpha with t odd and
  3^t<2^a, a=sum(alpha)<2t, let F_b(n)=(3n+low(n))/2^b when this
  is a positive integer, and Phi_alpha=F_(alpha_(t-1)) o ... o F_(alpha_0).
  If Phi_alpha is defined at adjacent positive integers n,n+1, every odd
  core along both paths exceeds 1, and Phi_alpha(n)>n+1 while
  Phi_alpha(n+1)<n, then Phi_alpha has a positive integer fixed point.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T10:45:01Z
updated: 2026-10-28T10:45:01Z
---

# theory/g0_cycles/L7931_nontrivial_unit_diagonal_bracketing

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7931_nontrivial_unit_diagonal_bracketing/_refutation|_refutation]]: Adjacent ordinary unit paths can bracket the diagonal with all odd cores greater than one while the corresponding fixed-point cell is empty.

***

The [counterexample](_refutation.md) is an infinite family with (t,a)=(17,27).
The two finite paths come from ordinary positive integers and literal unit
edges. They do not form a closed exchanged source.

**Standing.** Author-recorded refutation, tier 0, using an exact small
minimum exclusion in addition to the displayed path formulas. No independent
review is asserted.

**How to verify.** Read the formulas and run the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/affine_prefix/evidence/_index|exact path and 99-minimum exclusion checks]].

## Roadmap

Diagonal bracketing is false even after excluding odd core 1. The
[[theory/g0_cycles/L7925_adjacent_unit_strip_collapse/_index|total adjacent-strip theorem]]
has additional global edge hypotheses and is not refuted. The closed ordinary
source still has to supply a cyclic compatibility condition.
