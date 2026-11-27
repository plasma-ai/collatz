---
name: theory/models_computation/L5823_dyadic_reset_spectrum
desc: A denominator rank computes every guarded dyadic reset-head weight, while explicit gaps and forced expanding branches rule out interval and greedy compressions.
tags: []
sources: []
id: L5823
statement: |
  On Z[1/2], let P(z)=4z+2, U(z)=4z/3 when z=0 mod 3,
  and V(z)=(2z-1)/3 when z=2 mod 3. Let D(z) be the
  set of U/V counts of guarded words ending at -1,
  stopped on their first integer value. Then D(-1)={0},
  D(a) is empty for every other integer a, and, at a
  noninteger z, D(z) is the union of D(P(z)), 1+D(U(z))
  when U is legal, and 1+D(V(z)) when V is legal.
  Each child has smaller reduced binary denominator
  exponent, so this recursion is finite and complete.
  Every successful head at reduced denominator 2^b has
  binary cost b. The spectrum need not be an interval:
  D(-8193/16384)={1,2,5,6}. If p(z)=(z-2)/4, the same
  spectrum holds at p^t(-8193/16384) for every t>=0.
  The legal U child of -21/32 has empty spectrum,
  whereas its P child has successful continuations.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T10:24:30Z
updated: 2026-10-27T10:24:30Z
---

# theory/models_computation/L5823_dyadic_reset_spectrum

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5823_dyadic_reset_spectrum/_proof|_proof]]: Exact denominator descent, independent forward descriptions, and persistent holes in the attainable reset costs.

[[theory/models_computation/L5823_dyadic_reset_spectrum/evidence/_index|evidence/]]: Independent forward enumeration checks dyadic spectra and extrema, and literal integer replay checks the retained large packet witnesses.

***

This gives a complete local head query for the optional reset mechanism in
[[theory/models_computation/L5820_packet_shadow_reset/_index|L5820]].
It removes a fixed head-length cutoff. It does not imply that a paying
reset exists: [[theory/models_computation/L5821_center_reset_obstruction/_index|L5821]]
excludes universal reset-only coverage at every depth.

The [[theory/models_computation/L5822_ranked_inverse_budget/_index|literal
inverse-budget query]] instead accepts an actual smaller integer at any
stage. The two queries have different ranks and different acceptance
conditions. Neither local rank controls the forward orbit selecting new
queries.

## Standing and evidence

Author-recorded proof, tier 0. Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L5823_dyadic_reset_spectrum/evidence/main.py
```

The evidence independently enumerates formal forward images, compares exact
spectra, and replays the finite witnesses. The infinite recurrence and the
infinite family of spectrum gaps follow from the written proof.

## Roadmap

The stated local recurrence and counterexamples have no remaining author
proof gap. The [[research/basin_section_rigidity/stateful_descent/_index|capture
sketch]] still requires a productive outer recursion for every original.
