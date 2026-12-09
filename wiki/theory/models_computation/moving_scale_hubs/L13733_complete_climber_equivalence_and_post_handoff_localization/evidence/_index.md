---
name: theory/models_computation/moving_scale_hubs/L13733_complete_climber_equivalence_and_post_handoff_localization/evidence
desc: |
  Pure-Python 60-digit mpmath.iv and exact integer/rational verification
  suite for L13733 checking tau_* = 9.947375553360...,
  t_* = 0.90291408909774520724..., alpha_* = 1.436116553606429884... > 43/30,
  exact b = 1..4 directed drift bounds at t = 903/1000 and 12/12 positive
  drift witnesses at t in {19/20, 49/50, 99/100}, D''(t) > 0, the 398-step
  3y - 1 shadow trajectory of 16635905, and the R^1.48 dyadic exponent.
tags: []
sources: []
created: 2026-12-08T15:00:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/models_computation/moving_scale_hubs/L13733_complete_climber_equivalence_and_post_handoff_localization/evidence

[[theory/models_computation/moving_scale_hubs/L13733_complete_climber_equivalence_and_post_handoff_localization/_index|..]]

[[theory/models_computation/moving_scale_hubs/L13733_complete_climber_equivalence_and_post_handoff_localization/evidence/main.py|main.py]]: Zero-assert 60-digit `mpmath.iv` and exact integer/rational verification driver for L13733 Clauses (b)–(c).

***

The verification driver [main.py](main.py) runs 60-digit `mpmath.iv` interval
arithmetic and exact integer/rational arithmetic to verify:

1. **Clause (b1) — Critical moment and exact `b = 1..4` cell drift bounds:**
   - 60-digit certified enclosures for $K_* = 4.818841679306...$,
     $\tau_* = K_* + 3/(\sigma - 1) = 9.947375553360...$, the unique root
     $t_* = 0.90291408909774520724...$ of $2^{-t} + (3 Q / 2)^t - 1 - Q^t = 0$,
     $\alpha_* = 3 t_* / \log_2(1 + 3^{t_*}) = 1.436116553606429884... > 43/30$,
     strict convexity $b^2/9 > 21(2 b / 35)^2$ for $b = 1..4$, and the exact
     `R^{1.48}` dyadic exponent `6746783/2500000 < 27/10`.
   - Exact zero-float integer-power directed drift checks for $b = 1$ at
     $9029/10000$ (negative) and $903/1000$ (positive), $b = 2$ derivative
     positivity and $10^{18} D(903/1000) \le -588{,}546{,}347{,}746{,}238$,
     exhaustive $b = 3, 4$ finite replay across all $a \bmod 2^b$, odd
     $M \bmod 2^b$, and carries $\{1, -1, 5\}$ at $t = 903/1000$
     ($\lfloor 10^7 \max \rfloor = (-55927, -78579)$), and all 12/12 positive
     limiting drift witnesses $(a, M) \bmod 2^b = (0, 1), (0, 1), (2, 3), (0, 1)$
     for $3x + 1$ at $t \in \{19/20, 49/50, 99/100\}$.
2. **Clause (c) — 398-step shadow word:** live exact replay of the 398-step
   $3y - 1$ shadow trajectory `16635905 -> 1` confirming `236` odd steps and
   $3^{16\cdot \mathrm{odd}_i} > 2^{15 i}$ at every step $1 \le i \le 398$,
   plus `50^16 < 2 * 49^16`, `floor(2^398 / 3^236) == 16192807`, and
   `(2/3)^237 / 99 > 1 / (3 * 2^161)`.

## What the run cannot show

The script certifies all exact constants, convexity inequalities, `b = 1..4`
directed cell drift bounds and positive witnesses, dyadic exponents, and the
complete 398-step shadow word live; the asymptotic identity
$A_\theta(R) = R^\theta u(R) + o(R^{1 + \theta})$ and resulting relation
$\mathrm{L5975} \Longrightarrow \mathrm{L529} \Longleftrightarrow [\exists R_j \to \infty : A(R_j) = o(R_j^{7/4})]$
are proved analytically on [the proof page](../_proof.md).

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/models_computation/moving_scale_hubs/L13733_complete_climber_equivalence_and_post_handoff_localization/evidence/main.py
```
