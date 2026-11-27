---
name: theory/models_computation/sparse_transport/L5176_transported_affine_windows/_proof
title: "Affine windows bounded by the unchanged source"
desc: "A later affine phase is charged to the same original integer and its actual previous cumulative exponent, with no reset of source height."
tags: []
sources: []
created: 2026-10-27T00:29:33Z
updated: 2026-10-27T00:29:33Z
---

# Affine windows bounded by the unchanged source

This is the author proof of [[theory/models_computation/sparse_transport/L5176_transported_affine_windows/_index|L5176]]. [[theory/models_computation/sparse_transport/L5172_return_code_seed/_index|L5172 supplies the exact affine recurrence]], [[theory/models_computation/sparse_transport/L5175_affine_return_codes/_index|L5175 supplies the finite affine-prefix integer forms]], and [[theory/models_computation/sparse_transport/L5170_finite_original_return_chains/_index|L5170 supplies the original-rank specialization]].

Set C=16679. Use L5175 without replacing the integer at a later phase entry. Let a single positive integer Z_0 execute t guarded
macros, all with k_i>=19, and put

    K_t=sum_(i=1)^t k_i,
    A_t=3^K_t/2^(K_t+11t),  theta=log2(3)-1.

Since `Z_(i+1)=a_(k_(i+1)) Z_i+B`, where
`a_k=3^k/2^(k+11)` and `B=C/2048`,

    Z_t=A_t [ Z_0+B sum_(i=1)^t A_i^(-1) ].

For k>=19, `a_k>=a_19>1`, and the exact numerical inequality

    B/(a_19-1)=C*2^19/(3^19-2^30)<99

implies

    Z_t+1 < A_t(Z_0+100).                            (P6)

This is a bound on the same original source. It includes the full prefix
growth A_t; dropping that factor would be false in this expanding phase.

Suppose the next L=5r+1 macros, r>=1, have the exact affine code
`b_*+d i`, i=0,...,L-1, with b_*>=19,d>=1. Use L5175's integer form
and its same nonzero valuation proof, but the sharper rational bound

    lambda=127/80 > log2(3),  certified by 3^80<2^127.

Set

    D_r=(13r^2-r)/2,
    V_r=d(21r^2+3r)/2+(b_*+11)(5r+1),
    Delta_lambda(b_*,d,r)=V_r-lambda(dD_r+3b_*r).

L5175 with this sharper upper bound on log2(3) gives

    log2(Z_t+1)>Delta_lambda(b_*,d,r)-30.

Combining it with (P6) proves

    log2(Z_0+100)
      > Delta_lambda(b_*,d,r)-30-theta K_t+11t
      >= Delta_lambda(b_*,d,r)-30-(47/80)K_t+11t.     (P7)

The second comparison is strict when K_t>0. The lower bound on the
left side by the final expression remains strict in either case.
No affine hypothesis was imposed on the preceding t macros.

For the exact L5170 entry, `Z_0=3^14v+7`, `R=2^15v` and v>=1 give
`Z_0+100<146R<256R`. Therefore

    log2 R > Delta_lambda(b_*,d,r)-38-(47/80)K_t+11t. (P8)

This is a genuine later-entry inequality on the unchanged original rank,
not an inequality on a freshly chosen representative. It still contains
K_t. In particular, (P8) is not a uniform original-record payment theorem.
L5175's affine clock estimate also transports honestly as

    M_window <500[log2(Z_0+100)+theta K_t-11t+30],     (P9)

for L>=6. No bounded or summable global right side has been proved.
