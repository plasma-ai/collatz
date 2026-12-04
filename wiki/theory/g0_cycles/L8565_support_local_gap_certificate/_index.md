---
name: theory/g0_cycles/L8565_support_local_gap_certificate
desc: "A whole product cylinder refutes a support-local certificate for quiet close gaps."
tags: []
sources: []
id: L8565
statement: "Every distinct close original-canonical norm gap on a literal PS source, whose whole cyclic response has no usable large block in the sense of L8562, supplies either a strict ordinary pair or a strict original canonical triangle using only labels in that gap support."
status: refuted
tier: 0
depends_on: ["L2317", "L2322", "L8562"]
created: 2026-10-27T23:10:00Z
updated: 2026-10-27T23:12:53Z
---

# theory/g0_cycles/L8565_support_local_gap_certificate

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8565_support_local_gap_certificate/_refutation|_refutation]]: A whole product cylinder refutes a support-local certificate for quiet close gaps.

***

Every distinct close original-canonical norm gap on a literal PS source, whose whole cyclic response has no usable large block in the sense of L8562, supplies either a strict ordinary pair or a strict original canonical triangle using only labels in that gap support.

[[theory/g0_cycles/L8565_support_local_gap_certificate/_refutation|The author argument]] gives the definitions and deductions. The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/evidence/_index|finite exact evidence]] checks the stated witnesses and interfaces, not an asymptotic theorem.

Standing: author-recorded, tier 0. No independent verification or L526 conclusion is asserted.

## Roadmap

The stated counterexample is complete. The all-height, all-width canonical-gap estimate and integral cycle exclusion remain open in [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/_index|the end-to-end sketch]].

From the repository root, run the complete finite replay with:

```sh
uv run --no-sync python wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/evidence/main.py
```

Dependency roles: [[theory/g0_cycles/L2317_parity_separated_block_sources/_index|L2317 supplies the literal PS product law and height occupation]]; [[theory/g0_cycles/L2322_normalized_gap_reference/_index|L2322 supplies actual normalization and the integer alias alternative]]; [[theory/g0_cycles/L8562_whole_response_small_ball/_index|L8562 defines and bounds the whole cyclic response coins]].
