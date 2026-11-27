---
name: theory/models_computation/source_elimination/L5283_equal_clock_capture_and_obstruction
title: "Equal-clock endpoint capture and its finite-clock obstruction"
desc: "An exact change-of-unit decoder gives a Collatz-equivalent capture condition, but no uniform finite clock suffices."
tags: []
sources: []
id: L5283
statement: "For a canonical original R=2^i*w and its actual length-L word W with odd count o and constant B, a length-L word V with odd count o_prime and constant B_prime gives a smaller canonical first-even endpoint at the same clock exactly when N=3^(i+o)*w+B-B_prime is positive and odd, t=v3(N)>o_prime, and Q=2^(t-o_prime)*N/3^t<R. Requiring such a finite pair for every R>8 is equivalent to Collatz, using the two terminal phases represented by ranks 2 and 8. Nevertheless for every H>=1 there are infinitely many canonical R with U=3^i*w=-1 mod2^H for which no smaller canonical endpoint meets at any clock L<=H. Pure-halving equal-clock capture is false already at R=8."
status: proved
tier: 0
depends_on: [L5273, L5281]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T09:12:49Z
---

# Equal-clock endpoint capture and its finite-clock obstruction

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5283_equal_clock_capture_and_obstruction/_proof|_proof]]: An exact change-of-unit decoder gives a Collatz-equivalent capture condition, but no uniform finite clock suffices.

***

The [proof](_proof.md) is author-recorded, tier 0. The stated
scope does not settle the universal smaller-source supplier or Collatz.

**Dependency roles.** [[theory/models_computation/source_elimination/L5273_fiber_parent_first_return/_index|L5273 supplies faithful canonical endpoints and the unique parent return]]; [[theory/models_computation/source_elimination/L5281_constant_fiber_rescheduling/_index|L5281 supplies the affine word decoder and exact native integrality]].

## Roadmap

The stated proposition is proved here. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/guarded_source_words|guarded-word argument]]
explains its role and the remaining unchanged-source coverage gap.

## Evidence

From the repository root run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/guarded_words/main.py

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/guarded_words/_index|The evidence scope]] distinguishes finite
witness checks from the written proofs for all parameters.
