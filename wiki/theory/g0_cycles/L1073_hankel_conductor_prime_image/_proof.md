---
name: theory/g0_cycles/L1073_hankel_conductor_prime_image/_proof
desc: "At a cancelled conductor prime the Hankel image forces target divisibility; valuation one makes this condition sufficient locally. Argument and scope."
tags: []
sources: []
created: 2026-10-25T01:09:27Z
updated: 2026-10-25T01:09:27Z
---

# theory/g0_cycles/L1073_hankel_conductor_prime_image/_proof

***

All entries lie in $\mathbb Z[1/2]$, and $\ell$ is neither 2 nor 3.
Let $\rho_q=\rho(\sigma^qw)$, with exponents extended as in L1072.
Splitting its $2t$ summands into halves gives the exact identity

$$
2^a(\lambda^TH)_q
=2^{E_q}\rho_q+D\sum_{k<t}3^{t-1-k}2^{E_{q+k}}.
$$

The rotation identity
$2^{e_q}\rho_{q+1}=3\rho_q+(2^{2a}-3^{2t})$
shows that $\ell\mid\rho_q$ at every phase. Reducing the displayed
identity modulo $\ell$ proves the null-vector assertion. Multiplying
$Hu=(2^{V_k})$ on the left then gives
$0=\sum_k3^{t-1-k}2^{V_k}=\rho(v)\pmod\ell$ whenever $u$ is
$\ell$-integral.

For the converse work over the discrete valuation ring
$\mathbb Z_{(\ell)}$. A square matrix with determinant valuation one
has Smith factors $1,\ldots,1,\ell$ up to units. Its reduction has
rank $t-1$, and its image consists exactly of the vectors annihilated
modulo $\ell$ by the nonzero left-null vector $\lambda$.
Thus the same scalar congruence is sufficient. This does not assert
a converse at higher determinant valuation, or an inverse when the
determinant vanishes.

The result identifies a restriction on a chosen affine construction.
It does not prohibit a structural identity that supplies suitable
weights, an offset correction, or a choice using the original
difference coordinate. In particular it is not an impossibility
theorem for integer-only descent.
