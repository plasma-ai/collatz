---
name: theory/g2_divergence/L4930_finite_total_contracting_atlas_obstruction
title: "No finite total binary atlas can have only contracting slopes"
desc: "A total exact affine transducer with all state slopes strictly between zero and one is obstructed by its zero and one input cycles; restricted guarded alphabets remain outside the result."
tags: []
sources: []
id: L4930
statement: |
  Consider a finite nonempty directed transducer whose states are
  rational affine maps H(z)=az+b with 0<a<1. From every state there
  is an outgoing edge for each input bit i in {0,1}. Each edge consumes
  that one bit, emits a finite binary word v, and obeys the exact identity
  H_end F_i=F_v H_start for F_1(z)=3z/2 and F_0(z)=(z+1)/2.
  No such transducer exists. This does not rule out an atlas restricted
  to H2 or the unit-gap alphabet, nor an atlas with other state slopes.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T21:00:00Z
updated: 2026-10-28T21:00:46Z
---

# No finite total binary atlas can have only contracting slopes

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4930_finite_total_contracting_atlas_obstruction/_proof|_proof]]: A total exact affine transducer with all state slopes strictly between zero and one is obstructed by its zero and one input cycles; restricted guarded alphabets remain outside the result.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent review or
formal verification is asserted.

## How to verify

Read the proof and, from the repository root, run the [[research/g2_original_source_carry/primitive_carry_bank/evidence/_index|exact retained evidence]]:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/primitive_carry_bank/evidence/main.py
```

Finite checks verify the displayed identities and witnesses; they do not
supply an unrestricted infinite continuation.

## Roadmap

The full-binary, total, all-contracting assertion is ruled out at author standing. Guarded and state-dependent original-source atlases remain live outside those hypotheses.
