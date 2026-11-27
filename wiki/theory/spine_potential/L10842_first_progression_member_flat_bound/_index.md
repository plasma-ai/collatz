---
name: theory/spine_potential/L10842_first_progression_member_flat_bound
desc: "An actual first progression member can have a fully odd next window despite its complete progression mean."
tags: []
sources: []
id: L10842
statement: |
  Use R, ell and lambda from L10835. Set theta=77/100 and
  phi_theta=[2^(-theta)+(3/2)^theta]/2.
  For every K>=1 and every m in [2^K,2^(K+1)), if y=R(m) and h=ell(y),
  then lambda_h(y)^theta<=phi_theta^h.
status: refuted
tier: 0
depends_on: [L10835]
created: 2026-10-28T21:08:54Z
updated: 2026-10-28T21:08:54Z
---

# theory/spine_potential/L10842_first_progression_member_flat_bound

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10842_first_progression_member_flat_bound/_refutation|_refutation]]: The actual source 81809 reaches an all-odd next window, exceeding its complete progression mean.

***

**Standing.** Author-recorded, tier 0. No independent examination or formal verification is asserted.

**Dependency roles.** [[theory/spine_potential/L10835_complete_diagonal_green_consumer/_index|L10835 specifies the actual integer windows; no fresh average is part of that definition]].

The [complete refutation](_refutation.md) records the exact scope.

**Significance.** The [[research/spine_potential/late_source_green/diagonal_charge/_index|diagonal source-charge sketch]] states the conditional route to L529 and its remaining arithmetic gap.

**How to verify.** Read the argument and the [[research/spine_potential/late_source_green/diagonal_charge/evidence/_index|retained evidence scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/diagonal_charge/evidence/main.py
```

Finite checks prove no uniform estimate and confer no independent tier.

## Roadmap

The stated result is closed at author scope. The linked research sketch keeps the full-source uniform charge open.
