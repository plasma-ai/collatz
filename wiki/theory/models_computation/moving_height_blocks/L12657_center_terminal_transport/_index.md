---
name: theory/models_computation/moving_height_blocks/L12657_center_terminal_transport
desc: |
  L12657: Exact center flow and terminal cancellation give sufficient native signed-norm bounds with original sources retained.
tags: []
sources: []
id: L12657
statement: |
  For every finite real field d and nonnegative column-stochastic K,
  there is a simultaneous capacity-feasible flow from negative to positive
  entries, through centers, whose residual is sum_c(Kd)_c^+.
  Consequently (sum d)_+<=sum(Kd)_+, and further column-stochastic
  smoothing cannot increase this residual.
  For the unchanged native core and p/Y potentials of L12337 and L12338,
  zero-extend actual reveal increments to all first words with w_0=1.
  Let K uniformly exchange a one and zero among positions1,...,h-1
  on each full count slice, with identity on degree-zero slices.
  For terminal fields g_p=M_H-M_0 and g_Y=Y_H-Y_0,
  (sum g)_+<=TC_m:=sum(K^m g)_+<=CENTER_m:=sum_r sum(K^m d_r)_+.
  The hypotheses sum g_p<=L_p or sum g_Y<=L_Y, with
  L_p=2^(h-1)lambda^(2h)/2 and L_Y=18002*2^(h-1)lambda^(2h),
  imply the corresponding existing terminal moment bounds and hence HIGH
  for h>=4200 or h>=55000 respectively. Neither native hypothesis is proved.
  On a slice of size N_k, D_k=sum g and f_k=g-D_k/N_k,
  TC_2<=(1/2)sum_k[D_k+sqrt(D_k^2+N_k||K^2 f_k||_2^2)].
status: proved
tier: 0
depends_on: [L12603, L12337, L12338]
created: 2026-10-29T13:10:00Z
updated: 2026-10-29T13:30:47Z
---

# theory/models_computation/moving_height_blocks/L12657_center_terminal_transport

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L12657_center_terminal_transport/_proof|_proof]]: L12657: Author argument at its exact native and conditional scope.

***

**Standing.** Author-recorded, tier 0. No independent review or formal verification is asserted.

**Argument.** [The exact scoped argument](_proof.md) states the proof or counterexample and its limitations.

**Dependency roles.** [[theory/models_computation/moving_height_blocks/L12603_native_exchange_transport/_index|L12603 supplies exact original-source inversion and exchange membership]];
[[theory/models_computation/moving_height_blocks/L12337_moment_high_reduction/_index|L12337 supplies the p terminal inequality and HIGH normalization]];
[[theory/models_computation/moving_height_blocks/L12338_first_boundary_carry_norm/_index|L12338 supplies the initial full-carry norm used by the carried consumer]].

**Evidence.** From the repository root:

```sh
uv run --no-sync python wiki/research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/evidence/main.py
```

The [[research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/evidence/_index|shared evidence contract]] specifies domains, arithmetic, dependencies and runtime. Finite tests do not certify an open uniform premise.

## Roadmap

The complete native terminal norm, including slice means, remains open. Its finite payments and low-count supply do not prove HIGH uniformly, later AW, pointwise TAIL, D16 or convergence.
