---
name: theory/g0_cycles/L2328_canonical_content_alternative
desc: "Canonical constant-piece classification and coefficient-sensitive prime content with explicit exceptions."
tags: []
sources: []
id: "L2328"
statement: "Let T be an original primitive canonical form on a PS source with xmin>=1 and at least two descent blocks, and let b=max(1,ceil(log2 B)), where B is its actual coefficient bound. On every once-unrolled support arc, either its leading coefficient is zero and T is an integer, or a proper constant pair is the signed literal exponent-one vector (-3,2) and T=+/-(x_k+1), or its nonzero cleared leading integer R2 obeys v2(R2)<=6*b+8 and log2(3)*v3(R2)<=7*b+32. At every PS label v2(x_i+1)<=7 and v3(x_i+1)<=9. In the zero-leading case, a nonzero T with active heights in [h,h+W], h=floor(log2 xmin), has v2(T)+log2(3)*v3(T)<=W+b+10. The constant-piece classification holds on every positive literal 3x+1 source with all states at least one; the valuation bounds use the PS law."
status: "proved"
tier: 0
depends_on: ["L2317", "L2322", "L2326"]
created: "2026-10-27T20:10:00Z"
updated: 2026-10-27T20:15:13Z
---

# theory/g0_cycles/L2328_canonical_content_alternative

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2328_canonical_content_alternative/_proof|_proof]]: Canonical constant-piece classification and coefficient-sensitive prime content with explicit exceptions.

***

Let T be an original primitive canonical form on a PS source with xmin>=1 and at least two descent blocks, and let b=max(1,ceil(log2 B)), where B is its actual coefficient bound. On every once-unrolled support arc, either its leading coefficient is zero and T is an integer, or a proper constant pair is the signed literal exponent-one vector (-3,2) and T=+/-(x_k+1), or its nonzero cleared leading integer R2 obeys v2(R2)<=6*b+8 and log2(3)*v3(R2)<=7*b+32. At every PS label v2(x_i+1)<=7 and v3(x_i+1)<=9. In the zero-leading case, a nonzero T with active heights in [h,h+W], h=floor(log2 xmin), has v2(T)+log2(3)*v3(T)<=W+b+10. The constant-piece classification holds on every positive literal 3x+1 source with all states at least one; the valuation bounds use the PS law.

[[theory/g0_cycles/L2328_canonical_content_alternative/_proof|The author argument]] states the definitions and proof. The finite supporting checks are in [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/evidence/_index|the exact finite replay]].

Standing: author-recorded, tier 0. No independent verification, keystone, all-height barrier or L526 proof is claimed.

## Roadmap

The stated result is proved at author standing. The target-side gap is recorded in [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/_index|the complete local sketch]].
