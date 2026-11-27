---
name: theory/spine_potential/L10838_uniform_two_window_defect_budget
desc: "The actual aggregate two-window positive defect has an unproved uniform original-source price."
tags: []
sources: []
id: L10838
statement: |
  With E_(K,g), V_K and c=(3/4)^(7/20) from L10836,
  there is C<infinity such that for every K>=0,
  sum_(g>=0) max(E_(K,g+2)-c E_(K,g),0)<=C V_K.
  The positive part is taken after summing all original source energies
  at each generation. All actual futures, including cycles, remain present.
status: open
depends_on: [L10836]
created: 2026-10-28T21:08:54Z
updated: 2026-10-28T21:08:54Z
---

# theory/spine_potential/L10838_uniform_two_window_defect_budget

[[theory/spine_potential/_index|..]]

***

**Standing.** Open; no uniform source-charge estimate is proved.

**Dependency roles.** [[theory/spine_potential/L10836_diagonal_source_charge_identities/_index|L10836 proves the finite-boundary telescope and pays the initial two generations]].

**Significance.** The [[research/spine_potential/late_source_green/diagonal_charge/_index|diagonal source-charge sketch]] states the conditional route to L529 and its remaining arithmetic gap.

**How to verify.** Read the argument and the [[research/spine_potential/late_source_green/diagonal_charge/evidence/_index|retained evidence scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/diagonal_charge/evidence/main.py
```

Finite checks prove no uniform estimate and confer no independent tier.

## Roadmap

The uniform bound remains open. Preserve actual ancestry while charging the signed excess; a larger source census alone does not establish it.
