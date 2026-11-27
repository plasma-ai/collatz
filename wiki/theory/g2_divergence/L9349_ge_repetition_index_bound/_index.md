---
name: theory/g2_divergence/L9349_ge_repetition_index_bound
title: "Repetition bounds with the center offset retained"
desc: "Equal past and future GE factors give joint 243- and 128-divisibility, but the growth index cancels the apparent gain over the one-sided complexity bound."
tags: []
sources: []
id: L9349
statement: |
  Let (x_j) for j>=0 be an infinite positive integer sequence obeying
  128*x_(j+1)=243*x_j+c_(b_j), with b_j in {0,1}, c_0=287
  and c_1=251. Put R=243/128 and C=x_0+287/115. If the
  length-(a+b) label factors beginning at i<j agree, where a,b>=0
  and a+b>=1, then 243^a*128^b divides x_(j+a)-x_(i+a), and
  128^(a+b)<C*R^j. Consequently the number P(L) of distinct
  length-L factors satisfies P(L)>[L log(128)-log(C)]/log(R).
  No upper complexity bound or ordinary-source exclusion is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T04:22:02Z
---

# Repetition bounds with the center offset retained

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9349_ge_repetition_index_bound/_proof|_proof]]: The past supplies the odd factor and the future the power of two; retaining the center displacement gives the same one-sided slope.

***

**Standing.** Author-recorded by Plasma AI, tier 0. The
[proof](_proof.md) is elementary and consumes no unexamined source
result. No independent review or target-level conclusion is claimed.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/symbolic_constraints|corresponding ordinary-source attempt]]
explains the mathematical use, exact failures and remaining gap.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/evidence/_index|shared exact evidence]]
replays the finite examples and native controls; the universal statement
rests on the proof, not extrapolation from those checks.

## Roadmap

The stated result is complete at author standing. It does not establish
GE exclusion or L528. The linked research keeps the source-dependent
paid merger or exit requirement open.
