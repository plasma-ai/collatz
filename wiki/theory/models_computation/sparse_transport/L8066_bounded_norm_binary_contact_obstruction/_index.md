---
name: theory/models_computation/sparse_transport/L8066_bounded_norm_binary_contact_obstruction
title: "L8066: A fixed denominator norm cannot cover all binary words"
desc: "Finite-prefix counting produces binary words with no bounded-norm contact at every sufficiently large order; it makes no infinite integer realization claim."
tags: []
sources: []
id: "L8066"
statement: "For every fixed positive integer H there is an infinite binary series F(X) and an r_0 such that for every r>=r_0 no nonzero integer polynomial Q of degree at most 2r and norm ||Q||_1<=H has a polynomial P of degree at most 2r with QF-P of order at least 3r+1. At r=8, H=3 the explicit word 1100110011100010110101110 already has no such contact. Every finite binary word in the balanced-pair language still has complete positive originals by L8060; no single positive original realizing the infinite counterword is asserted."
status: "proved"
tier: 0
depends_on: ["L8060"]
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T15:40:31Z
---

# L8066: A fixed denominator norm cannot cover all binary words

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L8066_bounded_norm_binary_contact_obstruction/_proof|_proof]]: Finite-prefix counting produces binary words with no bounded-norm contact at every sufficiently large order; it makes no infinite integer realization claim.

***

For every fixed positive integer H there is an infinite binary series F(X) and an r_0 such that for every r>=r_0 no nonzero integer polynomial Q of degree at most 2r and norm ||Q||_1<=H has a polynomial P of degree at most 2r with QF-P of order at least 3r+1. At r=8, H=3 the explicit word 1100110011100010110101110 already has no such contact. Every finite binary word in the balanced-pair language still has complete positive originals by L8060; no single positive original realizing the infinite counterword is asserted.

## Conventions and scope

The quantified obstruction concerns arbitrary binary words. Additional constraints from one actual infinite positive integer continuation could select a smaller class and are not excluded by the count. The displayed finite obstruction is checked by enumerating all 3553 primitive sign-normalized integer denominators of degree at most 16 and norm at most 3.

**Dependency roles.** [[theory/models_computation/sparse_transport/L8060_mixed_renewal_source_diagonal/_index|L8060 supplies only the finite positive original realization; the counting obstruction is self-contained]].

## Standing and verification

The [proof](_proof.md) is author-recorded at tier 0. No independent review, formal verification or proof of the full conjecture is asserted. [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/arithmetic/_index|The exact arithmetic evidence retains the finite witnesses and reconstructs their original sources]].

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/arithmetic/main.py
```

## Roadmap

The stated proof is complete at author standing. [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/arithmetic_transport|The full transport sketch distinguishes these restricted estimates from the open positive exit occupation]].
