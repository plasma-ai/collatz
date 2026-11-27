---
name: theory/models_computation/L9242_density_one_companion_capture
title: "Density-one capture from forced companions"
desc: "Fixed cylinders transfer Haar absorption to normalized even parameters and to odd ordinary originals."
tags: []
sources: []
id: "L9242"
statement: "For positive even h let A_h=(9^(2^h)-1)/2^(h+3), n_h=12*8^(2^h-1)-3, Z_h=3^(h+2)A_h-1 and Z_(h,1)=3^(h+1)A_h-1. The even h for which the forced paths from Z_h and Z_(h,1) admit equal-binary-clock prefixes with equal shadow numerator and companion ternary excess one have natural relative density one among the positive even integers. Every such h gives a literal co-orbit capture of n_h by the ordinary smaller donor 8^(2^h)-3. Also, the positive odd integers n whose S orbit meets the S orbit of (n-1)/2 have natural relative density one among the positive odd integers."
status: "proved"
depends_on: ["L9233", "L9238", "L9240", "L9241"]
tier: 0
created: 2026-10-28T06:45:00Z
updated: 2026-10-28T07:16:18Z
---

# Density-one capture from forced companions

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9242_density_one_companion_capture/_proof|_proof]]: Fix successful finite cylinders before transporting their measures to even parameters or odd ordinary originals.

***

Natural relative density means the proportion among even \(h\le X\)
tends to one as \(X\) tends to infinity. This is neither capture of
every \(h\) nor convergence of every captured original: a smaller donor
can still have an unresolved trajectory outside a strong-induction proof.

**Standing.** Author-recorded proof, tier 0, conditional only on the stated
author-recorded dependencies; no independent review or formal proof.

**Dependency roles.** The
[[theory/models_computation/L9240_haar_companion_absorption/_index|Haar absorption theorem]] supplies finite successful
cylinders with measure tending to one. The
[[theory/models_computation/L9233_exact_cofactor_centers/_index|exact cofactor limit]] supplies the parameter-to-residue
bijection at each fixed precision. The
[[theory/models_computation/L9241_normalized_companion_donors/_index|ordinary donor prefix]] converts each actual coincidence
to payment at any tail depth. The
[[theory/models_computation/L9238_zero_head_companions/_index|initial odd-run consumer]] supplies the half-size donor
for the second density assertion.

## How to verify

Read [_proof.md](_proof.md) and its three dependency proofs, particularly
the almost-sure recurrence argument. The [[research/cofactor_approximation/companion_dynamics/evidence/_index|finite evidence]] checks the residue bijections,
exact normalized prefixes and arithmetic comparisons. Finite samples alone
do not prove this density statement.

From the repository root:

```sh
uv run --no-sync python wiki/research/cofactor_approximation/companion_dynamics/evidence/main.py
```

## Roadmap

The [[theory/models_computation/L9243_normalized_terminal_comparison/_index|terminal-comparison problem]] keeps the exceptional
ordinary inputs explicit. Density zero is not an induction principle.
