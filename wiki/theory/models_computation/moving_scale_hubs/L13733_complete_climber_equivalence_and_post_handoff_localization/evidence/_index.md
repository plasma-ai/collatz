---
name: theory/models_computation/moving_scale_hubs/L13733_complete_climber_equivalence_and_post_handoff_localization/evidence
desc: |
  Pure-Python 60-digit mpmath.iv and exact integer/rational verification
  suite for L13733 checking tau_* = 9.947375553360...,
  t_* = 0.90291408909774520724..., alpha_* = 1.436116553606429884... > 43/30,
  D''(t) > 0, the 398-step 3y - 1 shadow trajectory of 16635905, and the
  R^1.48 dyadic exponent.
tags: []
sources: []
created: 2026-12-08T15:00:00Z
updated: 2026-12-08T15:00:00Z
---

# theory/models_computation/moving_scale_hubs/L13733_complete_climber_equivalence_and_post_handoff_localization/evidence

[[theory/models_computation/moving_scale_hubs/L13733_complete_climber_equivalence_and_post_handoff_localization/_index|..]]

[[theory/models_computation/moving_scale_hubs/L13733_complete_climber_equivalence_and_post_handoff_localization/evidence/main.py|main.py]]: ...

***

The verification driver [main.py](main.py) runs 60-digit `mpmath.iv` interval
arithmetic and exact integer/rational arithmetic to verify:

1. Clause (b): 60-digit certified enclosures for
   $K_* = 4.818841679306...$,
   $\tau_* = K_* + 3/(\sigma - 1) = 9.947375553360...$, the unique root
   $t_* = 0.90291408909774520724...$ of $2^{-t} + (3 Q / 2)^t - 1 - Q^t = 0$,
   $\alpha_* = 3 t_* / \log_2(1 + 3^{t_*}) = 1.436116553606429884... > 43/30$,
   strict convexity $b^2/9 > 21(2 b / 35)^2$ for $b = 1..4$, and the
   exact `R^{1.48}` dyadic exponent `6746783/2500000 < 27/10`.
2. Clause (c): live exact replay of the 398-step $3y - 1$ shadow
   trajectory `16635905 -> 1` confirming `236` odd steps and
   $3^{16\cdot \mathrm{odd}_i} > 2^{15 i}$ at every step $1 \le i \le 398$,
   plus `50^16 < 2 * 49^16` and `(2/3)^237 / 99 > 1 / (3 * 2^161)`.

## What the run cannot show

The script certifies all exact constants, convexity inequalities, dyadic
exponents, and the complete 398-step shadow word live; the asymptotic
equivalence `L5975` $\iff$ `L529` and multi-cell drift bounds for
$b = 2, 3, 4$ are proved on [the proof page](../_proof.md).

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/models_computation/moving_scale_hubs/L13733_complete_climber_equivalence_and_post_handoff_localization/evidence/main.py
```
