---
name: theory/models_computation/source_elimination/L13055_later_cut_power_factorization
title: "Later-cut factorization with arbitrary odd work"
desc: "A bounded even budget forces every affordable later merger through a complete power-exit fiber; exact banks exclude a fixed long source prefix at26 spare even steps."
tags: []
sources: []
id: "L13055"
statement: "Let N>=1, r>=1 and D>=0 be integers, set S_N=3^N-1, and let its native length-r word have odd count a and shifted affine constant C. If N>=3D+8r+10, every positive integer q<2^N reaching T^r(S_N) with at most D even letters and arbitrary odd work reaches S_(N+a-o) after exactly r reverse letters, whose odd count o lies in the complete fiber F_r(C). Thus the old-price bank is exactly the union of banks at those power exits with residual even budget D-r+o. For the fixed positive ordinary parameter defined in the proof with h=3500 and t=8 modulo 9, no q<n merges anywhere through source clock N+7509 using at most 26 more even letters than the source has used there."
status: "proved"
tier: 0
depends_on: ["L5281"]
created: "2026-10-30T04:28:42Z"
updated: 2026-10-30T04:31:44Z
---

# Later-cut factorization with arbitrary odd work

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L13055_later_cut_power_factorization/_proof|_proof]]: A bounded even budget forces every affordable later merger through a complete power-exit fiber; exact banks exclude a fixed long source prefix at26 spare even steps.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent
verification, strictly weaker keystone classification or Collatz solution
is claimed.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/ordinary_bank_reductions/_index|The original-bank research sketch states the role of this result and the remaining pointwise selection gap]].

**Dependency roles.** [[theory/models_computation/source_elimination/L5281_constant_fiber_rescheduling/_index|L5281 supplies the complete constant fiber, its unique word at each odd count, and its native binary guard]].

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/ordinary_bank_reductions/evidence/main.py --group late
```

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/ordinary_bank_reductions/evidence/_index|The evidence owner states the exact inputs, arithmetic, finite reductions and limits]].
The unbounded conclusions use the written proof, not finite extrapolation.

## Roadmap

The stated proposition is complete at author standing. Universal acquisition
of a native originally cheaper merger remains open on the linked sketch.
