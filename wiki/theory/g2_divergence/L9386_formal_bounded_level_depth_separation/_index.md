---
name: theory/g2_divergence/L9386_formal_bounded_level_depth_separation
title: "Formal bounded levels do not transfer the full depth envelope"
desc: "Two word-complete expanding parity tapes have level difference in {0,1}, shallow source envelope returns and output envelope tending to infinity."
tags: []
sources: []
id: L9386
statement: |
  There exist infinite binary tapes e,delta such that their odd-count
  difference q_delta(t)-q_e(t) lies in {0,1}, each tape contains every
  finite binary word, and both multipliers 3^q(t)/2^t have a common
  strictly positive logarithmic growth rate. For odd-run lengths d and
  D(t)=max_{s>=0}(3d(t+s)-2s), every envelope is finite, D_e has
  cofinally many zeros, and D_delta(t) tends to infinity. Both series
  sum_t 1/P(t) converge. At arbitrarily long stage-ending prefixes there
  are positive integer lifts m<n with initial depths two, u(m)<u(n),
  and u(T^t(n))>=u(n) throughout the prefix, where u(z) is the odd part
  of z+1. The infinite input tape is not the parity tape of a
  nonnegative ordinary integer. No rational initial relation between
  the two infinite sources is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T03:30:00Z
updated: 2026-10-28T03:55:36Z
---

# Formal bounded levels do not transfer the full depth envelope

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9386_formal_bounded_level_depth_separation/_proof|_proof]]: Aligned growing runs, short common insertions, and the distinction between paid finite lifts and an ordinary infinite source.

***

**Standing.** Author-recorded construction and proof, tier 0. No independent
examination or Lean warrant is claimed. The [argument](_proof.md) proves
the infinite estimates; the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/evidence/_index|shared evidence]]
checks a specified finite realization and its ordinary lifts.

**Scope.** This refutes a symbolic full-depth consumer from bounded levels,
word completeness, multiplier growth and completion alone. It does not
refute an ordinary-integer consumer or one imposing a rational initial
affine relation. The infinite difference of the two 2-adic sources is
not shown rational. Changing finite positive lifts does not supply one
ordinary infinite pair.

**Role.** The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/_index|transport sketch]]
therefore keeps its source-selection and full-depth obligations separate.
The bounded-zero and sparse-deletion consumers impose additional tape
structure excluded by this construction.

## Roadmap

The formal existence statement is proved. An implication using one
ordinary positive source and a fixed rational initial affine state remains
outside the counterexample. Verify the infinite bounds in the proof and
run the shared evidence from the repository root as documented there.
