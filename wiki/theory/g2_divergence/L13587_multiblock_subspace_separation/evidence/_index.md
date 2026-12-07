---
name: theory/g2_divergence/L13587_multiblock_subspace_separation/evidence
desc: |
  Pure-Python exact checks for L13587: {2, 3}-free part identities,
  inductive subspace-elimination algebra, finite-B multi-block separation
  for K = 2 and K = 3, and a load-bearing hypothesis-(2) negative control.
tags: []
sources: []
created: 2026-12-07T09:24:43Z
updated: 2026-12-07T09:24:43Z
---

# theory/g2_divergence/L13587_multiblock_subspace_separation/evidence

[[theory/g2_divergence/L13587_multiblock_subspace_separation/_index|..]]

[[theory/g2_divergence/L13587_multiblock_subspace_separation/evidence/main.py|main.py]]: ...

***

## What is checked

[main.py](main.py) runs pure-Python exact integer checks for
[[theory/g2_divergence/L13587_multiblock_subspace_separation/_index|L13587]]:

1. **Algebraic steps of $\mathcal P(k)$.** Checks the $\{2,3\}$-free
   part identities $[2^a 3^b z]=[z]$ and $[yz]\le|y|[z]$, verifies that
   eliminating $\lambda_j T_j=-\sum_{m\ne j}\lambda_m T_m$ preserves
   divisibility $Q\mid(U'+\sum_{m\in S'}T'_m)$ and the product bound
   (iv$'$) across synthetic relations, and verifies the base case $k=0$.
2. **Finite-$B$ empirical multi-block separation ($K=2,3$).** Samples
   random multi-block parity numerators on $I_1$ for $K\in\{2,3\}$ and
   $B\in\{140,210,280\}$ (only $B=140$ under `--quick`), checking that
   all sampled nonzero differences $d=C(u)-C(u')$ satisfy
   $H_0\|\theta d\|>1$.
3. **Load-bearing hypothesis-(2) negative control.** Constructs an
   explicit multi-block instance where hypothesis (1) holds
   ($D_1 D_2\ll H_0$) but hypothesis (2) is violated ($c_1 D_1=P_3$),
   yielding nonzero $d=P_3$ with $\|\theta d\|=1/Q\le 1/H_0$.

## How to run

From the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13587_multiblock_subspace_separation/evidence/main.py
