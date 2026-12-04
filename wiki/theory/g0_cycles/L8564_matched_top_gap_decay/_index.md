---
name: theory/g0_cycles/L8564_matched_top_gap_decay
desc: "Elementary all-width control for matched highest-label cancellations with equal actual units."
tags: []
sources: []
id: L8564
statement: "On the PS law, let two original canonical forms share their highest label of height J=H+w, with four other distinct labels at heights H,H,H+d,H+d, where 0<d<w. Suppose those lower labels lie in one monotone region. Orient the common highest coefficients equally and suppose the actual signed normalizing units agree, u1=u2=u. Put V=-log2|u|. For H>=100000, a distinct close norm gap forces V>J-100001. The expected number of this matched-top close class, over all widths, tends to zero, with an eventual bound C*sum_(J>=b0)(J+1)^6*2^(-J/8000). This statement uses no external S-unit or linear-form premise."
status: proved
tier: 0
depends_on: ["L2317", "L2322", "L8561", "L2327"]
created: 2026-10-27T23:10:00Z
updated: 2026-10-27T23:12:53Z
---

# theory/g0_cycles/L8564_matched_top_gap_decay

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8564_matched_top_gap_decay/_proof|_proof]]: Elementary all-width control for matched highest-label cancellations with equal actual units.

***

On the PS law, let two original canonical forms share their highest label of height J=H+w, with four other distinct labels at heights H,H,H+d,H+d, where 0<d<w. Suppose those lower labels lie in one monotone region. Orient the common highest coefficients equally and suppose the actual signed normalizing units agree, u1=u2=u. Put V=-log2|u|. For H>=100000, a distinct close norm gap forces V>J-100001. The expected number of this matched-top close class, over all widths, tends to zero, with an eventual bound C*sum_(J>=b0)(J+1)^6*2^(-J/8000). This statement uses no external S-unit or linear-form premise.

[[theory/g0_cycles/L8564_matched_top_gap_decay/_proof|The author argument]] gives the definitions and deductions. The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/evidence/_index|finite exact evidence]] checks the stated witnesses and interfaces, not an asymptotic theorem.

Standing: author-recorded, tier 0. No independent verification or L526 conclusion is asserted.

## Roadmap

The stated argument is complete at author standing. The all-height, all-width canonical-gap estimate and integral cycle exclusion remain open in [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/_index|the end-to-end sketch]].

From the repository root, run the complete finite replay with:

```sh
uv run --no-sync python wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/evidence/main.py
```

Dependency roles: [[theory/g0_cycles/L2317_parity_separated_block_sources/_index|L2317 supplies the literal PS product law and height occupation]]; [[theory/g0_cycles/L2322_normalized_gap_reference/_index|L2322 supplies actual normalization and the integer alias alternative]]; [[theory/g0_cycles/L8561_actual_canonical_prime_tails/_index|L8561 supplies actual prime tails and simultaneous branch truncation]]; [[theory/g0_cycles/L2327_narrow_band_gap_tails/_index|L2327 supplies deterministic regional arcs and affine offset bounds]].
