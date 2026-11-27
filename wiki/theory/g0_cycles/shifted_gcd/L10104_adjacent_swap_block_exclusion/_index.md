---
name: theory/g0_cycles/shifted_gcd/L10104_adjacent_swap_block_exclusion
title: "L10104: Adjacent-swapped return blocks cannot mix in an ordinary cycle"
desc: "Arbitrary cyclic switching between a return block and one adjacent transposition is excluded by full-cycle integrality."
tags: []
sources: []
id: L10104
statement: "Define R_t(u)=3^t*u/2^(t+8)+1/8 for integers t>=11. Let W=(t_0,...,t_(m-1)) be a finite word and W' the word obtained by exchanging two adjacent unequal letters. Read each word chronologically as a composition of the maps R_t. There is no positive ordinary integer cyclic sequence of block-boundary coordinates following a cyclic concatenation of W and W' that uses both block types. There is no restriction on the length of W or the number or arrangement of blocks."
status: proved
tier: 0
depends_on: ["L10103"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T05:12:51Z
---

# L10104: Adjacent-swapped return blocks cannot mix in an ordinary cycle

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10104_adjacent_swap_block_exclusion/_proof|_proof]]: An exact commutator leaves a normalized intercept gap smaller than the common denominator.

***

Define R_t(u)=3^t*u/2^(t+8)+1/8 for integers t>=11. Let W be a finite
word and W' the word obtained by exchanging two adjacent unequal letters.
Read words chronologically as compositions of the maps R_t. No cyclic
concatenation using both W and W' closes on positive ordinary integer
block-boundary coordinates, for any number or arrangement of blocks.

**Conventions and scope.** The swapped positions are consecutive within the
written word. Interior coordinates of a block need not be assumed integer;
the conclusion already follows from its boundaries. Constant-block
itineraries are not excluded unless their own fixed point is separately
shown nonintegral. The result does not say that every return word admits
this blocking.

**Dependency role.** [[theory/g0_cycles/shifted_gcd/L10103_common_multiplier_lattice/_index|L10103 turns the normalized intercept range into an integer-cycle exclusion]].
The [proof](_proof.md) derives the required intercept difference directly.

**Area frame.** [[theory/g0_cycles/shifted_gcd/L2759_unbounded_same_state_returns/_index|The same-state return construction]]
provides the context in which these particular maps arise; its physical
interpretation is not needed by the affine proof. In
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/mixed_closing_repairs|the mixed-closing sketch]],
this theorem handles arbitrary switching within a specified grammar even
when the fixed-center interval lies far above the single-step floor.

**Standing.** Author-recorded, tier 0. No independent examination or Lean
warrant is claimed. [[theory/g0_cycles/shifted_gcd/L10103_common_multiplier_lattice/evidence/_index|Shared exact evidence]]
checks the adjacent-swap formula, finite cyclic replays, and a large-gcd
control. The symbolic proof supplies the unbounded assertion.

## Roadmap

The stated class exclusion is complete at author standing. General mixed
closing, and hence the global shifted-gcd target, remain open.
