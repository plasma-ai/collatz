---
name: theory/g1_tower/L3327_affine_grid_residual
desc: |
  Strict Monge tail costs determine the exact affine-grid order and its full binary primitive loss.
tags: []
sources: []
id: L3327
statement: |
  Put d_j=6+j+tau(j), where tau is binary digit-sum parity,
  p_0=0, p_j=sum_(r<j)d_r, S_j=sum_(ell=0..j)2^ell(2/3)^p_ell,
  S=sum_(ell>=0)2^ell(2/3)^p_ell in Q_2, and rho=(1-S)/128.
  For n>=2,L>=2 let D(X)=det(X-S_(a+Lb))_(0<=a,b<n).
  Put t_j=j+1+p_(j+1), R=sum_(a=0..n-1)t_(a+L(n-1-a)),
  and C=sum_(a=0..n-2)t_(a+L(n-2-a)). Then D=A X+B
  with A nonzero, v2(D(S))=R and v2(A)=v2(B)=C.
  If P is its primitive integer normalization, then v2(P(S))=R-C,
  the full integer content of P(1-128M) is exactly 2^7,
  and the resulting primitive affine polynomial at rho has exact
  valuation R-C-7.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T18:20:00Z
updated: 2026-10-28T18:33:26Z
---

# theory/g1_tower/L3327_affine_grid_residual

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3327_affine_grid_residual/_proof|_proof]]: Unique antidiagonal terms survive both the determinant and the least cofactor.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives
unique least terms both for the determinant and for its derivative.
It supplies no ordinary-height bound.

This affine auxiliary normalizes each entry individually. It is not
a row-and-column rescaling of the pencil in L3326. The
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/price_repairs/automatic_blocks/price_tests|full primitive price tests]]
retain the odd content and show negative margins in the stated cases.

**Verification.** Read the proof and run the exact reconstruction
from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/price_repairs/automatic_blocks/evidence/main.py
```

## Roadmap

The exact valuation statement is complete. A cofinal primitive norm
estimate or a different partial boundary elimination remains open.
The finite deficits do not refute every such construction.
