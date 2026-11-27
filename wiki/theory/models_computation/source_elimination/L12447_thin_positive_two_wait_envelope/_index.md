---
name: theory/models_computation/source_elimination/L12447_thin_positive_two_wait_envelope
title: "A thin positive two-wait packet envelope"
desc: "An exact necessary price yields a small positive guard envelope, without refuting coverage of all ordinary parameters."
tags: []
sources: []
id: L12447
statement: >-
  For the ordinary packet N=181549864782+188286357654*j, R=(2^(N+36)-452462283127)/3^23+1 and H0=2^(N+2)-4, no native E^r O^u E^s O^v with r>=0 and s,u,v>=1 pays R when r+s<=1500, even after final canonical O normalization. All ordinary payments by this language lie in an explicitly defined open 3-adic guard envelope of Haar measure less than 10^-1208. That envelope has positive measure: with r=2715579052, u=s=1, q=5431158124 and v=q-1, every nonnegative ordinary member of one 3-adic parameter cylinder of measure 3^(24-q) is a native payer after full finite canonical normalization. This bound neither excludes nor supplies any specified ordinary parameter, and does not refute all-ordinary coverage.
status: proved
tier: 0
depends_on: [L12433, L12446]
created: 2026-10-30T02:00:00Z
updated: 2026-10-30T02:24:45Z
---

# A thin positive two-wait packet envelope

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12447_thin_positive_two_wait_envelope/_proof|_proof]]: An exact necessary price yields a small positive guard envelope, without refuting coverage of all ordinary parameters.

[[theory/models_computation/source_elimination/L12447_thin_positive_two_wait_envelope/evidence/_index|evidence/]]: Exhausts the 1500-wait fixed-trit head, bounds the infinite tail by exact rationals, and verifies the deep positive guard parameters.

***

## Standing and scope

Author-recorded proof, tier 0. No independent adversarial review or formal
verification is claimed. The pointwise ordinary supplier and the full
Collatz conjecture remain open.

**Dependency roles.** [[theory/models_computation/source_elimination/L12433_exit_coalescence_payer/_index|L12433 supplies the native packet and its original price bounds]]. [[theory/models_computation/source_elimination/L12446_coupled_wait_geometry/_index|L12446 supplies valuation matching and the native two-wait formula]].

## Roadmap

There is no open obligation inside the stated scope. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/coupled_suffix_selection|coupled suffix argument]]
explains its role in ordinary selection and the remaining gaps.

## How to verify

Read the [proof](_proof.md) and run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12447_thin_positive_two_wait_envelope/evidence/main.py
```

Exhausts the 1500-wait fixed-trit head, bounds the infinite tail by exact rationals, and verifies the deep positive guard parameters. Successful execution confers no independent verification tier.
