---
name: theory/g0_cycles/L2531_dyadic_block_maximum_descent
desc: "A dyadic literal block dictionary strictly lowers the maximum on cycles formed from V_r blocks with r at least two."
tags: []
sources: []
id: L2531
statement: |
  Let a nontrivial positive ordinary 3x+1 cycle have a primitive odd
  exponent word that, after rotation, is V_{r_1}...V_{r_n}, where
  V_r=(1,1)(2,1)^{r-1}(3) and every r>=2. Replace V_2 by
  Q_2=(2,1,2,2,1), and V_r for r>=3 by
  Q_r=(3,1)(2,1)^{r-3}(1,1,2,2,1). At each block boundary apply
  H(x)=(71x-177)/32. The resulting word is a nontrivial positive ordinary
  literal cycle, with the same word totals and primitive odd period no
  larger than the original. If M is the source maximum odd phase, its
  target maximum is (71M-547)/72 < M. Thus its rank (primitive odd period,
  maximum) is strictly smaller. For shortcut maxima the formula is
  (71M-820)/72 instead.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T09:51:11Z
---

# theory/g0_cycles/L2531_dyadic_block_maximum_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2531_dyadic_block_maximum_descent/_proof|_proof]]: All-parameter proof of the block identity, positivity, ordinary integrality and strict maximum descent.

***

This excludes the stated grammar from a globally least hypothetical
nontrivial ordinary cycle. It does not establish that an arbitrary
cycle has that grammar, and does not prove the whole cycle statement.

**Standing.** Author-recorded proof, tier 0. No independent verification
or Lean warrant is claimed.

**Verification.** Read [_proof.md](_proof.md) for the all-r argument.
The [[research/g0_cycles/higher_support_literal_descent/evidence/_index|exact evidence]]
checks the affine identities and all peak comparisons for $2\le r\le101$,
a coprime-total example, and all named ordinary controls. The finite
range supplements, rather than replaces, the written proof.

## Roadmap

The restricted-source descent is complete at author standing. The
[[research/g0_cycles/higher_support_literal_descent/repairs|mixed-block failures and repairs]]
explain why adjoining $V_1$ or reset blocks is an unresolved enlargement.
The [[theory/g0_cycles/L2534_grouped_heavy_run_descent/_index|grouped-run dictionary]]
handles arbitrary $V_1$ runs when every other $V$ block has index
at least three; it does not cover the whole mixed enlargement.
