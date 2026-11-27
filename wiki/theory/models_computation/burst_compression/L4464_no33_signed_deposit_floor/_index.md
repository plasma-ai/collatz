---
name: theory/models_computation/burst_compression/L4464_no33_signed_deposit_floor
title: "No-33 signed deposit floor"
desc: "An aperiodic bounded-depth subfamily has a fixed positive grouped-cost floor even after the signed shift."
tags: []
sources: []
id: L4464
statement: |
  For every nonempty word in depths {2,3} with no consecutive 3 entries, its
  signed P5 deposit E and binary length L satisfy abs(E)/2^L >= 61/2048, with
  equality for the word 323. Consequently every partition of such a word into
  m contiguous groups has full signed product at least (61/2048)^m for any
  ordinary positive odd integer source realizing that word with all
  intermediate and final coordinates odd.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T16:43:58Z
updated: 2026-10-27T16:43:58Z
---

# No-33 signed deposit floor

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4464_no33_signed_deposit_floor/_proof|_proof]]: The block maps 2 and 32 increase positive deposits after the short initial cases.

***

**Statement.** For every nonempty word in depths {2,3} with no consecutive 3 entries, its signed P5 deposit E and binary length L satisfy abs(E)/2^L >= 61/2048, with equality for the word 323. Consequently every partition of such a word into m contiguous groups has full signed product at least (61/2048)^m for any ordinary positive odd integer source realizing that word with all intermediate and final coordinates odd.

**Current verification record.** Author-recorded, tier 0. The complete argument is in [_proof.md](_proof.md). No independent review or formal verification is claimed.

**Evidence.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/evidence/_index|exact finite checks and their domain]]
retain ordinary positive realizers, full products and controls. They do not
prove an infinite-orbit assertion or independently verify the prose.

## Roadmap

The stated result has no unresolved mathematical step in the author argument; independent review remains absent.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/_index|whole implication and remaining gaps]] explain
what these results establish toward the bounded-depth divergence target.
