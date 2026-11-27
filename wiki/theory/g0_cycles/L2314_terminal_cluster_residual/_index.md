---
name: theory/g0_cycles/L2314_terminal_cluster_residual
desc: "A terminal cluster is either a nonstrict source-state multiple or has an explicit closing-row valuation residual."
tags: []
sources: []
id: "L2314"
statement: "On an L2312 source with closing row 3Y+1=2^D*X0 and X0>1, an integer form supported on the last ell rows before Y collapses as Z=(aY+b)/3^ell, with a,b integers. Put R=3b-a. If R=0, then Z=0 or N(Z)=strip23(a)*X0>=X0. If R!=0 and either a=0 or D+v2(a)>v2(R), then v2(Z)=v2(R). For C labels, coefficient supremum Mc and internal exponents at most two, |R|<=4*Mc*C*4^ell, so D>log2(4*Mc*C)+2ell suffices for the nonzero-residual valuation equality."
status: "proved"
tier: 0
depends_on: ["L2312"]
created: 2026-10-27T14:23:44Z
updated: 2026-10-27T14:25:36Z
---

# theory/g0_cycles/L2314_terminal_cluster_residual

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2314_terminal_cluster_residual/_proof|_proof]]: A terminal cluster is either a nonstrict source-state multiple or has an explicit closing-row valuation residual.

***

On an L2312 source with closing row 3Y+1=2^D*X0 and X0>1, an integer form supported on the last ell rows before Y collapses as Z=(aY+b)/3^ell, with a,b integers. Put R=3b-a. If R=0, then Z=0 or N(Z)=strip23(a)*X0>=X0. If R!=0 and either a=0 or D+v2(a)>v2(R), then v2(Z)=v2(R). For C labels, coefficient supremum Mc and internal exponents at most two, |R|<=4*Mc*C*4^ell, so D>log2(4*Mc*C)+2ell suffices for the nonzero-residual valuation equality.

**Dependency roles.** [[theory/g0_cycles/L2312_fixed_sum_block_sources/_index|L2312 supplies the literal closing row and source units at two and three]].

The [[theory/g0_cycles/L2314_terminal_cluster_residual/_proof|full author-recorded argument]] states the exceptions and exact hypotheses. The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/evidence/_index|shared exact replay]] checks the declared finite domains and retained counterexamples. Read its command and coverage before running it.

Standing: author-recorded, tier 0. No independent mathematical review or higher tier is claimed. No assertion here proves L526 or a global original-family selector.

## Roadmap

The stated result has no remaining author-proof obligation. Its uniform application is limited by the [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/remaining_links|partition, boundary, and norm-gap obligations]].
