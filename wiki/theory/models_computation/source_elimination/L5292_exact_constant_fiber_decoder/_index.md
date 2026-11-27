---
name: theory/models_computation/source_elimination/L5292_exact_constant_fiber_decoder
title: "A direct decoder for an exact affine-constant fiber"
desc: "Each prescribed length, odd count, and shifted affine constant admits at most one word, found by its unique binary residue."
tags: []
sources: []
id: L5292
statement: >-
  Let E(a)=(a+1)/2 and O(a)=3a/2, with E legal on odd integers and O on even integers. For every integer L>=0, B in Z, and h in {0,...,L}, at most one length-L word W has h letters O and affine form W(a)=(3^h*a+B)/2^L. Such a word exists exactly when the length-L native parity word from r_h=(-B*3^(-h) mod 2^L), 0<=r_h<2^L, has odd count h and constant B. Decoding all h takes O(L^2) integer arithmetic operations, without a bit-complexity bound. The residue is a formal decoder input; positive-source admissibility remains separate. The exact support at L=28, B=422849469 is {9,10,11,12}.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:05:15Z
---

# A direct decoder for an exact affine-constant fiber

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5292_exact_constant_fiber_decoder/_proof|_proof]]: The final integrality congruence forces every native branch and identifies the sole candidate for each odd count.

***

The [proof](_proof.md) is author-recorded at tier 0. It gives a complete
fixed-clock decoder, not an occurrence theorem for a prescribed positive
integer's orbit. The arithmetic-operation bound does not bound bit complexity.

**Relation to the supplier.**
[[theory/models_computation/source_elimination/L5281_constant_fiber_rescheduling/_index|L5281 explains how equal constants can supply a smaller source]].
The decoder decides the exact constant fiber at a chosen clock; it does not
show that any future clock has an improving word. Its length-28 calibration
contains the pair in
[[theory/models_computation/source_elimination/L5282_guarded_twelve_ancestor_payment/_index|L5282's native quarter-source payment]].
These are contextual applications, not premises of the decoder proof.

## Evidence

From the repository root run:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/interacting_words/main.py
```

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/interacting_words/_index|The shared evidence]]
checks all words through length eight and the exact length-28 fiber. The
general uniqueness and operation count are proved in the text. No independent
verification or Lean formalization is claimed.

## Roadmap

The stated decoder is complete. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/interacting_words|interacting source-word argument]]
still needs a supplier for each fixed original source; a complete decoder at
one clock does not discharge that obligation.
