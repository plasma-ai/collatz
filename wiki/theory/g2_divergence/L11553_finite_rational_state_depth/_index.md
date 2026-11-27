---
name: theory/g2_divergence/L11553_finite_rational_state_depth
title: "Complete depth comparison from finite rational states"
desc: "A finite set of actual affine states transfers divergence and complete depth between two unchanged positive ordinary orbits, with the dyadic slope offset explicit."
tags: []
sources: []
id: L11553
statement: "For two positive ordinary shortcut orbits x_t,y_t at fixed relative clocks, set a_t=a_0*3^(O_y(t)-O_x(t)) and b_t=y_t-a_t*x_t, with a_0 positive rational. If all (a_t,b_t) for t>=t_0 lie in one finite set of N states and alpha=v2(a_0), then D(y_t)<=D(x_t)+5N+3max(alpha,0) and D(x_t)<=D(y_t)+5N+3max(-alpha,0) for every t>=t_0, where D(z)=sup_(h>=0)(3v2(T^h(z)+1)-2h). Divergence and cofinally bounded complete D are equivalent for the two tails."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T13:31:21Z
updated: 2026-10-29T13:31:21Z
---

# Complete depth comparison from finite rational states

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11553_finite_rational_state_depth/_proof|_proof]]: A repeated state inside an odd run forces a shifted reset; taking the entire future supremum transfers complete depth.

***

The [complete author argument](_proof.md) is recorded at tier 0. No independent review or whole-target proof is asserted. Its finite obligations are replayed by the [[research/g2_original_source_carry/reset_retention/evidence/_index|reset-retention evidence]].

The [[research/g2_original_source_carry/reset_retention/_index|whole-source sketch]] states the missing acquisition and same-source continuation inputs.

## How to verify

Read the complete proof and run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/reset_retention/evidence/main.py
```

## Roadmap

Acquire an entire state or valuation bound on one originally paid source under the complete minimum; a finite observed state set is insufficient.
