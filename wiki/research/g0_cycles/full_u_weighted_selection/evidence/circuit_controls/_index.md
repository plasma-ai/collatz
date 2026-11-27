---
name: research/g0_cycles/full_u_weighted_selection/evidence/circuit_controls
desc: "Exact block-lattice, local CRT, finite-threshold and compressed large-minimum context certificates."
tags: []
sources: []
created: 2026-10-29T02:45:00Z
updated: 2026-10-29T02:53:06Z
---

# research/g0_cycles/full_u_weighted_selection/evidence/circuit_controls

[[research/g0_cycles/full_u_weighted_selection/evidence/_index|..]]

[[research/g0_cycles/full_u_weighted_selection/evidence/circuit_controls/main.py|main.py]]: ...

***

From the repository root run:

    uv run --no-sync python -O wiki/research/g0_cycles/full_u_weighted_selection/evidence/circuit_controls/main.py

The full check uses gmpy2 exact integers/rationals and the repository
Checker/parser, takes less than a minute and 1 GiB, and writes nothing.
Its failure checks remain active under optimization. There is no source
census and no independent verification claim.

The exact mathematical certificates in assets/certificates.json contain
the physical V state class, a finite local CRT window and three ordinary
representatives, three rational two-circuit identities, the threshold's
Farey endpoints, and two compressed full-U source specifications. All
used constants, enclosures and comparisons are recomputed; stored verdict
strings are never accepted as proof.

It also exhausts the restricted common factor $(S+d)/2^k$ on the forced
ordinary S class, using the proved finite shift and denominator bounds.
It retains only the resulting exact obstruction, not the larger discovery
search that found the explicit factors in L11059.

The checker constructs a positive rational series enclosure for log(2)
and log(3), certifies every used continued-fraction digit, and checks the
one-sided Farey decisions exactly. It never expands the enormous source
words or computes their full closed numerators. The compressed recurrences
and elementary inequalities in
[the source-control account](../../discriminating_controls.md) prove
their stated minima, occupancy and all-root majorants.

The [block-lattice account](../../circuits.md) states the physical
congruence, the local-only scope of the CRT realizers and the conditional
two-circuit exclusion. The finite threshold itself is
[[theory/g0_cycles/L11061_block_context_threshold/_index|L11061, whose proof consumes only the elementary minimum and occupancy inputs]].
The driver checks constants in the conditional argument; it does not
establish the external minimum upper premise.
