---
name: theory/g0_cycles/L2312_fixed_sum_block_sources
desc: "Independent 12/21 blocks give literal fixed-sum sources, exact digit atoms, and bounded height occupation."
tags: []
sources: []
id: "L2312"
statement: "Let M independent fair bits choose exponent blocks 12 or 21, followed by zero or one exponent-one row and one closing exponent D>2, with K rows, exponent sum E and rho=3^K/2^E<1. Every bit word gives a positive primitive literal rational 3x+1 source. Endpoints obey y_(r+1)=(9*y_r+5+2*epsilon_r)/8; their maximum/minimum over bit words is at most 7/5. With m fresh whole blocks, every future residue mod 2^(3m) and every past residue mod 3^(2m) has probability at most 2^(-m). If all states exceed one, each height bin contains at most 30 free labels plus at most two tail labels, and a height band of width L has temporal span at most 12L+39 in the linear ordering that excludes the closing edge. Arbitrarily high minimum and proper-source probability tending to one can be arranged simultaneously."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-27T14:23:44Z
updated: 2026-10-27T14:25:36Z
---

# theory/g0_cycles/L2312_fixed_sum_block_sources

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2312_fixed_sum_block_sources/_proof|_proof]]: Independent 12/21 blocks give literal fixed-sum sources, exact digit atoms, and bounded height occupation.

***

Let M independent fair bits choose exponent blocks 12 or 21, followed by zero or one exponent-one row and one closing exponent D>2, with K rows, exponent sum E and rho=3^K/2^E<1. Every bit word gives a positive primitive literal rational 3x+1 source. Endpoints obey y_(r+1)=(9*y_r+5+2*epsilon_r)/8; their maximum/minimum over bit words is at most 7/5. With m fresh whole blocks, every future residue mod 2^(3m) and every past residue mod 3^(2m) has probability at most 2^(-m). If all states exceed one, each height bin contains at most 30 free labels plus at most two tail labels, and a height band of width L has temporal span at most 12L+39 in the linear ordering that excludes the closing edge. Arbitrarily high minimum and proper-source probability tending to one can be arranged simultaneously.

The [[theory/g0_cycles/L2312_fixed_sum_block_sources/_proof|full author-recorded argument]] states the exceptions and exact hypotheses. The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/evidence/_index|shared exact replay]] checks the declared finite domains and retained counterexamples. Read its command and coverage before running it.

Standing: author-recorded, tier 0. No independent mathematical review or higher tier is claimed. No assertion here proves L526 or a global original-family selector.

## Roadmap

The stated result has no remaining author-proof obligation. Its uniform application is limited by the [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/remaining_links|partition, boundary, and norm-gap obligations]].
