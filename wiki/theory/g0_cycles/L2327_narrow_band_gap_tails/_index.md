---
name: theory/g0_cycles/L2327_narrow_band_gap_tails
desc: "Elementary close-gap decay for bounded integer vectors in narrow bottom or single-region height bands."
tags: []
sources: []
id: "L2327"
statement: "Along the PS upper-convergent product laws, put b=floor(log2(1/[3*(2^Lambda-1)])) and h=floor(log2 xmin). For W<=h/700, the expected number of ordered pairs of distinct integer coefficient vectors whose literal values are nonzero, each with at most four active labels and coefficients of magnitude at most 16*2^W, having combined active heights in [h,h+W] and distinct norms at distance below two is at most C*(b+1)^9*2^(-b/40), for sufficiently large periods. For one specified region and a band [H,H+W] with W<=H/700 the analogous bound is C*(H+1)^9*2^(-H/40); summing these regional bounds over H>=b preserves the first rate up to an absolute constant. This does not cover arbitrary mixed-region supports or wide bands."
status: "proved"
tier: 0
depends_on: ["L2317", "L2322", "L2326"]
created: "2026-10-27T20:10:00Z"
updated: 2026-10-27T20:15:13Z
---

# theory/g0_cycles/L2327_narrow_band_gap_tails

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2327_narrow_band_gap_tails/_proof|_proof]]: Elementary close-gap decay for bounded integer vectors in narrow bottom or single-region height bands.

***

Along the PS upper-convergent product laws, put b=floor(log2(1/[3*(2^Lambda-1)])) and h=floor(log2 xmin). For W<=h/700, the expected number of ordered pairs of distinct integer coefficient vectors whose literal values are nonzero, each with at most four active labels and coefficients of magnitude at most 16*2^W, having combined active heights in [h,h+W] and distinct norms at distance below two is at most C*(b+1)^9*2^(-b/40), for sufficiently large periods. For one specified region and a band [H,H+W] with W<=H/700 the analogous bound is C*(H+1)^9*2^(-H/40); summing these regional bounds over H>=b preserves the first rate up to an absolute constant. This does not cover arbitrary mixed-region supports or wide bands.

[[theory/g0_cycles/L2327_narrow_band_gap_tails/_proof|The author argument]] states the definitions and proof. The finite supporting checks are in [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/evidence/_index|the exact finite replay]].

Standing: author-recorded, tier 0. No independent verification, keystone, all-height barrier or L526 proof is claimed.

## Roadmap

The stated result is proved at author standing. The target-side gap is recorded in [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/_index|the complete local sketch]].
