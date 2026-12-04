---
name: theory/models_computation/annular_gluing/L9317_climb_tail_unit_price
title: "A sufficient price for one climb and falling tail"
desc: "A sufficient original-scale price for one maximal climb and falling tail, including the terminal endpoint."
tags: []
sources: []
id: L9317
statement: "In one actual positive odd 3n+1 orbit, fix the original scale x_t=2^A_t/3^t and j(n)=floor(log2 n). A unit starts at q>1, follows its maximal consecutive valuation-1 climb to state q_prime at time u, then its maximal tail of valuations at least 2, stopping at the state just before the next valuation-1 edge or at 1. At every state t of this unit, including its endpoint, t+8j(n_t)+x_t(n_t+1) is at most u+8j(q_prime)+2+(8/3)x_u(q_prime-1). The bound is sufficient, not necessary for a solvent bank."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T15:34:49Z
---

# A sufficient price for one climb and falling tail

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9317_climb_tail_unit_price/_proof|_proof]]: Exact author-recorded argument with its hypotheses and limitations.

***

In one actual positive odd 3n+1 orbit, fix the original scale x_t=2^A_t/3^t and j(n)=floor(log2 n). A unit starts at q>1, follows its maximal consecutive valuation-1 climb to state q_prime at time u, then its maximal tail of valuations at least 2, stopping at the state just before the next valuation-1 edge or at 1. At every state t of this unit, including its endpoint, t+8j(n_t)+x_t(n_t+1) is at most u+8j(q_prime)+2+(8/3)x_u(q_prime-1). The bound is sufficient, not necessary for a solvent bank.

## Scope and verification

The [proof](_proof.md) is author-recorded, tier 0. No independent review or Lean warrant is claimed.
The [[research/models_computation/annular_gluing/coupled_payment/original_bank/_index|whole original-bank sketch]] distinguishes this result
from the unresolved global payment and source-selection requirements.
The [[research/models_computation/annular_gluing/coupled_payment/original_bank/evidence/_index|exact evidence suite]] states its finite domain,
inputs and limitations. It runs with:

```sh
uv run --no-sync python -O wiki/research/models_computation/annular_gluing/coupled_payment/original_bank/evidence/main.py
```

## Roadmap

The stated proposition is closed at author-recorded scope. The whole original-bank bound remains open.
