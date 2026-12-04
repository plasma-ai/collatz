---
name: theory/g0_cycles/L8598_conditional_bounded_strict_rarity
desc: "Conditional full bounded strict rarity on BOD from an explicit local S-unit premise."
tags: []
sources: ["evertse_1984_sums_of_s_units"]
id: "L8598"
statement: "Assume that for every epsilon>0 and 1<=n<=10 there is c_(epsilon,n)>0 such that nonzero signed pure 2,3-unit integers z_1,...,z_n with no nonempty zero subsum satisfy |sum z_j|_3 >= c_(epsilon,n) max_j |z_j|_3 (max_j |z_j|)^(-epsilon). Then, along the mixed one-drop (BOD) source sequence, with probability 1-o(1), no nonzero member of the original bounded enlargement is strict (N(T)<1). This includes every legal same-height anchor, inactive presentation labels, and actual combined primitive division. The onset is ineffective here. No canonical close-gap avoidance or integer-cycle exclusion follows by itself."
status: "proved"
tier: 0
depends_on: ["L8581", "L8587", "L8591", "L8593", "L8595", "L8597"]
created: "2026-10-28T08:30:00Z"
updated: 2026-10-28T08:34:06Z
---

# theory/g0_cycles/L8598_conditional_bounded_strict_rarity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8598_conditional_bounded_strict_rarity/_proof|_proof]]: Conditional full bounded-family rarity via local ternary content and an affine reset.

***

Assume that for every epsilon>0 and 1<=n<=10 there is c_(epsilon,n)>0 such that nonzero signed pure 2,3-unit integers z_1,...,z_n with no nonempty zero subsum satisfy |sum z_j|_3 >= c_(epsilon,n) max_j |z_j|_3 (max_j |z_j|)^(-epsilon). Then, along the mixed one-drop (BOD) source sequence, with probability 1-o(1), no nonzero member of the original bounded enlargement is strict (N(T)<1). This includes every legal same-height anchor, inactive presentation labels, and actual combined primitive division. The onset is ineffective here. No canonical close-gap avoidance or integer-cycle exclusion follows by itself.

[[theory/g0_cycles/L8598_conditional_bounded_strict_rarity/_proof|The conditional author argument]] gives the premise, every cluster case and its limitations.

Standing: author-recorded, tier 0; the external premise is qualified and the full deduction is not independently examined.

## Dependency roles

- [[theory/g0_cycles/L8581_mixed_one_drop_sources/_index|L8581 supplies the literal BOD law, deterministic growth and aligned norm alternative]].
- [[theory/g0_cycles/L8587_one_drop_ordinary_size/_index|L8587 supplies ordinary size with the genuine coefficient allowance]].
- [[theory/g0_cycles/L8591_single_gap_decoding/_index|L8591 supplies exact gap coefficients, residue decoding and fixed-window type averaging]].
- [[theory/g0_cycles/L8593_growing_nonclosing_support/_index|L8593 supplies the one-cluster nonclosing case]].
- [[theory/g0_cycles/L8595_short_closing_wrap_rarity/_index|L8595 supplies the one-cluster closing case]].
- [[theory/g0_cycles/L8597_pair_based_bounded_rarity/_index|L8597 supplies pair reductions, inactive anchors and the all-equal fallback]].

The explicit premise is the T={3} specialization of Evertse (1984),
Theorem 2, display (14), with K=Q and S={infinity,2,3}.
[[../library/evertse_1984_sums_of_s_units/_index|The source card]]
records claims checked and proof unverified. This is a distinct
specialization of the same display used by L2324; L2324 is not a
proof of the new premise. No source standing is increased.

## Roadmap

The stated conditional implication is author-recorded. Examination of its
source specialization, cluster exhaustion, reset denominator and fixed-window
conditioning remains outstanding. The premise is not proved here.
[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/single_gap/cluster_transfer/_index|The supplier sketch]] keeps B-G and uniform integral exclusion open.
