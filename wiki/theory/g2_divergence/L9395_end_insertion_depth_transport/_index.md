---
name: theory/g2_divergence/L9395_end_insertion_depth_transport
title: "Insertions near either end of an odd run transfer the full envelope"
desc: "An eventual bound on the distance of each inserted odd clock from either end of its output run implies a sharp additive full-depth comparison."
tags: []
sources: []
id: L9395
statement: |
  Let x_t and y_t be positive integer shortcut Collatz orbits.
  Let d_x(t)=v2(x_t+1), D_x(t)=max_{s>=0}(3d_x(t+s)-2s),
  and similarly for y. At an odd output clock let a_y(t) be
  the number of consecutive output odd clocks immediately before t.
  If, for a fixed integer H>=0, every sufficiently late insertion
  (x_t even, y_t odd) satisfies min(a_y(t)+1,d_y(t))<=H,
  then D_y(t)<=D_x(t)+8H for every sufficiently large t.
  Consequently H2 transfers from x to y. The constant 8 is sharp
  for arbitrary finite binary tapes followed by all zeros; sharpness
  on ordinary positive Collatz pairs is not asserted.
status: proved
tier: 0
depends_on: [L4506]
created: 2026-10-28T13:45:00Z
updated: 2026-10-28T14:06:10Z
---

# Insertions near either end of an odd run transfer the full envelope

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9395_end_insertion_depth_transport/_proof|_proof]]: The interior of a long output odd run is a source odd run; shifting its start costs at most eight times the endpoint allowance.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md)
has no independent examination or Lean warrant.

**Dependency role.**
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506 supplies finite full envelopes and their equivalence to H2]].
This is a conditional consumer, not a selection of a smaller output.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/paid_carry|The paid carry construction states the missing eventual guard]].

## Roadmap

The stated consumer is proved. Constructing its guard on one proper
ordinary output, together with a cofinal amplitude comparison, remains open.
The shared
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/evidence/_index|evidence replays the finite sharpness controls and complete ordinary witnesses]].
