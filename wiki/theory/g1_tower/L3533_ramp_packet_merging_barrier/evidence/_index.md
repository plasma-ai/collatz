---
name: theory/g1_tower/L3533_ramp_packet_merging_barrier/evidence
desc: "Exact signed-subset, partition-span, coefficient-product, and positive-integer certificate checks for the ramp merging theorem."
tags: []
sources: []
created: 2026-10-26T20:44:35Z
updated: 2026-10-26T20:44:35Z
---

# theory/g1_tower/L3533_ramp_packet_merging_barrier/evidence

[[theory/g1_tower/L3533_ramp_packet_merging_barrier/_index|..]]

[[theory/g1_tower/L3533_ramp_packet_merging_barrier/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python wiki/theory/g1_tower/L3533_ramp_packet_merging_barrier/evidence/main.py`.
The checker uses the standard library and shared repository harness.
It checks every nonempty atom subset and every partition into at most
three groups for r=4,...,12, the exact rational tail bounds, all stated
minimum three-group products, and the modular certificates for one
positive integer realization at each r. It takes a few seconds and has
no reduced mode. Checks stay active under Python optimization.

The infinite lower bound is the argument in
[[theory/g1_tower/L3533_ramp_packet_merging_barrier/_proof|the proof]].
The finite checks test its identities and constants without replacing
that argument. This is author evidence, not independent verification.
