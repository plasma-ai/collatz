---
name: theory/models_computation/source_elimination/L12452_native_prefix_trit_transport
title: "Native prefix transport consumes fixed ternary precision"
desc: "Exact prefix transport loses the fixed twenty-four trits and supplies two conditional native payers without paying the unchanged fixtures."
tags: []
sources: []
id: L12452
statement: >-
  For the packet low cut H0=2^(N+2)-4, any native inverse prefix of length ell and e odd divisions has state H_W(j)=(2^ell*2^(N+2)+c)/3^e for a fixed integer c. If e<=24 and the prefix is native at one parameter, its divisibility guards are admitted at every 3-adic parameter and its image is one coset modulo 3^(24-e). If e>=24, its admitted parameter set is one cylinder modulo 3^(e-24), and on that cylinder the state is an isometric bijection onto Z_3. The retained 70- and 152-letter words pay ordinary canonical originals respectively on j=50979158216 modulo 3^24 and j=1052983426447385584074101291521132176 modulo 3^76, at source clock 34. They fail admission at letters 53 and 123 on their corresponding unchanged fixtures j_star and j_star+2^256.
status: proved
tier: 0
depends_on: [L12433, L12446]
created: 2026-10-30T02:00:00Z
updated: 2026-10-30T02:24:45Z
---

# Native prefix transport consumes fixed ternary precision

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12452_native_prefix_trit_transport/_proof|_proof]]: Exact prefix transport loses the fixed twenty-four trits and supplies two conditional native payers without paying the unchanged fixtures.

[[theory/models_computation/source_elimination/L12452_native_prefix_trit_transport/evidence/_index|evidence/]]: Reconstructs both exact prefix words, solves their full guards and prices, checks unchanged-fixture rejection and all four controls.

***

## Standing and scope

Author-recorded proof, tier 0. No independent adversarial review or formal
verification is claimed. The pointwise ordinary supplier and the full
Collatz conjecture remain open.

**Dependency roles.** [[theory/models_computation/source_elimination/L12433_exit_coalescence_payer/_index|L12433 supplies the native packet and its original price bounds]]. [[theory/models_computation/source_elimination/L12446_coupled_wait_geometry/_index|L12446 supplies full endpoint integrality implying native divisions]].

## Roadmap

There is no open obligation inside the stated scope. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/coupled_suffix_selection|coupled suffix argument]]
explains its role in ordinary selection and the remaining gaps.

## How to verify

Read the [proof](_proof.md) and run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12452_native_prefix_trit_transport/evidence/main.py
```

Reconstructs both exact prefix words, solves their full guards and prices, checks unchanged-fixture rejection and all four controls. Successful execution confers no independent verification tier.
