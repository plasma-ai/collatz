---
name: theory/g0_cycles/shifted_gcd/L10103_common_multiplier_lattice
title: "L10103: A cyclic lattice criterion for affine maps with a common multiplier"
desc: "Integral cyclic closure excludes switching when the normalized intercept range is smaller than the sum of the common multiplier numerator and denominator."
tags: []
sources: []
id: L10103
statement: "Let T,B be positive integers, P=3^T<Q=2^B, and let N_1,...,N_r be integers with at least two distinct values. Put N_0=min_j N_j, g=gcd_j(N_j-N_0)>0, S=2^v2(g)*3^v3(g), c_j=(N_j-N_0)/S, and C=max_j c_j. If C<P+Q, then every finite nonempty cyclic integer sequence satisfying Q*u_(i+1)=P*u_i+N_(j_i) has constant u_i and constant N_(j_i). Thus no periodic itinerary using two distinct intercepts closes on ordinary integers."
status: proved
tier: 0
lean: Collatz.L10103.claim
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-11-25T01:24:40Z
---

# L10103: A cyclic lattice criterion for affine maps with a common multiplier

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10103_common_multiplier_lattice/_proof|_proof]]: Full cyclic closure forces a smooth lattice; the incoming and outgoing rows at a maximum force a sharp intercept range.

[[theory/g0_cycles/shifted_gcd/L10103_common_multiplier_lattice/evidence/_index|evidence/]]: Adjacent-swap identities, cyclic rational replays, a large-cancellation control, and scope counterexamples.

***

Let T,B be positive integers, P=3^T<Q=2^B, and let N_1,...,N_r be
integers with at least two distinct values. Put N_0=min_j N_j,
g=gcd_j(N_j-N_0)>0, S=2^v2(g)*3^v3(g), c_j=(N_j-N_0)/S, and
C=max_j c_j. If C<P+Q, every finite nonempty cyclic integer sequence
satisfying Q*u_(i+1)=P*u_i+N_(j_i) has constant coordinate and constant
selected intercept.

**Conventions and scope.** Indices i are read cyclically through the full
itinerary. The gcd of a list including zero is the positive gcd of its
nonzero entries. Coordinates may have either sign. Intercepts with the same
value may carry different labels; the conclusion concerns their values.
Constant integer fixed points are allowed. No bound on period or coordinate
height is assumed.

**Argument.** The [proof](_proof.md) first uses cyclic closure to force a
common lattice, then compares the intercepts at a cyclic maximum
using the exact lattice steps. The use of one closed
ordinary integer sequence is essential.

**Area frame.** [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/mixed_closing_repairs|The mixed-closing sketch]]
explains why large cancellation obstructs a raw-gcd argument.
[[theory/g0_cycles/shifted_gcd/L10104_adjacent_swap_block_exclusion/_index|The adjacent-swap corollary]]
uses this criterion for complete return blocks with arbitrarily many
switches, including blocks whose rational fixed points are large.

**Standing.** Author-recorded, tier 0. The declaration named in the
`lean:` field, `Collatz.L10103.claim`, exists in the Lean corpus and passes
the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, and no independent
examination is recorded, so the tier stays as recorded.
[[theory/g0_cycles/shifted_gcd/L10103_common_multiplier_lattice/evidence/_index|The executable evidence]]
checks exact block identities, cyclic examples, and surviving controls; the
proof supplies the unbounded conclusion.

## Roadmap

The stated criterion is complete at author standing. Its coverage does not
include arbitrary return words; the research sketch identifies that gap.
