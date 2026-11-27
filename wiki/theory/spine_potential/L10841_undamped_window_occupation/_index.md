---
name: theory/spine_potential/L10841_undamped_window_occupation
desc: "Removing normalized damping makes all-generation occupation infinite even for powers of two."
tags: []
sources: []
id: L10841
statement: |
  Use R and B_K from L10835. Define
  N(K,H)=sum_(m in B_K)[2^((7/5)v3(m+1))
  *sum_(g>=0:R^g(m) in B_H)(g+1)^(21/50)].
  For every K>=1, sum_(H>=0)2^(77H/100)N(K,H) is finite.
status: refuted
tier: 0
depends_on: [L10835]
created: 2026-10-28T21:08:54Z
updated: 2026-10-28T21:08:54Z
---

# theory/spine_potential/L10841_undamped_window_occupation

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10841_undamped_window_occupation/_refutation|_refutation]]: Every original power of two enters the sampled 1,2 cycle, whose undamped weighted occupation is infinite.

***

**Standing.** Author-recorded, tier 0. No independent examination or formal verification is asserted.

**Dependency roles.** [[theory/spine_potential/L10835_complete_diagonal_green_consumer/_index|L10835 fixes the actual windows and the full-cycle convention]].

The [complete refutation](_refutation.md) records the exact scope.

**Significance.** The [[research/spine_potential/late_source_green/diagonal_charge/_index|diagonal source-charge sketch]] states the conditional route to L529 and its remaining arithmetic gap.

**How to verify.** Read the argument and the [[research/spine_potential/late_source_green/diagonal_charge/evidence/_index|retained evidence scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/diagonal_charge/evidence/main.py
```

Finite checks prove no uniform estimate and confer no independent tier.

## Roadmap

The stated result is closed at author scope. The linked research sketch keeps the full-source uniform charge open.
