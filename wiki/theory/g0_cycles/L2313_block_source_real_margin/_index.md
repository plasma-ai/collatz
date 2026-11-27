---
name: theory/g0_cycles/L2313_block_source_real_margin
desc: "High original bounded forms on the fixed-sum block model have a uniform real margin after cluster-content removal."
tags: []
sources: []
id: "L2313"
statement: "On an L2312 fixed-sum block source with all states greater than one, let Z be an ordinary pair, an original canonical triangle, or an original same-height pair-plus-triangle with a shared label and nonzero coprime multipliers of absolute value at most three, after actual combined primitive coefficient division. If every active label has floor-log2 height at least 12001, there is the literal temporal cluster partition specified in the proof for which Z is an integer formal constant, or |Z|/(2^s2*3^s3)>=2^(h_max-12000), where s2,s3 are the L2310 contents of that partition. Thus nonconstant cases in this scope cannot be evaluated zeros. This is a real-margin theorem, not a norm lower bound."
status: "proved"
tier: 0
depends_on: ["L2310", "L2312"]
created: 2026-10-27T14:23:44Z
updated: 2026-10-27T14:25:36Z
---

# theory/g0_cycles/L2313_block_source_real_margin

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2313_block_source_real_margin/_proof|_proof]]: High original bounded forms on the fixed-sum block model have a uniform real margin after cluster-content removal.

***

On an L2312 fixed-sum block source with all states greater than one, let Z be an ordinary pair, an original canonical triangle, or an original same-height pair-plus-triangle with a shared label and nonzero coprime multipliers of absolute value at most three, after actual combined primitive coefficient division. If every active label has floor-log2 height at least 12001, there is the literal temporal cluster partition specified in the proof for which Z is an integer formal constant, or |Z|/(2^s2*3^s3)>=2^(h_max-12000), where s2,s3 are the L2310 contents of that partition. Thus nonconstant cases in this scope cannot be evaluated zeros. This is a real-margin theorem, not a norm lower bound.

**Dependency roles.** [[theory/g0_cycles/L2310_cluster_content_reduction/_index|L2310 supplies cluster content and the single-window margin]]; [[theory/g0_cycles/L2312_fixed_sum_block_sources/_index|L2312 supplies the block source and temporal localization]].

The [[theory/g0_cycles/L2313_block_source_real_margin/_proof|full author-recorded argument]] states the exceptions and exact hypotheses. The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/evidence/_index|shared exact replay]] checks the declared finite domains and retained counterexamples. Read its command and coverage before running it.

Standing: author-recorded, tier 0. No independent mathematical review or higher tier is claimed. No assertion here proves L526 or a global original-family selector.

## Roadmap

The stated result has no remaining author-proof obligation. Its uniform application is limited by the [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/remaining_links|partition, boundary, and norm-gap obligations]].
