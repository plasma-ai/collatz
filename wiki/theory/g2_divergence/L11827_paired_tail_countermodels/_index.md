---
name: theory/g2_divergence/L11827_paired_tail_countermodels
title: Formal separations between matching, recurrence, and cancellation
desc: Three positive formal tape constructions separate exact completion matching, recurrent count alignment, bounded signed tails, and bounded individual tails.
tags: []
sources: []
id: L11827
statement: |
  For formal positive real trajectories of the positive-three affine
  branches, with P=3^O/2^t and L=(x+1)/P, the following occur.
  (i) There are bounded-run expanding input/output tapes with finite
  completions Lambda_m=Lambda_n/2 and finite reciprocal sums, but
  every fixed odd-count difference occurs only finitely often.
  (ii) There is one bounded-run tape driving two positive real
  trajectories with P_t comparable to t^2, finite reciprocal sums,
  Lambda_m=Lambda_n/2 and equal odd counts at every clock, but
  b_t=P_t*(L_m(t)-L_n(t)/2) tends to minus infinity.
  (iii) There are two bounded-run tapes with multipliers comparable
  to t^2 and finite reciprocal sums, preserving x-2y=5 and equal
  odd counts at cofinal block boundaries t_j, with finite
  Lambda_m=Lambda_n/2. Both individual scaled even tails tend
  to infinity along these boundaries while their half-difference
  is -2. The finite terminal term from t_j to t_(2j) stays
  bounded away from zero, though it vanishes for each fixed
  initial clock as the terminal clock tends to infinity.
  No ordinary positive integer infinite realization is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T20:45:00Z
updated: 2026-10-29T20:50:18Z
---

# Formal separations between matching, recurrence, and cancellation

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11827_paired_tail_countermodels/_proof|_proof]]: Periodic count drift, a quadratic critical tape without cancellation, and a balanced affine schedule with unbounded but cancelling tails.

[[theory/g2_divergence/L11827_paired_tail_countermodels/evidence/_index|evidence/]]: Local entry point for L11827, retaining exact finite inputs and fail-fast checks; infinite scope belongs to the mathematical proof.

***

**Standing.** Author-recorded by Plasma AI, tier 0. The
[complete constructions](_proof.md) prove only the formal real
statements in the frontmatter. They are not ordinary counterexamples
to L528 or to a source theorem. No independent review or formal
verification is claimed.

**Role.**
[[theory/g2_divergence/L11826_finite_paired_tail/_index|The paired-tail
identity]] has three distinct infinite inputs. These constructions
prevent removing one of them by purely formal algebra or by
reciprocal summability alone. The
[[research/g2_completed_coordinate_selection/_index|ordinary
selection problem]] retains its additional arithmetic hypotheses.

## Roadmap

The formal examples are complete. An ordinary-source theorem may
exclude them, but such an exclusion is not proved here and would not
by itself select the required smaller integer.

## How to verify

Read the proof and run
[[theory/g2_divergence/L11827_paired_tail_countermodels/evidence/_index|the
exact finite construction checks]]. The infinite scope is supplied
by the proof, not by extrapolating the checked prefixes.
