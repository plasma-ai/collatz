---
name: theory/spine_potential/L10839_all_band_two_window_contraction
desc: "Uniform contraction over every original source band fails for the complete band B_7."
tags: []
sources: []
id: L10839
statement: |
  For the original diagonal law e_(K,g) of L10836, let E_(K,g)=||e_(K,g)||_1.
  There exists rho<1 such that E_(K,g+2)<=rho E_(K,g)
  for every K>=0 and g>=0.
status: refuted
tier: 0
depends_on: [L10836]
created: 2026-10-28T21:08:54Z
updated: 2026-10-28T21:08:54Z
---

# theory/spine_potential/L10839_all_band_two_window_contraction

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10839_all_band_two_window_contraction/_refutation|_refutation]]: Rational enclosures certify expansion of the complete original band B_7 over two and four size windows.

***

**Standing.** Author-recorded, tier 0. No independent examination or formal verification is asserted.

**Dependency roles.** [[theory/spine_potential/L10836_diagonal_source_charge_identities/_index|L10836 fixes the complete original-source law and shows why contraction would suffice]].

The [complete refutation](_refutation.md) records the exact scope.

**Significance.** The [[research/spine_potential/late_source_green/diagonal_charge/_index|diagonal source-charge sketch]] states the conditional route to L529 and its remaining arithmetic gap.

**How to verify.** Read the argument and the [[research/spine_potential/late_source_green/diagonal_charge/evidence/_index|retained evidence scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/diagonal_charge/evidence/main.py
```

Finite checks prove no uniform estimate and confer no independent tier.

## Roadmap

The stated result is closed at author scope. The linked research sketch keeps the full-source uniform charge open.
