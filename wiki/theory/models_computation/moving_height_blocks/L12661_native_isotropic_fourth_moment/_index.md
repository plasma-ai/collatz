---
name: theory/models_computation/moving_height_blocks/L12661_native_isotropic_fourth_moment
desc: |
  L12661: The isotropic mean-zero fourth-moment coefficient does not bound every actual native terminal field.
tags: []
sources: []
id: L12661
statement: |
  For every h>=4 and full first-word slice with n=h-1 free positions,
  1<=k'<=n-1 ones and N=binom(n,k'), let d=k'(n-k'), K be its
  uniform one-exchange kernel, and g either actual zero-extended terminal
  field g_p or g_Y of L12657. Set f=g-(sum g)/N and
  r4=[d+(n-2)^2+4(k'-1)(n-k'-1)]/d^3, tau=(N*r4-1)/(N-1).
  Then ||K^2 f||_2^2<=tau||f||_2^2.
status: refuted
tier: 0
depends_on: [L12657]
created: 2026-10-29T13:10:00Z
updated: 2026-10-29T13:30:47Z
---

# theory/models_computation/moving_height_blocks/L12661_native_isotropic_fourth_moment

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L12661_native_isotropic_fourth_moment/_refutation|_refutation]]: L12661: Author argument at its exact native and conditional scope.

***

**Standing.** Author-recorded, tier 0. No independent review or formal verification is asserted.

**Argument.** [The exact scoped argument](_refutation.md) states the proof or counterexample and its limitations.

**Dependency roles.** [[theory/models_computation/moving_height_blocks/L12657_center_terminal_transport/_index|L12657 supplies the exact native terminal fields and full-slice kernel whose isotropy is tested]].

**Evidence.** From the repository root:

```sh
uv run --no-sync python wiki/research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/evidence/main.py
```

The [[research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/evidence/_index|shared evidence contract]] specifies domains, arithmetic, dependencies and runtime. Finite tests do not certify an open uniform premise.

## Roadmap

Retain the actual weighted fourth moment and signed slice mean. The native terminal bound remains open; the refuted isotropic shortcut is not its necessary form.
