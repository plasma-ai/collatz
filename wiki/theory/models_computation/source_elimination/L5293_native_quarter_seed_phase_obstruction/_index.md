---
name: theory/models_computation/source_elimination/L5293_native_quarter_seed_phase_obstruction
title: "A native overlap seed with no equal-clock quarter meeting"
desc: "Opposite terminal phases exclude every equal-clock quarter-source completion for an explicit native seed, with clock-scoped payment comparisons."
tags: []
sources: []
id: L5293
statement: >-
  For the shifted shortcut 3x+1 map S(a)=3a/2 on even a and S(a)=(a+1)/2 on odd a, let R=32896=2^7*257, U=562059=3^7*257, and Q=8224=R/4 with endpoint V=62451=U/9. For every integer k>=0, S^k(U) differs from S^k(V): their first entries into the shifted terminal cycle are 3 at clocks 96 and 115 respectively. Hence no equal-length same-constant completion with final odd-count difference 2 exists for this original source. U has native seed EOEEEOE; no direct incoming canonical odd-fiber source of rank less than R meets any actual state at clocks 0 through 7. The first such direct payment is rank 13174 at clock 8. Odd-head normalization of the physical state at clock 6 instead gives rank 824 meeting at clock 12, not within the seed. Unequal clocks 37 and 56 give a quarter-source meeting at shifted 183, and source 2 gives a changed-constant meeting at clock 96.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:05:15Z
---

# A native overlap seed with no equal-clock quarter meeting

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5293_native_quarter_seed_phase_obstruction/_proof|_proof]]: Two exact terminal traces have opposite synchronous phases; literal source paths distinguish seven-letter meetings from later odd-head normalization.

***

The [proof](_proof.md) is author-recorded at tier 0. This is an obstruction
to one fixed quarter-source, equal-clock endpoint route. It does not exclude
other source units, other odd-count differences, unequal clocks, or arbitrary
legal inverse cuts. The seven-letter claim concerns direct incoming odd-fiber
meetings, not all normalizations that look beyond the selected clock.

**Consumer.**
[[theory/models_computation/source_elimination/L5292_exact_constant_fiber_decoder/_index|The exact fiber decoder]]
can decide any proposed completion clock, but cannot force a completion of
this seed: the fixed quarter never meets at equal clocks. This distinguishes
fixed-clock algebra from the occurrence question in the
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/interacting_words|interacting source-word argument]].

## Evidence

From the repository root run:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/interacting_words/main.py
```

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/interacting_words/_index|The shared evidence]]
regenerates both complete finite terminal traces, all native source guards,
and each stated meeting clock. The all-clock conclusion follows from the
deterministic phase argument, not from a finite failure census. No independent
verification or Lean formalization is claimed.

## Roadmap

The stated obstruction and literal repairs are established. A universal
smaller-source supplier must admit more freedom than this fixed equal-clock
quarter route; these later repairs add no earlier payment for the fixture.
