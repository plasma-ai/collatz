---
name: theory/models_computation/annular_gluing/L5014_finite_rank_cutoff
title: "Exact finite interface for coefficient-sixteen rank descent"
desc: "Every nonterminal odd start below 3080830 has zero defect and immediate rank descent; any later failure avoids the terminal core through its window."
tags: []
sources: []
id: L5014
statement: "For the literal positive odd 3n+1 map with the c=16 definitions of L5007, every odd m with 3<=m<3080830 has X_16(m)=0 and R_16(Sm)<R_16(m). Among odd n<=31 the largest R_16(n) is 27^10 2^168. It lies between 3080829^10 and 3080830^10, strictly below the latter. Consequently any failure of P_16 occurs at m>=3080831 and has n_t>=33 for every 0<=t<=1+J_16(Sm)."
status: proved
tier: 0
depends_on: [L5007]
created: 2026-10-26T15:00:00Z
updated: 2026-10-26T15:25:39Z
---

# Exact finite interface for coefficient-sixteen rank descent

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L5014_finite_rank_cutoff/_proof|_proof]]: Increasing-start dynamic programming reduces the cutoff check to eleven full-horizon exceptions and exact core ranks.

[[theory/models_computation/annular_gluing/L5014_finite_rank_cutoff/evidence/_index|evidence/]]: Exact enumeration of every nonterminal odd integer below the core-rank cutoff, with full horizon exceptions.

***

This finite computation provides the core-avoidance hypothesis needed by
[[theory/models_computation/annular_gluing/L5012_two_window_information_bound/_index|the two-window information estimate]].
Its [proof](_proof.md) uses
[[theory/models_computation/annular_gluing/L5007_finite_horizon_defect/_index|L5007's event restriction and zero-defect rank implication]].
It is author-recorded, tier 0, with no independent or formal verification.
The universal supplier \(P_{16}\) remains open.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5014_finite_rank_cutoff/evidence/main.py
```

The default checks all 1540414 nonterminal odd starts in the stated
range. The optional quick run stops below 2048 and does not establish
the full cutoff.

## Roadmap

The finite interface is proved at author standing. Enlarging this
cutoff alone does not supply the open all-integer rank inequality.
