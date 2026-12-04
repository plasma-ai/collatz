---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/evidence
title: "Exact evidence for full height transport"
desc: "Reconstructs the full-modulus dictionary, complete two-phase classes, native carry and signed witnesses, finite positive-cone exclusions, and scoped arithmetic counterexamples."
created: 2026-10-28T06:45:34Z
updated: 2026-10-28T06:45:34Z
---

# Exact evidence for full height transport

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/_index|..]]

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/evidence/main.py

The default run performs every retained check. `--details` prints the
reconstructed witness specifications; it reads no saved success output.
Exact inputs are embedded in `util/certificates.py`, and
`util/arithmetic.py` implements finite words, full height vectors,
literal decoding, phase-divisor selection and exact linear solves.
The arithmetic is integer or Fraction; the polynomial-limit leg also
uses the repository's SymPy dependency for exact resultants and
irreducibility. Expected runtime is seconds to a few minutes.

The coverage is all nonzero words of lengths 2 through 11 at m=3,5
for the modular dictionary, all positive two-phase weights on twelve
specified native source fixtures, two explicit threefold carry inputs,
all compatible smaller cycles in the complete bounded graphs at
offsets 13,71,10289, every corresponding signed quotient and native
cap, and the formal factor and shared-prime counterexamples. The
polynomial-limit and crossover legs retain their exact finite domains.

Every failed obligation exits nonzero, including under Python -O.
These are author checks. The infinite transport theorems require the
written proofs; no finite test proves a universal unit-source supplier.
