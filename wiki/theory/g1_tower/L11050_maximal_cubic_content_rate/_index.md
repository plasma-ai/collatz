---
name: theory/g1_tower/L11050_maximal_cubic_content_rate
desc: "At fixed start the degree-one paired head has a cubic primitive-height bill, so useful gain requires saturation of the maximal remaining-content rate and a paid lower-order remainder."
tags: []
sources: []
id: L11050
statement: |
  For the complete primitive paired-head polynomial J_(N,a), source
  valuation V_(N,a), and remaining content C_(N,a) of L11049, fix a>=1.
  As N tends to infinity,
  log2||J_(N,a)||_1=(16/3)log2(3) N^3-log2 C_(N,a)+O_a(N^2),
  and V_(N,a)=O_a(N^2). If limsup_N log2 C_(N,a)/N^3 is strictly
  below (16/3)log2(3), the gains tend to minus infinity.
  Always log2 C_(N,a)<=(16/3)log2(3) N^3+O_a(N^2).
  Unbounded positive gain along a subsequence therefore requires this
  maximal cubic content rate to within O_a(N^2), and is equivalent to
  log2 C_(N,a)-(H0_(N,a)-V_(N,a)) tending to positive infinity along
  a subsequence, where H0=log2(|Ahat|+|Bhat|). Matching the cubic
  coefficient alone does not prove the remaining condition.
status: proved
tier: 0
depends_on: ["L11049"]
created: 2026-10-28T23:02:30Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L11050_maximal_cubic_content_rate

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11050_maximal_cubic_content_rate/_proof|_proof]]: Complete author proof at the exact stated scope.

***

**Standing.** Author-recorded, tier 0. The complete
[[theory/g1_tower/L11050_maximal_cubic_content_rate/_proof|proof]] has no independent whole-statement review or formal warrant.

**Significance.** The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/_index|complete-source construction sketch]]
uses only the stated scope. The cofinal gain and arbitrary-H1 acquisition
problems remain open; no weaker-keystone classification is asserted.

**Integrality and controls.** The eventual integer consumer requires one
positive ordinary source, a nonzero value, the actual degree, full content
and full coefficient norm. A two-adic word or changing finite realizers do
not supply that source. The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/finite_prices|finite tests and controls]]
retain the source-seven zero and signed/quinary cycle checks at their scopes.

**How to verify.** Read the written proof and the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/evidence/_index|portable evidence scope]]. From the repository root run

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/evidence/main.py
```

Finite replay does not prove an all-order statement. The proposition above
is closed at author standing; the [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/specialization_gap|source-value,
content and original-height requirements]] remain open.

## Roadmap

The stated cubic primitive-height bill and maximal remaining-content requirement are closed at author standing (tier 0; no independent review or Lean formalization). Supplying a paid lower-order remainder and discharging the obligations in [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/source_rank/specialization_gap|the specialization-gap note]] remains open.
