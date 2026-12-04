---
name: theory/models_computation/moving_height_blocks/L12604_finite_native_transport
desc: |
  L12604: Exact whole-core exchange flows pay finite moment and full-carry allowances, while restricted graphs and a shared-capacity cut give strict failures.
tags: []
sources: []
id: L12604
statement: |
  Use L12603's unchanged core and exchange graph, p=33/32,
  lambda=(1+3^(33/64))/(2*2^(33/64)), W_0=2^(h-1),
  L_p=W_0*lambda^(2h)/2 and L_Y=18002*W_0*lambda^(2h).
  At h=12,16,20 simultaneous supplier sharing gives feasible
  rational-outward moment residuals less than respectively
  0.404997396,0.388455243,0.341793722 times L_p.
  A greedy all-exchange flow at h22 leaves less than 0.288968649 L_p.
  At h20 the full original-carry sharing residual is less than
  0.04667709510 L_Y.
  The true optimal adjacent-only moment residual at h16 exceeds
  1.0166092550 L_p. At h20 equal-pre-increment-type isolated demand
  exceeds 1.3676992131 L_p and its optimal residual exceeds
  1.5027162553 L_p.
  At h12, reveal depth one, the retained set of 57 positive sources
  and its complete 68-source negative neighborhood has true Hall
  deficit at least 272192393*2^-32, although each positive source
  has individual supplier surplus at least 1706542796*2^-32.
  These are finite statements only.
status: proved
tier: 0
depends_on: [L12603]
created: 2026-10-29T11:29:23Z
updated: 2026-10-29T11:29:23Z
---

# theory/models_computation/moving_height_blocks/L12604_finite_native_transport

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L12604_finite_native_transport/_proof|_proof]]: L12604: Exact author argument with original-source scope and remaining limitations.

***

**Standing.** Author-recorded, tier 0. No independent review or formal
verification is asserted.

**Proof.** [The scoped argument](_proof.md) retains the original sources,
heights, carries and native membership.

**Evidence.** Run from the repository root:

```sh
uv run --no-sync python wiki/research/moving_height_block_potential/source_carry_phase/native_transport/evidence/main.py
```

The [[research/moving_height_block_potential/source_carry_phase/native_transport/evidence/_index|shared evidence contract]]
states the finite scope, arithmetic, dependencies and runtime. It
regenerates all checked populations and keeps checks active under
Python optimization. The unbounded statements rely on the written
arguments, not on finite extrapolation.

## Roadmap

The all-exchange graph repairs the tested adjacent-only and
equal-weight restrictions. Individual supply tests cannot replace a
simultaneous capacity allocation. The exact finite successes leave the
all-height weighted residual estimate open; their heights do not
refute a restricted-graph assertion stated only for h>=71.
