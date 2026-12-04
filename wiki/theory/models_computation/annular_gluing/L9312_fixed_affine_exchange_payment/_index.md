---
name: theory/models_computation/annular_gluing/L9312_fixed_affine_exchange_payment
title: "Fixed affine coupled payment on binary blocks"
desc: "No fixed real coefficients in S, W and x, even with an arbitrary original offset, pay every native binary block."
tags: []
sources: []
id: L9312
statement: "There exist fixed real u,v,w and a finite-valued function a on positive odd integers such that for every finite native M0=1101110, M1=1110110 block concatenation from a positive odd original m with odd terminal state, the reserve R_t=a(m)+u*S_t+v*W_t+w*x_t, where x_t=2^A_t/3^t, S_t=x_t*n_t, W_t=x_t*(n_t-1) and j(n)=floor(log2 n), satisfies R_(5h)-R_(5h+5)>=5+8(j(n_(5h+5))-j(n_(5h))) on every complete block."
status: refuted
tier: 0
depends_on: [L9307]
created: 2026-10-28T14:00:00Z
updated: 2026-10-28T14:27:56Z
---

# Fixed affine coupled payment on binary blocks

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9312_fixed_affine_exchange_payment/_refutation|_refutation]]: Complete author-recorded argument at the exact scope of the owning statement.

[[theory/models_computation/annular_gluing/L9312_fixed_affine_exchange_payment/evidence/_index|evidence/]]: Deterministic exact checks with their finite domain and limitations stated by the shared evidence owner.

***

The [refutation](_refutation.md) uses actual finite integral realizers;
it assumes no infinite positive-integer GE_bin path.

**Dependency role.**
[[theory/models_computation/annular_gluing/L9307_binary_macro_reserve_bounds/_index|L9307]] supplies the block
identities, positive growth and arbitrary finite integral realizers.
The original bank a(m) cancels from every drift calculation.

Source-dependent coefficients and nonlinear interactions are outside this
class. This is not a refutation of the coupled frame or of Collatz.

## Roadmap

The fixed-coefficient statement is refuted. The
[[research/models_computation/annular_gluing/coupled_payment/continuation_clock|remaining resource problem]] needs a
source-sensitive clock estimate, even though normalized mass is bounded.


## Standing and verification

Author-recorded, tier 0. No independent review or Lean warrant. From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L9312_fixed_affine_exchange_payment/evidence/main.py
```

The [[research/models_computation/annular_gluing/coupled_payment/evidence/_index|evidence specification]] states the exact
finite coverage. Tests of a supplier do not prove its uniform version.
