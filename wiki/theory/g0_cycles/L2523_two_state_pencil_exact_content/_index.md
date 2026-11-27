---
name: theory/g0_cycles/L2523_two_state_pencil_exact_content
desc: >-
  L2523: The actual two-state pencil retains an extraneous same-root factor 71 on a primitive two-mark lane source.
tags: []
sources: []
id: L2523
statement: >-
  For every odd ell>=5 prime to three and every two-mark lane source
  of base (17,27) with U=(0,0,1), the actual two-state coefficient
  content Pcal_2 of L2522 satisfies gcd(D,Pcal_2)=g.
status: refuted
tier: 0
depends_on: [L2519, L2522]
created: 2026-10-27T21:40:00Z
updated: 2026-10-27T21:41:37Z
---

# theory/g0_cycles/L2523_two_state_pencil_exact_content

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2523_two_state_pencil_exact_content/_refutation|_refutation]]: Full argument location and exact author scope for L2523.

***

At ell=17 and marks (6,13), the length-867 literal source has
D divisible by 71 and full numerator 66 modulo 71. The root 25
modulo 71 annihilates F_+, P_h0 and P_h1. Thus 71 divides Pcal_2
and not g. The normalized root 25/3 has order seven. This is a
shared-root obstruction, beyond the distinct-root surplus of separate
resultants. The third actual state does not vanish there.

L2519 certifies the actual legal successor; L2522 turns the common
root into coefficient-content divisibility. No full size lower bound
Pcal_2>=D is claimed.

The [refutation](_refutation.md) identifies the complete argument and its scope.

**Dependency roles.** [[theory/g0_cycles/L2519_uniform_binary_lane_carries/_index|L2519]] certifies the actual legal successor; [[theory/g0_cycles/L2522_coupled_pencil_consumer/_index|L2522]] turns the shared root into coefficient-content divisibility.

**Standing.** Author-recorded, tier 0. No independent review or whole-target solution is claimed.

## How to verify

The [[research/g0_cycles/shared_integer_values/coupled_pencils/evidence/_index|evidence contract]] specifies exact inputs, commands and scope. Its finite checks do not establish an unstated uniform supplier.

## Roadmap

No gap is asserted in this stated refutation. The [[research/g0_cycles/shared_integer_values/coupled_pencils/_index|whole-target sketch]] retains the general strict supplier and its exact missing input.
