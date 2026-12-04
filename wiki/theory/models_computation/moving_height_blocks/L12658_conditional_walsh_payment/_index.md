---
name: theory/models_computation/moving_height_blocks/L12658_conditional_walsh_payment
desc: |
  L12658: A specified native character bound implies payment of the p reveal debt at every height at least4200.
tags: []
sources: []
id: L12658
statement: |
  Use the unchanged native core and proper p-moment reveal process of
  L12337. For each actual label l=(t,A,H), let n_l be its number of
  original sources and F_l(T)=sum_(x in l) product_(i in T)(-1)^b_i(x),
  where b_i are the actual proper second-word bits after the forced odd step.
  At every integer h>=4200, if F_l(T)^2<=4h n_l for every actual label
  and nonempty T subset{1,...,H}, then
  P_p=sum_r(sum_(x in A_h)(M_r-M_(r-1)))_+<L_p
  with L_p=2^(h-1)lambda_p^(2h)/2 and lambda_p=(1+3^(33/64))/(2*2^(33/64)).
  In particular the conditional native moment consumer gives HIGH at that h.
  The character hypothesis, all-height HIGH and any Y analogue are not asserted.
status: proved
tier: 0
depends_on: [L12603, L12337]
created: 2026-10-29T13:10:00Z
updated: 2026-10-29T13:30:47Z
---

# theory/models_computation/moving_height_blocks/L12658_conditional_walsh_payment

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L12658_conditional_walsh_payment/_proof|_proof]]: L12658: Author argument at its exact native and conditional scope.

***

**Standing.** Author-recorded, tier 0. No independent review or formal verification is asserted.

**Argument.** [The exact scoped argument](_proof.md) states the proof or counterexample and its limitations.

**Dependency roles.** [[theory/models_computation/moving_height_blocks/L12603_native_exchange_transport/_index|L12603 supplies the first-word bijection used to count both families]];
[[theory/models_computation/moving_height_blocks/L12337_moment_high_reduction/_index|L12337 supplies the moment process and conditional HIGH consumer]].

**Evidence.** From the repository root:

```sh
uv run --no-sync python wiki/research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/evidence/main.py
```

The [[research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/evidence/_index|shared evidence contract]] specifies domains, arithmetic, dependencies and runtime. Finite tests do not certify an open uniform premise.

## Roadmap

Prove the specified deterministic native character estimate or a weaker weighted one sufficient for the same proof. Finite character tests do not supply it. The intermediate height range and later AW/TAIL remain unpaid.
