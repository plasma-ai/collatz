---
name: theory/g0_cycles/L8562_whole_response_small_ball
desc: "Cyclic-closure response and a valid fixed-branch sparse-coin small-ball estimate."
tags: []
sources: []
id: L8562
statement: "For a fixed PS canonical gap recipe, signs and proposed branches, fix only its label-containing blocks. On a free interval of one block type the whole cyclic response coefficients have successive ratio 64/81 on the climb or 64/9 on descent. Call a block large when its coefficient magnitude times 3/8 on climb or 3/16 on descent is at least eight. Select every tenth large climb block, or every large descent block, in one interval, and let m be the largest selected count. The probability that the fixed linear expression lies in (-2,2), conditional on the label blocks, is at most 2^(-m). The event does not condition on branch realization. With L8561, all actual close canonical gaps with m>=(p+10)log2 K are absent with probability tending to one, for each fixed p>0."
status: proved
tier: 0
depends_on: ["L2317", "L2322", "L8561"]
created: 2026-10-27T23:10:00Z
updated: 2026-10-27T23:12:53Z
---

# theory/g0_cycles/L8562_whole_response_small_ball

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8562_whole_response_small_ball/_proof|_proof]]: Cyclic-closure response and a valid fixed-branch sparse-coin small-ball estimate.

***

For a fixed PS canonical gap recipe, signs and proposed branches, fix only its label-containing blocks. On a free interval of one block type the whole cyclic response coefficients have successive ratio 64/81 on the climb or 64/9 on descent. Call a block large when its coefficient magnitude times 3/8 on climb or 3/16 on descent is at least eight. Select every tenth large climb block, or every large descent block, in one interval, and let m be the largest selected count. The probability that the fixed linear expression lies in (-2,2), conditional on the label blocks, is at most 2^(-m). The event does not condition on branch realization. With L8561, all actual close canonical gaps with m>=(p+10)log2 K are absent with probability tending to one, for each fixed p>0.

[[theory/g0_cycles/L8562_whole_response_small_ball/_proof|The author argument]] gives the definitions and deductions. The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/evidence/_index|finite exact evidence]] checks the stated witnesses and interfaces, not an asymptotic theorem.

Standing: author-recorded, tier 0. No independent verification or L526 conclusion is asserted.

## Roadmap

The stated argument is complete at author standing. The all-height, all-width canonical-gap estimate and integral cycle exclusion remain open in [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/_index|the end-to-end sketch]].

From the repository root, run the complete finite replay with:

```sh
uv run --no-sync python wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/evidence/main.py
```

Dependency roles: [[theory/g0_cycles/L2317_parity_separated_block_sources/_index|L2317 supplies the literal PS product law and height occupation]]; [[theory/g0_cycles/L2322_normalized_gap_reference/_index|L2322 supplies actual normalization and the integer alias alternative]]; [[theory/g0_cycles/L8561_actual_canonical_prime_tails/_index|L8561 supplies actual prime tails and simultaneous branch truncation]].
