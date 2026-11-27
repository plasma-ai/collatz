---
name: theory/g2_divergence/L4382_sparse_period_compression_failure/_proof
title: "Argument: Sparse compression fails with the complete integer period"
desc: "Two literal original-pd banks distinguish rational target membership, integral unit membership and the full primitive source class."
tags: []
sources: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:30:00Z
---

# Argument: Sparse compression fails with the complete integer period

***

## Exact input and finite reduction

The two inputs are records 4 and 5, indexed from zero, of
`wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/assets/refined_banks.json`.
They retain the seed, twenty starts, every refinement, modified clock profile
and a full integral unit lift. The checker recomputes the literal orbit to
the 1,2 cycle and checks every original global pd label and residue.

Let u_s be the actual refined row, and e_s its common modified increment.
Replace the value equations by the equivalent rows
(ones,u_0,d_0,...,d_7), where d_s=2u_(s+1)-3^e_s u_s,
with target (0,0,...,0,2). The integer row u_0 is retained without reduction.
The recorded full lift proves whole-bank integral membership directly.

Every subset of the stated size is checked. All smaller supports are
covered by extending their support to that size. A modular rejection is
used only when the chosen q columns have rank q and augmentation by the
target has rank q+1 over a verified prime field. These ranks certify
nonmembership over Q. Every other subset is tested by exact rational
row reduction. HNF with its unimodular transform computes integral
membership and the least positive target multiplier for every rational
target-containing subset.

| Record | Support size | Subsets | Rational target-containing | Integral unit-containing |
| --- | ---: | ---: | ---: | ---: |
| 4 | 6 | 38760 | 4984 | 10 |
| 5 | 6 | 38760 | 0 | 0 |
| 5 | 7 | 77520 | 13 | 0 |
| 5 | 8 | 125970 | 335 | 0 |

The least positive target multiplier over each of the last two rows is
271556544200041097322090638. Thus allowing a target multiplier repairs
membership but is not cost-free. This does not optimize primitive ratios
over every such multiplier.

## Complete source class

For each of the ten integral six-column supports in record 4, compute one
unit lift and the saturated integer kernel of all target rows. The full
source image of that affine fiber is A_0+dZ. At common endpoint T,
B=2^T-z_0 A, so minimizing |A|+|B| over that progression takes only
the two values bracketing 2^T/z_0. The resulting full odd gcd is one
because the target is one. Hence this is also the maximum primitive
ratio over the whole support fiber, not a bounded coefficient search.
Every such ratio is checked exactly to be below 2^(-98).

The best support has starts (152,190,247,293,377,388) and refinements
(15,23,23,26,35,36). The entry point recomputes its source step,
complete coefficients, full gcd and original evaluation.

Dropping u_0 gives false six-column completions: the exhibited unpaid
period values are -49933261832090691766723078400 and
-234700599667407771656350166784/5. After denominator clearing, their
earlier actual values are exactly the propagated nonzero initial value;
the terminal value includes that same term. Bounded innovation entries
therefore do not justify omitting the original period row.

These checks refute universal six-column compression for these banks,
including its seven- and eight-column repairs on record 5. They leave
conditional H2 extraction, larger support and growing support open.
