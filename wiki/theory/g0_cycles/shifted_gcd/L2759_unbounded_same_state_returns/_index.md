---
name: theory/g0_cycles/shifted_gcd/L2759_unbounded_same_state_returns
title: "L2759: Unbounded same-state returns and the shifted valuation repair"
desc: "L2759: Unbounded same-state returns and the shifted valuation repair."
tags: []
sources: []
id: "L2759"
statement: "In the ordinary integer cell (delta,d)=(2,1), let S(4,32)=(u,256u-32). For every t>=11, every positive odd integer z with 3^t z=-1 modulo eight, and u=2^(t+5)z, the pair has its first subsequent strict crossing after t exact allowed rows on each path, with roles swapped, again at S(4,32) with parameter R_t(u)=3^t u/2^(t+8)+1/8. Every finite number of consecutive t=14 returns is realized by some positive ordinary input; both coordinates grow at each such return. No one positive ordinary input can repeat R_14 forever, since v2(588665u+524288) decreases by 22 per return. The maps R_t have different rational fixed points, so this common affine-center valuation does not extend to arbitrary switching."
status: "proved"
depends_on: []
tier: 0
lean: Collatz.L2759.claim
created: 2026-10-27T17:10:00Z
updated: 2026-11-23T20:33:20Z
---

# L2759: Unbounded same-state returns and the shifted valuation repair

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2759_unbounded_same_state_returns/_proof|_proof]]: Author-recorded argument for L2759.

***

Expansion occurs at the same state, ruling out a repair that merely weights that state's coordinate by a positive constant. The valuation repair handles a single return indefinitely, while mixed-return closure remains an ordinary divisibility question.

**Standing.** Author-recorded, tier 0. The declaration named in the `lean:`
field, `Collatz.L2759.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, and the tier stays as recorded.

The [complete argument](_proof.md) gives the exact hypotheses and scope.

**Evidence.** [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|The shared evidence]] states the retained inputs, replay command, checked domains and limitations. Computational checks do not settle an unbounded open assertion.

## Roadmap

The stated result is complete at author standing. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/closure_route|The closing sketch]] retains the separate all-level crossing and crossing-free obligations.
