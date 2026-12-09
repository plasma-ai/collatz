---
name: theory/models_computation/burst_compression/L4662_cofinal_odd_free_input
title: "Cofinal terminating odd free inputs for binary ramps"
desc: "Cofinal terminating odd free inputs for binary ramps."
tags: []
sources: []
id: L4662
statement: |
  For every fixed infinite binary word epsilon, cofinally many n>=6 divisible by three admit an integral free polynomial vector f on the adjacent terminal support of L4498 with f_0(0) odd, Psi_L(f)=0, degree at most L<=floor(5n^2/2), and coefficient height at most 2^floor(7n^2/2).
status: open
depends_on: ["L4498"]
created: 2026-10-28T18:40:00Z
updated: 2026-12-09T06:46:49Z
---

# Cofinal terminating odd free inputs for binary ramps

[[theory/models_computation/burst_compression/_index|..]]

***

**Statement.** For every fixed infinite binary word epsilon, cofinally many n>=6 divisible by three admit an integral free polynomial vector f on the adjacent terminal support of L4498 with f_0(0) odd, Psi_L(f)=0, degree at most L<=floor(5n^2/2), and coefficient height at most 2^floor(7n^2/2).

**Current verification record.** Open. The conditional consumer is proved at author standing; the cofinal existence assertion is not.

This is the single-input selector TO. [[theory/models_computation/burst_compression/L4498_uniform_integral_graph/_index|L4498 defines its exact residual and proves its complete price and conditional ordinary-integer exclusion]]. The cofinal existence assertion is unproved. Retained exact terminal inputs establish only finite instances.

The selector is sufficient for exclusion of binary-ramp ordinary sources. No reverse implication, implication from H2, arbitrary no-33 coverage or positive GE motif exclusion is known here. Its logical comparison with the whole L528 target is unknown and is not independently confirmed. No exact implication to or from a separately recognized published open problem is established here: none known.

## Roadmap

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/selection|Use degree slack in the exact integral residual while controlling the specified parity image and free height together]]. Characteristic-two solvability alone does not supply an integral lift; an adjugate lift can reintroduce cubic degree. These are the two costs the construction must bound.


[[theory/models_computation/burst_compression/L4664_torsion_annihilator_lifting/_index|The torsion-annihilator theorem]]
supplies an unconditional degree bound with an unbounded right-hand side;
it does not pay coefficient height. The
[[theory/models_computation/burst_compression/L4665_eventually_alternating_ramps/_index|eventual-alternation exclusion]]
uses a direct tail certificate and does not prove this selector. The
[[theory/models_computation/burst_compression/L4666_balanced_pair_gaussian_residual/_index|balanced-pair residual]]
is a tested exact construction on which to impose the parity and height
requirements simultaneously.
