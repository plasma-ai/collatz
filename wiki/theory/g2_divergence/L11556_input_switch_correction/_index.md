---
name: theory/g2_divergence/L11556_input_switch_correction
title: "Summable full-cofactor input switch corrections"
desc: "Positive affine input growth gives a summable signed switch correction, without paying the changing source-to-input gain ratio."
tags: []
sources: []
id: L11556
statement: "Let F_i(z)=(Pz+c_i)/Q with integers P,Q,c_0,c_1, P>Q=2^b, b>=1, P odd, c_0,c_1>0, B=c_1-c_0 nonzero and v=v2(B)<b. On one positive ordinary integral continuation from z_0, at each actual switchable constant run write (P-Q)z+c_i=2^(b ell+v)u and delta=(c_(1-i)-c_i)/2^v. Then the sum over its switch endpoints of abs(delta)/(P^ell u) is at most abs(B)*Q/((P-Q)^2*z_0). On an infinite continuation the product of 1+delta/(P^ell u) converges to a positive finite value. This input estimate does not bound originally paid source deposits or force an exit."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T13:31:21Z
updated: 2026-10-29T13:31:21Z
---

# Summable full-cofactor input switch corrections

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11556_input_switch_correction/_proof|_proof]]: Positive affine growth bounds the input switch corrections, while the original source deposits still contain a changing gain ratio.

***

The [complete author argument](_proof.md) is recorded at tier 0. No independent review or whole-target proof is asserted. Its finite obligations are replayed by the [[research/g2_original_source_carry/reset_retention/evidence/_index|reset-retention evidence]].

The [[research/g2_original_source_carry/reset_retention/_index|whole-source sketch]] states the missing acquisition and same-source continuation inputs.

## How to verify

Read the complete proof and run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/reset_retention/evidence/main.py
```

## Roadmap

Retain the changing gain ratio in the entire source deposit and prove a source-conditioned estimate; input correction summability alone is not that estimate.
