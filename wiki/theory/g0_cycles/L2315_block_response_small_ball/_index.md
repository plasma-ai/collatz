---
name: theory/g0_cycles/L2315_block_response_small_ball
desc: "Closed-source bit responses are geometric on unused arcs and give a conditional real small-ball bound."
tags: []
sources: []
id: "L2315"
statement: "For a fixed endpoint form Z=sum c_i*y_i on an L2312 source, with alpha=9/8, the affine difference on flipping bit r is alpha^(-1-r)/(4*(1-rho)) times [sum_(i>r)c_i*alpha^i+rho*sum_(i<=r)c_i*alpha^i]. On each unused arc the bracket is constant. Conditional on all other bits, m free bits ten blocks apart on a nonzero-response arc have pairwise sum separation greater than half the least response magnitude d_min; hence an interval of length at most d_min/2 has probability at most 2^(-m). Fixed norm-valuation branches admit this representation, but counting branches and a uniform amplitude bound are not supplied."
status: "proved"
tier: 0
depends_on: ["L2312", "L2311"]
created: 2026-10-27T14:23:44Z
updated: 2026-10-27T14:25:36Z
---

# theory/g0_cycles/L2315_block_response_small_ball

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2315_block_response_small_ball/_proof|_proof]]: Closed-source bit responses are geometric on unused arcs and give a conditional real small-ball bound.

***

For a fixed endpoint form Z=sum c_i*y_i on an L2312 source, with alpha=9/8, the affine difference on flipping bit r is alpha^(-1-r)/(4*(1-rho)) times [sum_(i>r)c_i*alpha^i+rho*sum_(i<=r)c_i*alpha^i]. On each unused arc the bracket is constant. Conditional on all other bits, m free bits ten blocks apart on a nonzero-response arc have pairwise sum separation greater than half the least response magnitude d_min; hence an interval of length at most d_min/2 has probability at most 2^(-m). Fixed norm-valuation branches admit this representation, but counting branches and a uniform amplitude bound are not supplied.

**Dependency roles.** [[theory/g0_cycles/L2312_fixed_sum_block_sources/_index|L2312 supplies the exact closed block source]]; [[theory/g0_cycles/L2311_local_norm_gap_avoidance/_index|L2311 supplies the constant normalized-gap parity argument]].

The [[theory/g0_cycles/L2315_block_response_small_ball/_proof|full author-recorded argument]] states the exceptions and exact hypotheses. The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/evidence/_index|shared exact replay]] checks the declared finite domains and retained counterexamples. Read its command and coverage before running it.

Standing: author-recorded, tier 0. No independent mathematical review or higher tier is claimed. No assertion here proves L526 or a global original-family selector.

## Roadmap

The stated result has no remaining author-proof obligation. Its uniform application is limited by the [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/remaining_links|partition, boundary, and norm-gap obligations]].
