---
name: theory/models_computation/moving_height_blocks/L12659_terminal_carry_count_envelope
desc: |
  L12659: Every proper word with at most11H/20 ones contracts both the p moment and its positive full-carry potential.
tags: []
sources: []
id: L12659
statement: |
  Let H>=1, M_0,R_0,Z_0>0, s=33/64, alpha=1/32,
  q=3^s and mu=(1+q)/2. Along a binary word of length H with w ones,
  update M by multiplier1/mu on zero and q/mu on one; update (R,Z)
  to (R,2Z) on zero and (R+Z/3,2Z/3) on one.
  Set Y=M(R^alpha+6000Z^alpha).
  Then R_H<=R_0+Z_0*2^(H-w)*(1-(2/3)^w).
  If20w<=11H, M_H<(989/1000)^H M_0 and Y_H<(5953/6000)Y_0.
  This applies to every actual native proper word satisfying the count
  guard, with both first-block families and original positive carry retained.
  It asserts neither the native density of the region nor a global moment bound.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T13:10:00Z
updated: 2026-10-29T13:30:47Z
---

# theory/models_computation/moving_height_blocks/L12659_terminal_carry_count_envelope

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L12659_terminal_carry_count_envelope/_proof|_proof]]: L12659: Author argument at its exact native and conditional scope.

***

**Standing.** Author-recorded, tier 0. No independent review or formal verification is asserted.

**Argument.** [The exact scoped argument](_proof.md) states the proof or counterexample and its limitations.

**Dependency roles.** The proof uses only the displayed affine transfers, elementary subadditivity, and exact rational power comparisons; no external theorem is a premise.

**Evidence.** From the repository root:

```sh
uv run --no-sync python wiki/research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/evidence/main.py
```

The [[research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/evidence/_index|shared evidence contract]] specifies domains, arithmetic, dependencies and runtime. Finite tests do not certify an open uniform premise.

## Roadmap

The high-count region and its weighted covariance with the proved low-count supply remain open. A uniform inequality on this region alone supplies no population coverage or convergence theorem.
