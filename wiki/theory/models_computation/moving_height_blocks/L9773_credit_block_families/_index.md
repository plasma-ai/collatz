---
name: theory/models_computation/moving_height_blocks/L9773_credit_block_families
desc: |
  L9773: Explicit unbounded native classes respectively pay and fail the first-block ternary-credit comparison.
tags: []
sources: []
id: L9773
statement: |
  For every odd h>=5, x=(2^(h+2)-5)/3 has height h, first-block word 2 followed by h-1 ones, endpoint 2*3^(h-1)-1 and Phi(B(x))/Phi(x)<243/256. For every odd k>=5, x=6*8^k-7 has height 3k+2, first-block word (2,1) repeated k times followed by three ones, endpoint (81*9^k-85)/4, and no smaller-Phi forward prefix anywhere in that block; Phi(B(x))/Phi(x) tends to infinity along this family. For odd k>=3, x=2^(2k)-1 has first-block word of 2k-1 ones followed by 4 and endpoint (9^k-1)/8>x; its endpoint Phi ratio also tends to infinity. These are first-block statements only.
status: proved
tier: 0
depends_on: [L9771]
created: 2026-10-28T21:00:00Z
updated: 2026-10-28T21:13:20Z
---

# theory/models_computation/moving_height_blocks/L9773_credit_block_families

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9773_credit_block_families/_proof|_proof]]: Explicit unbounded native classes respectively pay and fail the first-block ternary-credit comparison.

***

**Standing.** Author-recorded, tier 0. No independent verification is claimed.

## Roadmap

Use [[theory/models_computation/moving_height_blocks/L9771_ternary_credit_transfer/_index|L9771 for the credit and edge comparisons]]. Replay each symbolic native word with its actual integer height. The paid class and both unpaid classes delimit the first-block construction without asserting any later-boundary obstruction.

The [proof](_proof.md) supplies the argument, including its quantifiers
and limitations. The [[theory/models_computation/moving_height_blocks/evidence/_index|shared evidence]]
with `--credit-only` checks the exact finite obligations and parameter
examples. Finite panels do not replace the unbounded arguments.
