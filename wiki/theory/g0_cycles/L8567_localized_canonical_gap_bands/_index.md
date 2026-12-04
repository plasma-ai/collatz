---
name: theory/g0_cycles/L8567_localized_canonical_gap_bands
desc: "Elementary canonical H/120 decay and wider conditional regional and mixed-end bands."
tags: []
sources: []
id: L8567
statement: "Along the PS laws, the expected number of close canonical gaps supported in a single regional, peak or bottom-valley arc with active band [H,H+W], W<=floor(H/120), summed over H>=b0, is eventually at most C(b0+1)^12*2^(-b0/192). Assume additionally the qualified relative S-unit premise of L2324. The H/20 single-arc bound is C(b0+1)^12*2^(-b0/160). With ineffective onset, expected close counts also tend to zero in each of these classes: one monotone region or a peak arc of O(W+1) rows with W<=aH for any fixed a<2/3; mixed supports with h<=H<=C0*h and W<=a*h for fixed C0 and a<2/5; mixed supports with H>=theta*K and W<=aH for fixed theta>0 and a<2/3. Widths are nonnegative and H is the minimum active height. This does not cover all medium-height mixed supports or arbitrary widths."
status: proved
tier: 0
depends_on: ["L2317", "L2322", "L2324", "L2326", "L2327", "L2328", "L8560", "L8561", "L8563", "L2329"]
created: 2026-10-27T23:10:00Z
updated: 2026-10-27T23:12:53Z
---

# theory/g0_cycles/L8567_localized_canonical_gap_bands

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8567_localized_canonical_gap_bands/_proof|_proof]]: Elementary canonical H/120 decay and wider conditional regional and mixed-end bands.

***

Along the PS laws, the expected number of close canonical gaps supported in a single regional, peak or bottom-valley arc with active band [H,H+W], W<=floor(H/120), summed over H>=b0, is eventually at most C(b0+1)^12*2^(-b0/192). Assume additionally the qualified relative S-unit premise of L2324. The H/20 single-arc bound is C(b0+1)^12*2^(-b0/160). With ineffective onset, expected close counts also tend to zero in each of these classes: one monotone region or a peak arc of O(W+1) rows with W<=aH for any fixed a<2/3; mixed supports with h<=H<=C0*h and W<=a*h for fixed C0 and a<2/5; mixed supports with H>=theta*K and W<=aH for fixed theta>0 and a<2/3. Widths are nonnegative and H is the minimum active height. This does not cover all medium-height mixed supports or arbitrary widths.

[[theory/g0_cycles/L8567_localized_canonical_gap_bands/_proof|The author argument]] gives the definitions and deductions. The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/evidence/_index|finite exact evidence]] checks the stated witnesses and interfaces, not an asymptotic theorem.

Standing: author-recorded, tier 0. No independent verification or L526 conclusion is asserted. The conditional part retains the external qualification and ineffective onset of L2324.

## Roadmap

The stated argument is complete at author standing. The all-height, all-width canonical-gap estimate and integral cycle exclusion remain open in [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/_index|the end-to-end sketch]].

From the repository root, run the complete finite replay with:

```sh
uv run --no-sync python wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/evidence/main.py
```

Dependency roles: [[theory/g0_cycles/L2317_parity_separated_block_sources/_index|L2317 supplies the literal PS product law and height occupation]]; [[theory/g0_cycles/L2322_normalized_gap_reference/_index|L2322 supplies actual normalization and the integer alias alternative]]; [[theory/g0_cycles/L2324_sunit_canonical_gap_separation/_index|L2324 supplies the qualified relative S-unit premise and actual unit expansion]]; [[theory/g0_cycles/L2326_integer_content_cylinders/_index|L2326 supplies endpoint content identities and single-prime cylinder atoms]]; [[theory/g0_cycles/L2327_narrow_band_gap_tails/_index|L2327 supplies deterministic regional arcs and affine offset bounds]]; [[theory/g0_cycles/L2328_canonical_content_alternative/_index|L2328 supplies canonical shifted exceptions and ordinary leading-content bounds]]; [[theory/g0_cycles/L8560_global_canonical_content/_index|L8560 bounds formal constants and canonical binary leading content]]; [[theory/g0_cycles/L8561_actual_canonical_prime_tails/_index|L8561 supplies actual prime tails and simultaneous branch truncation]]; [[theory/g0_cycles/L8563_largest_height_gap_separation/_index|L8563 supplies the bounded peak reference and amplitude comparison]]; [[theory/g0_cycles/L2329_canonical_bottom_band_decay/_index|L2329 supplies the one-form probability assembly used in the localized band]].
