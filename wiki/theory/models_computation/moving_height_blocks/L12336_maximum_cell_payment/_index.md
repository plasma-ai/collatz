---
name: theory/models_computation/moving_height_blocks/L12336_maximum_cell_payment
desc: |
  L12336: The finest tested constant-on-cell native payoff charge exceeds its HIGH allowance at height 28.
tags: []
sources: []
id: L12336
statement: |
  For every integer h>=4, use the unchanged native core A_h, payoff F,
  reference Lhat, W_0=2^(h-1), rho=29/30 and the actual-word partition
  state=(k,t,A,H,C_s mod81,floor(2^8*C_middle/2^(h-4))) defined on the
  source-norm page. If N_s is each actual source multiplicity and
  C_max=sum_s N_s*max_(state(x)=s) F(x), then
  C_max-Lhat<=(6/5)W_0*rho^(2h). This is an all-height maximum-charge
  assertion, not the HIGH assertion restricted to h>=71.
status: refuted
tier: 0
depends_on: [L11479]
created: 2026-10-29T09:15:00Z
updated: 2026-10-29T09:19:35Z
---

# theory/models_computation/moving_height_blocks/L12336_maximum_cell_payment

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L12336_maximum_cell_payment/_refutation|_refutation]]: Exact author argument with its native scope and remaining limitations.

***

**Standing.** Author-recorded, tier 0; no independent review or formal
verification.

**Evidence.** Run from the repository root:

```sh
uv run --no-sync python wiki/research/moving_height_block_potential/source_carry_phase/evidence/main.py --phase carry_moment
```

The [[research/moving_height_block_potential/source_carry_phase/evidence/_index|shared evidence contract]]
states its exact scope, arithmetic, dependencies and runtime. It computes
fresh native populations and retains all checks under Python optimization.

**Refutation.** [The complete height-28 population](_refutation.md)
has (C_max-Lhat)/D_28>101/100, while its actual native residual is
less than 0.000134 of that allowance. The native core and reference
come from [[theory/models_computation/moving_height_blocks/L11479_native_reveal_reduction/_index|L11479]];
the complete partition definitions and finite moment comparison are on the
[[research/moving_height_block_potential/source_carry_phase/source_norms|source-norm page]].

## Roadmap

The all-height assertion is refuted. A version restricted to h>=71
remains open. Within-cell and global moment costs avoid this maximum
charge, but their uniform native payment remains open. No D16 or
Collatz refutation follows.
