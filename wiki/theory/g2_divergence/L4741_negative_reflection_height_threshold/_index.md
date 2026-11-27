---
name: theory/g2_divergence/L4741_negative_reflection_height_threshold
title: "Exact negative-reflection heights for the unit merger"
desc: "A complete positive-source catalog gives the least negative center needed to encode the extra word by whole or partial repetitions of a literal negative prefix."
tags: []
sources: []
id: L4741
statement: >-
  For the shortcut 3x+1 map, n=1567 reaches X=4465 in eight
  steps with six odd steps and price 729/256. Exactly the positive
  sources 703,937,1055,1249,1406,1407 reach X with strictly larger
  price. For each such source, split its path before the last six
  odd steps, with an odd intermediate state. This state is
  y=50165=2^5*n+21. To express its earlier word as w^r, where r>=1
  and w is a literal prefix of the negative source -u, u>0, the least
  possible u over all paid sources is 2^61-1055. Allowing w^r V with
  V a proper prefix of w lowers the least possible u to 2^58-1055.
  Both minima are attained by source 1055. These extrema concern this
  canonical earlier word and this endpoint, not arbitrary later mergers.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T05:00:00Z
updated: 2026-10-29T05:34:19Z
---

# Exact negative-reflection heights for the unit merger

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4741_negative_reflection_height_threshold/_proof|_proof]]: Positive affine forcing bounds every supplier; all possible periods of each extra word determine the exact least negative center.

***

The complete price is compared with the unchanged original 1567, including
all eight original steps. The finite source-height bound justifies the entire
source catalog, independently of inverse-tree depth or a center cutoff.
The known unit merger in L4736 is a calibration; the conclusion concerns
the exact representation heights of its full set of paid suppliers.

**Standing.** Author-recorded proof and exact computational evidence, tier 0.
No independent verification or target exclusion is asserted.

The [_proof.md](_proof.md) states the argument and its scope.
The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/ternary_selection/_index|source-selection sketch]] keeps the unproved ordinary-source
existence step separate from this claim.

## How to verify

Read the proof and run the [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/ternary_selection/evidence/_index|exact evidence with its declared finite domains]]
from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/ternary_selection/evidence/main.py
```

## Roadmap

The stated claim is closed at author scope. Coverage of a hypothetical
potential minimum and arbitrary divergent H2 remains open in the linked sketch.
