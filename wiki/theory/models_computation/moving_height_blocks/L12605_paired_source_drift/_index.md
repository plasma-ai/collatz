---
name: theory/models_computation/moving_height_blocks/L12605_paired_source_drift
desc: |
  L12605: An infinite guarded family of distinct native source pairs cancels its first moment increments and has strictly negative full-carry drift.
tags: []
sources: []
id: L12605
statement: |
  Use L12603's core, proper reveals and original-carry potential.
  For r=6+8j with j>=0 set N=12r, h=N+6, k=8r+4,
  x=83*2^N-5 and x_prime=99*2^N-5.
  Both sources lie in A_h and their first raw blocks have t=k,A=h+1.
  There are infinitely many such parameters for which
  floor(log2(3^k*x/2^(h+1))) =
  floor(log2(3^k*x_prime/2^(h+1))).
  For every parameter satisfying this guard, their M_0 is common and
  at the first proper reveal
  d_1^p(x)+d_1^p(x_prime)=0 and
  [d_1^Y(x)+d_1^Y(x_prime)]/M_0 < -1.23818*Z^(1/32)<0,
  where Z=2^(h+2)/3^(k+1).
  This is a sparse paired-source statement at one reveal only.
status: proved
tier: 0
depends_on: [L12603, L12338]
created: 2026-10-29T11:29:23Z
updated: 2026-10-29T11:29:23Z
---

# theory/models_computation/moving_height_blocks/L12605_paired_source_drift

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L12605_paired_source_drift/_proof|_proof]]: L12605: Exact author argument with original-source scope and remaining limitations.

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

The common-height guard is essential: r=6 gives distinct
heights 81 and 82. The theorem supplies an unbounded native class,
but no positive density, cover of A_h, k=t-1 case, or later-reveal
estimate. Paying the other sources and reveals remains the
uniform residual problem.
