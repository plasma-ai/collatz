---
name: theory/spine_potential/L8980_local_spatial_merger_charge
desc: "A universal local spatial payment for newly created mergers fails on two actual-priced sources."
tags: []
sources: []
id: L8980
statement: |
  At p=7/5, s=1/4 and gamma=sp+p-1=3/4 there is C<infinity such that,
  for every K>=1 and A subset B_K, with initial law v 1_A and b_0=(v 1_A)/x^s,
  its first normalized merger injection D_0 from L8975 satisfies
  sum_y y^gamma D_0(y)<=C sum_x x^gamma b_0(x)^p.
status: refuted
tier: 0
depends_on: [L8975]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T19:30:36Z
---

# theory/spine_potential/L8980_local_spatial_merger_charge

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8980_local_spatial_merger_charge/_refutation|_refutation]]: A universal local spatial payment for newly created mergers fails on two actual-priced sources. Complete argument and scope.

***

**Standing.** Author-recorded, tier 0. No independent examination or formal verification is asserted.

**Dependency roles.** [[theory/spine_potential/L8975_source_merger_capital_budgets/_index|L8975 defines the normalized injection]].

The [complete argument](_refutation.md) supplies the stated hypotheses, boundaries and scope.

**Significance.** The [[research/spine_potential/late_source_green/window_mergers/_index|size-window and merger sketch]] explains the role of this statement in the fixed-source Green problem. L529 remains open.

**How to verify.** Read the stated argument and the [[research/spine_potential/late_source_green/window_mergers/evidence/_index|exact and diagnostic evidence scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/window_mergers/evidence/main.py
```

The finite checks establish neither an infinite source-band bound nor an independent tier.

## Roadmap

The stated counterexample is established at author scope. The linked research sketch retains the unresolved full-source estimate.
