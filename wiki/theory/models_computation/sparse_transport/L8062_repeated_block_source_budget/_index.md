---
name: theory/models_computation/sparse_transport/L8062_repeated_block_source_budget
title: "L8062: Repeated expanding blocks spend original arithmetic height"
desc: "A centered divisibility identity bounds every square in an actual reserve-nine/ten A path and excludes the Thue-Morse code."
tags: []
sources: []
id: "L8062"
statement: "Let z_0,z_1,... be a positive integer path of actual A phases G_r(z)=3^(2r+1)z/2^(3r+3)+1/8 with reserves r in {9,10}. If a reserve block of length m repeats twice starting at index j, with 89m-j>=0, then (z_0+2)^3>2^(89m-j). Hence no such infinite integer path has reserves r_i=9+parity(binary digit sum of i). If z_0 follows the initial A phase of an original n in P*, every such square also gives (n+8)^3>2^(89m-j)."
status: "proved"
tier: 0
depends_on: ["L8060", "L8061"]
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T15:40:31Z
---

# L8062: Repeated expanding blocks spend original arithmetic height

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L8062_repeated_block_source_budget/_proof|_proof]]: A centered divisibility identity bounds every square in an actual reserve-nine/ten A path and excludes the Thue-Morse code.

***

Let z_0,z_1,... be a positive integer path of actual A phases G_r(z)=3^(2r+1)z/2^(3r+3)+1/8 with reserves r in {9,10}. If a reserve block of length m repeats twice starting at index j, with 89m-j>=0, then (z_0+2)^3>2^(89m-j). Hence no such infinite integer path has reserves r_i=9+parity(binary digit sum of i). If z_0 follows the initial A phase of an original n in P*, every such square also gives (n+8)^3>2^(89m-j).

## Conventions and scope

Indices j start at the first later section z_0. A repeated code is required along actual integral phases, not just in an unrestricted symbolic word. This theorem does not cover arbitrary binary reserve sequences or their positive exits.

**Dependency roles.** [[theory/models_computation/sparse_transport/L8060_mixed_renewal_source_diagonal/_index|L8060 supplies exact integer A phases and complete original words]]; [[theory/models_computation/sparse_transport/L8061_marked_progression_full_transport/_index|L8061 supplies P* and the unchanged original-to-section height bound]].

## Standing and verification

The [proof](_proof.md) is author-recorded at tier 0. No independent review, formal verification or proof of the full conjecture is asserted. [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/arithmetic/_index|The exact arithmetic evidence retains the finite witnesses and reconstructs their original sources]].

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/arithmetic/main.py
```

## Roadmap

The stated proof is complete at author standing. [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/arithmetic_transport|The full transport sketch distinguishes these restricted estimates from the open positive exit occupation]].
