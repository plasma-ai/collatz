---
name: theory/g2_divergence/L4963_p5_selected_block_bound
title: "Uniform selected-zero block estimate for P5"
desc: |
  L4963: Open quadratic allowance for an actual two- or three-ternary-digit
  block, after preserving the selected zero phase and both diagonals.
tags: []
sources: []
id: L4963
statement: |
  For the complete ordinary P5 sets and selected-zero matching count
  nu_B(m) defined in L4962, there is an absolute A>=0 such that for
  every B>=3 and ell>=0 with m=4*3^ell<2^ceil(9B/10), some h in {2,3}
  satisfies nu_B(3^h*m)<=3^(-2h)*nu_B(m)+A B^2. The full original
  future and past windows, affine deposits, literal intervals and terminal
  guards remain fixed; ordinary integers, not words or visits, are counted.
status: open
depends_on: []
created: 2026-10-27T14:40:00Z
updated: 2026-12-09T06:46:49Z
---

# Uniform selected-zero block estimate for P5

[[theory/g2_divergence/_index|..]]

***

**Standing.** Open. Neither the uniform estimate, P5 exclusion, nor L528
is proved. No necessity, equivalence, or independently confirmed strict weakness
against L528 is asserted.

The
[[theory/g2_divergence/L4962_p5_selected_zero_consumer/_index|selected-zero consumer defines the count and proves that this estimate would imply a sublinear P5 count]].
Its exact polynomial gives the equivalent local expression

```text
min_(h in {2,3}) [G_(3^h)(1)-3^h G_(3^h)(0)]_+/3^(3h) <= A B^2.
```

This is a signed aggregate over complete histories. It does not replace
the designated zero phase by arbitrary common translation residues.

## Finite evidence and limits

Both h=2 and h=3 pass with zero allowance at all 272 nonempty original
cells for B=3,...,60. Empty cells have only empty descendants. With the
stronger past thresholds K_b+1 and K_b+2, the analogous finite tests
have 258 and 234 nonempty cells and also pass both block estimates.
Those stronger-window analogues are not additional quantifiers of this claim.

Their one-digit estimates have respectively four and eight failures.
For example, with K_b+2 at B=31, the counts at m=12,36,108 are
20316,4932,204: 9*4932>20316, whereas 81*204<20316. This motivates
retaining signed discrepancies through a block. It does not refute the
original one-digit estimate, or prove the uniform block estimate.

Generic band pairs of current depth two can retain every matching through
both blocks with a cubic toll. They omit the full histories. Permuting
actual past digit labels also destroys the affine past guard. These
countermodels delimit proposed simplifications, not this claim.

## Roadmap

Bound the actual signed block polynomial using the complete affine
history lifts. Keep both coordinate diagonals and the signs through
the block before charging its positive part. The
[[theory/g2_divergence/L4964_p5_selected_inverse_transport/_index|exact inverse transport preserves phase but changes intervals and history budgets]],
so it supplies no closed contraction by itself.
The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/finite_guards|finite witnesses identify the guards a proposed cancellation must retain]].
A weighted defect sum o(B^3) along paths would suffice without proving
this stronger local assertion. The unrestricted-H2 transfer remains separate.

**How to check the finite scope.** Run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/evidence/_index|complete CRT and literal-triple evidence]].
