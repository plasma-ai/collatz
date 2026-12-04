---
name: theory/models_computation/L9591_height_multiplication_support
title: "L9591: support restrictions of height multiplication"
desc: "Multiplication cannot remove a repeated source's torsion symmetry, while a primitive positive native source can itself have singular height multiplication."
id: L9591
statement: "In the height algebra of L9586, let a source word w of type (p,k), g=gcd(p,k), be displayed as w^a. In the enlarged algebra, (y^g-1)C=0. Every rational multiplier image FC/q has the same annihilator; if it is a decoded power vector, its word repeats a length-p block, so its least period divides p. Primitivity alone does not make height multiplication invertible: the primitive word 101011011010110110101100110101101101011110101101 of type (48,30), at minimal native positive offset 151470630493, has height multiplication rank 25 of 30, minimum 2452715169199 and maximum 13357205465834."
status: proved
tier: 0
depends_on: [L9586]
created: 2026-10-28T09:40:00Z
updated: 2026-10-28T09:50:53Z
---

# L9591: support restrictions of height multiplication

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9591_height_multiplication_support/_proof|_proof]]: Repetition contributes a torsion orbit sum, and a primitive example vanishes on the y=-1 component of its height algebra.

***

**Standing.** Author-recorded structural proof and exact finite witness.
This restricts multiplication by the source height vector; it does not
exclude a descent whose displayed length is increased by repetition.

[[theory/models_computation/L9586_positive_height_transport/_index|L9586]]
supplies the height/torsion dictionary used in the [proof](_proof.md).
The [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/carry_collars/support_and_limits|additive comparison]]
gives an integral correction outside this multiplicative image, with
its increased maximum explicitly retained.

## Verification

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/carry_collars/evidence/main.py

It constructs the primitive word, its smallest native offset, all
ordinary phases, and the exact rational multiplication matrix.

## Roadmap

- [x] Repeated-word annihilator and decoded least-period consequence.
- [x] Primitive singular positive native counterexample.
- [ ] Force a capped unit-source additive correction beyond this image.
