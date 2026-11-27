---
name: theory/models_computation/source_elimination/L13113_first_integer_reference_entry
title: "First ordinary integer of a fractional reference"
desc: "For a fixed ordinary source, every fractional payer reference first enters an integer at least10834; a negative reference needs denominator at least3^23."
tags: []
sources: []
id: "L13113"
statement: "For the positive ordinary exponent N=527+243*2^3940*t fixed by the explicit binary-lift residue in the proof, put X=2^N, n=(512X-1129)/729 and K=v3(X-2894)=7. For every positive integer q<n reaching 3^(N+s)-1 with s>=0, specialize its affine donor after the complete N+s reverse cut at X0=2894. This reference is noninteger with reduced denominator 3^e. Its first ordinary integer under the reference word is at least10834; if the reference is negative, then e>=23. The bound includes arbitrary word lengths, even counts and nonnegative power shifts."
status: "proved"
tier: 0
depends_on: ["L13112"]
created: "2026-10-30T07:48:05Z"
updated: 2026-10-30T08:04:30Z
---

# First ordinary integer of a fractional reference

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L13113_first_integer_reference_entry/_proof|_proof]]: The denominator cancellation identity fixes the ordinary suffix odd count, and a complete literal kernel gives the least admissible first integer.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent verification,
strictly weaker keystone, pillar result or Collatz solution is claimed.

**Dependency role.** [[theory/models_computation/source_elimination/L13112_complete_power_reference_bound/_index|The complete power-bank bound supplies the reverse cut and forces the reference to be fractional]].
The remaining proof uses exact denominator cancellation, a finite ordinary
entry kernel and the full native guard of the same prescribed source.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/power_reference_banks/fractional_repairs|The repair analysis tests complete one-block and fixed-periodic continuations without claiming a universal selector]].

## How to verify

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/power_reference_banks/evidence/main.py --group core
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/power_reference_banks/evidence/main.py --group entry
```

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/power_reference_banks/evidence/_index|The evidence owner describes the separate literal kernels and explicit ordinary input]].

## Roadmap

The stated necessary bound is complete at author standing. Higher fractional
denominators, longer changing words and later actual source cuts remain open.
