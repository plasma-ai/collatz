---
name: theory/g2_divergence/L4881_signed_quiet_mass_separation
title: "Bounded signed carry with unbounded quiet forward mass"
desc: "A literal formal half-source history retains H2, positive exponential growth and zero completion defect while every bounded-depth subsequence has unbounded absolute forward mass."
tags: []
sources: []
id: L4881
statement: |
  There exists an infinite formal input/output parity pair following the
  literal half-source carry recurrence from (a,c)=(1,0), with |a|<=2
  and |c|<=7, whose input multiplier G_t has
  liminf log_2(G_t)/t>=log_2(3/2)/23>0. Both reciprocal tail series
  converge and their completed defect F_Z-3F_U is zero. There are
  cofinal cuts q_j with c_(q_j)=0 and complete formal input envelope
  D_X(q_j)<=39. Nevertheless, for every finite W and every sequence
  t_i->infinity with D_X(t_i)<=W, the absolute forward mass
  sum_(u>=0)G_(t_i)/G_(t_i+u) tends to infinity. The construction is
  explicit in the proof. Its displayed prefixes through j=16,18,21
  are realized by specified positive ordinary originals of 399,1262,2725
  bits with their full displayed input floors. These are different
  originals; no ordinary integer realizing the infinite history is asserted.
status: proved
tier: 0
depends_on: [L4873, L4880]
created: 2026-10-28T01:00:00Z
updated: 2026-10-28T01:16:09Z
---

# Bounded signed carry with unbounded quiet forward mass

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4881_signed_quiet_mass_separation/_proof|_proof]]: An exact zero-carry return, neutral bridges and a lower bound at every bounded-depth subsequence.

[[theory/g2_divergence/L4881_signed_quiet_mass_separation/evidence/_index|evidence/]]: Literal formal bridge and finite ordinary-prefix evidence, its exact domain and finite limitations.

***

**Standing.** Author-recorded, tier 0. This is a formal counterexample
to deriving bounded absolute quiet mass from the listed combinatorial
and growth hypotheses. It is not an ordinary counterexample to L528
or to a source-specific signed-carry supplier.

**Dependency roles.**
[[theory/g2_divergence/L4873_half_source_valuation_locking/_index|The exact half-source carry recurrence]]
couples every output bit to its input and carry.
[[theory/g2_divergence/L4880_completed_signed_quiet_returns/_index|The finite completed-carry identity]] identifies the limiting
formal signed defect once convergence of both series is proved here.

## Roadmap

The formal separation and the specified finite ordinary realizations
are proved. [[theory/g2_divergence/L4880_completed_signed_quiet_returns/_index|Signed return centers]] preserve the cancellation
lost by the absolute estimate. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_carry_locking|ordinary-source continuation]] must supply its own occurrence
and rate theorem; changing finite originals supplies neither.

## How to verify

Read the [infinite construction and proof](_proof.md), then run
`uv run --no-sync python -O wiki/theory/g2_divergence/L4881_signed_quiet_mass_separation/evidence/main.py`.
Finite replay checks the return certificate, neutral bridges, selected
mass lower bounds and the retained ordinary prefixes. The infinite
quantifiers are proved in the text, not inferred from that replay.
