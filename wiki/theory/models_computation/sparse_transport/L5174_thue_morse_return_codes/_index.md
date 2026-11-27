---
name: theory/models_computation/sparse_transport/L5174_thue_morse_return_codes
title: "L5174: Irrational seeds for Thue-Morse return codes"
desc: "Pair balance reduces bounded aperiodic return codes to a Thue-Morse product; an explicit finite Pad\u00e9 identity excludes rational seeds."
tags: []
sources: []
id: L5174
statement: "For distinct integers a,b>=19 and t_n equal to the parity of the number of ones in the binary expansion of n, the L5172 seed of k_i=a+(b-a)t_(i-1) is irrational in Q_2. Every shifted tail and every code obtained by adding a finite prefix with centers at least 7 also has irrational seed. Hence no positive integer realizes any of these infinite closed-return codes."
status: proved
tier: 0
depends_on: ["L5172"]
created: 2026-10-27T00:29:33Z
updated: 2026-10-27T00:53:05Z
---

# L5174: Irrational seeds for Thue-Morse return codes

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5174_thue_morse_return_codes/_proof|_proof]]: Pair balance reduces bounded aperiodic return codes to a Thue-Morse product; an explicit finite Padé identity excludes rational seeds.

***

For distinct integers a,b>=19 and t_n equal to the parity of the number of ones in the binary expansion of n, the L5172 seed of k_i=a+(b-a)t_(i-1) is irrational in Q_2. Every shifted tail and every code obtained by adding a finite prefix with centers at least 7 also has irrational seed. Hence no positive integer realizes any of these infinite closed-return codes.

**Dependency roles.** [[theory/models_computation/sparse_transport/L5172_return_code_seed/_index|L5172 supplies the seed series and the positive-integer realization criterion]].

## Standing and verification

The [proof](_proof.md) is author-recorded, tier 0. No independent review
or formal verification is asserted. The mathematical argument and its exact
scope are retained in that proof. Finite checks are supplied by
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/codes/_index|the return-code evidence]], whose checks do not
establish the universal statements by themselves. From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/codes/main.py
```

## Roadmap

The stated proposition is proved at author standing. Its use and the
unresolved all-code and occupation estimates are set out in
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/return_code_arithmetic|the arithmetic of changing return codes]].
No convergence theorem or all-source occupation bound is claimed here.
