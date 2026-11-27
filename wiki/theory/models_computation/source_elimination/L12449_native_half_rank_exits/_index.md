---
name: theory/models_computation/source_elimination/L12449_native_half_rank_exits
title: "Native exits of actual half-rank companions"
desc: "Full-divisor half-rank prefixes give a positive-center exit and a complete exponent bound for every early negative-cycle companion."
tags: []
sources: []
id: L12449
statement: >-
  For the ordinary packet of L12433, Q=R/2 is canonical and its head Q-1 reaches 3^(N/2+4)+2 at full clock N+35. For 0<=s,t<=N/6-4, T^s(3^(2N/3+2)-10) is unequal to T^t(3^(N/2+4)+2). More generally let Q=R/2+delta be positive canonical and below R, with delta even. If the rational shadow b_delta=-(C0+D)/(2D)+delta first reaches -5 at length ell<=N+35 with a odd letters, then T^(N+35)(Q-1)=3^(A+k)-h, where r=(35-ell) mod 3, h=(5,7,10)[r] and k=a-25+2*(35-ell-r)/3+r. Every such companion has k<=-4, including offsets depending on N. Later shadow entry is not covered.
status: proved
tier: 0
depends_on: [L12433]
created: 2026-10-30T02:00:00Z
updated: 2026-10-30T02:24:45Z
---

# Native exits of actual half-rank companions

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12449_native_half_rank_exits/_proof|_proof]]: Full-divisor half-rank prefixes give a positive-center exit and a complete exponent bound for every early negative-cycle companion.

[[theory/models_computation/source_elimination/L12449_native_half_rank_exits/evidence/_index|evidence/]]: Replays the full half-rank entrance, positive-center transport, six retunings and the entire 38619-offset height-reduced certificate, with complete controls.

***

## Standing and scope

Author-recorded proof, tier 0. No independent adversarial review or formal
verification is claimed. The pointwise ordinary supplier and the full
Collatz conjecture remain open.

**Dependency roles.** [[theory/models_computation/source_elimination/L12433_exit_coalescence_payer/_index|L12433 supplies the native packet and its original price bounds]].

## Roadmap

There is no open obligation inside the stated scope. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/coupled_suffix_selection|coupled suffix argument]]
explains its role in ordinary selection and the remaining gaps.

## How to verify

Read the [proof](_proof.md) and run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12449_native_half_rank_exits/evidence/main.py
```

Replays the full half-rank entrance, positive-center transport, six retunings and the entire 38619-offset height-reduced certificate, with complete controls. Successful execution confers no independent verification tier.
