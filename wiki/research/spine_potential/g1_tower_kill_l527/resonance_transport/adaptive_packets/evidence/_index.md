---
name: research/spine_potential/g1_tower_kill_l527/resonance_transport/adaptive_packets/evidence
desc: "Deterministic exact support enumeration, integer realization certificates, ordered-loss optimization, and bounded construction controls."
tags: []
sources: []
created: 2026-10-26T20:40:00Z
updated: 2026-10-26T20:44:35Z
---

# research/spine_potential/g1_tower_kill_l527/resonance_transport/adaptive_packets/evidence

[[research/spine_potential/g1_tower_kill_l527/resonance_transport/adaptive_packets/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/resonance_transport/adaptive_packets/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/resonance_transport/adaptive_packets/evidence/main.py
```

The full deterministic run takes several minutes, uses integer and
rational arithmetic, and needs only the standard library and shared
repository evidence harness. It regenerates every input list and writes
disposable JSON only under ignored `output/`. No cached PASS result or
precomputed support list is consumed as an input. Modular certificates
avoid expanding extremely large positive integers.

The declared coverage is:

- All eight finite fixtures, exact prefix certificates, the shallow-word
  and rebased-height counterfamilies, repeated blocks and all 64 block
  partitions. Initial bounded construction scans retain their stated caps.
- Complete unshifted one/two-correction classes with every affordable
  envelope; complete strict-envelope shifted two-correction classes and
  exact wrapping exclusions for the eight fixtures.
- Complete strict-envelope three-correction classes and all suffix lists
  for the stated graphs. For the five-reset ramp, all forty affordable
  envelopes and the separate one/two-correction classes are exhausted.
- Full-support same-query graph optimization, the perturbed chain's
  discrete negative-gain exclusion, and a constructive width-five repair.
- The actual seed-seven bank, signed cyclic controls, and a separately
  bounded shifted-three search over 13,446,048 pairs.
- Every subset and every partition into at most three groups of the
  transported ramp atoms for r=4,...,12. The infinite merging assertion
  is proved in [[theory/g1_tower/L3533_ramp_packet_merging_barrier/_proof|L3533]],
  not inferred from this finite enumeration.

`--quick` checks the initial fixtures, exact quadratic-root enumeration,
signed merging inequalities, and displayed repairs. It omits the complete
three-correction searches and graph optima; it cannot certify those
absence or optimality statements. Checks use the shared `Checker` and
remain active under `python -O`. The internal check count is dominated
by arithmetic precondition guards and is not a measure of mathematical
coverage. This is author evidence, not independent verification.
