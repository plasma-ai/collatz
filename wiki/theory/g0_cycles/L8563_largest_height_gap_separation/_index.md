---
name: theory/g0_cycles/L8563_largest_height_gap_separation
desc: "Maximum-height amplitude bounds and conditional all-width separation when amplitude survives."
tags: []
sources: []
id: L8563
statement: "Use the literal PS law and the at-most-24-unit expansion with the actual canonical divisors, as defined in the linked conventions. Put J=max J_i, H=min active height, V=max(s_i+log2(3)t_i), B_u=max_i |u_i|B_i, and A equal to the largest full expansion term times x_peak/G before deletion. When every state is at least eight, A>=2^(J-V)/16, A>=B_u^2*2^H/32, (A/B_u)^2>=2^(J+H-V)/512, and |C_peak|<=384B_u. Assume additionally the precise qualified relative S-unit premise of L2324. If all active labels are in one monotone region or a peak arc of O(W+1) rows, or J>=theta0*K for fixed theta0>0, then for each fixed eta>0 every sufficiently high distinct close gap has V+2ell>(1-eta)J for every zero-subsum-free residual, where ell is minus log2 of its surviving largest-amplitude fraction. For every fixed d in [0,1/2), the expected number of close gaps in these geometries admitting ell<=dJ tends to zero. No width-to-minimum-height restriction is required; the conditional onset is ineffective."
status: proved
tier: 0
depends_on: ["L2317", "L2322", "L2324", "L8561", "L2327"]
created: 2026-10-27T23:10:00Z
updated: 2026-10-27T23:12:53Z
---

# theory/g0_cycles/L8563_largest_height_gap_separation

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8563_largest_height_gap_separation/_proof|_proof]]: Maximum-height amplitude bounds and conditional all-width separation when amplitude survives.

***

Use the literal PS law and the at-most-24-unit expansion with the actual canonical divisors, as defined in the linked conventions. Put J=max J_i, H=min active height, V=max(s_i+log2(3)t_i), B_u=max_i |u_i|B_i, and A equal to the largest full expansion term times x_peak/G before deletion. When every state is at least eight, A>=2^(J-V)/16, A>=B_u^2*2^H/32, (A/B_u)^2>=2^(J+H-V)/512, and |C_peak|<=384B_u. Assume additionally the precise qualified relative S-unit premise of L2324. If all active labels are in one monotone region or a peak arc of O(W+1) rows, or J>=theta0*K for fixed theta0>0, then for each fixed eta>0 every sufficiently high distinct close gap has V+2ell>(1-eta)J for every zero-subsum-free residual, where ell is minus log2 of its surviving largest-amplitude fraction. For every fixed d in [0,1/2), the expected number of close gaps in these geometries admitting ell<=dJ tends to zero. No width-to-minimum-height restriction is required; the conditional onset is ineffective.

[[theory/g0_cycles/L8563_largest_height_gap_separation/_proof|The author argument]] gives the definitions and deductions. The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/evidence/_index|finite exact evidence]] checks the stated witnesses and interfaces, not an asymptotic theorem.

Standing: author-recorded, tier 0. No independent verification or L526 conclusion is asserted. The conditional part retains the external qualification and ineffective onset of L2324.

## Roadmap

The stated argument is complete at author standing. The all-height, all-width canonical-gap estimate and integral cycle exclusion remain open in [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/_index|the end-to-end sketch]].

From the repository root, run the complete finite replay with:

```sh
uv run --no-sync python wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/evidence/main.py
```

Dependency roles: [[theory/g0_cycles/L2317_parity_separated_block_sources/_index|L2317 supplies the literal PS product law and height occupation]]; [[theory/g0_cycles/L2322_normalized_gap_reference/_index|L2322 supplies actual normalization and the integer alias alternative]]; [[theory/g0_cycles/L2324_sunit_canonical_gap_separation/_index|L2324 supplies the qualified relative S-unit premise and actual unit expansion]]; [[theory/g0_cycles/L8561_actual_canonical_prime_tails/_index|L8561 supplies actual prime tails and simultaneous branch truncation]]; [[theory/g0_cycles/L2327_narrow_band_gap_tails/_index|L2327 supplies deterministic regional arcs and affine offset bounds]].
