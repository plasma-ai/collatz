---
name: theory/g0_cycles/L13577_signed_dual_lattice_l1_barrier/evidence
desc: |
  Exact integer and rational checks for L13577: exhaustive 6486-coset
  verification of w = (1, 1, 2, 1, 2, 2, 1, 2, 2, 2), exact L^T inversion
  on the minimizing coset, and exact covolume and kernel identity checks.
tags: []
sources: []
created: 2026-12-07T08:23:06Z
updated: 2026-12-07T08:23:06Z
---

# theory/g0_cycles/L13577_signed_dual_lattice_l1_barrier/evidence

[[theory/g0_cycles/L13577_signed_dual_lattice_l1_barrier/_index|..]]

[[theory/g0_cycles/L13577_signed_dual_lattice_l1_barrier/evidence/main.py|main.py]]: ...

***

## What is checked

[main.py](main.py) runs pure-Python exact integer and rational checks for
[[theory/g0_cycles/L13577_signed_dual_lattice_l1_barrier/_index|L13577]]:

1. **Clause (1) exhaustive coset verification ($K=10$).** On
   $w=(1,1,2,1,2,2,1,2,2,2)$, checks $A=16$, $\Delta=q(w)=6487$,
   $L^{\mathsf T}h_{\mathrm{sig}}(t)\in\mathbb Z^{10}$ on the minimizing
   cosets, exact Gauss-Jordan inversion of $L^{\mathsf T}$ confirming
   $h_{\mathrm{sig}}(t^*)=L^{-\mathsf T}(L^{\mathsf T}h_{\mathrm{sig}}(t^*))$,
   and $\min_{1\le t<6487}\|h_{\mathrm{sig}}(t)\|_1=6867/6487>1$.
2. **Clause (2) exact kernel, index, and covolume identities.** On three
   sample words (covering both $\gcd(\Delta,r_0)=1$ and $\gcd(\Delta,r_0)>1$),
   verifies primitivity and oddness of $X$, $2^{e_i}X_{i+1}-3X_i=q(w)$,
   $v^{(i)}\cdot X=0$, exact Gram determinant
   $\det(V V^{\mathsf T})=(\Delta\|x\|_2)^2=\Delta^2\|X\|_2^2/q(w)^2$ for
   the $K-1$ generators $v^{(1)},\dots,v^{(K-1)}$ of $\mathcal L_0$, and
   $[H_X:\mathcal L_0]=\Delta/q(w)$.

## How to run

From the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13577_signed_dual_lattice_l1_barrier/evidence/main.py
