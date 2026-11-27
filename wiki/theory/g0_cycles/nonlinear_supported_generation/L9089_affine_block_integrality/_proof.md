---
name: theory/g0_cycles/nonlinear_supported_generation/L9089_affine_block_integrality/_proof
desc: "Proof and exact scope of L9089."
tags: []
sources: []
created: 2026-10-28T05:20:00Z
updated: 2026-10-28T05:20:00Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9089_affine_block_integrality/_proof

***

For a nonempty word $v=(a_0,\ldots,a_{K-1})$, iteration gives

$$
F_v(x)=\frac{m^Kx+cC(v)}{2^A},\qquad
C(v)=\sum_{i=0}^{K-1}m^{K-1-i}2^{a_0+\cdots+a_{i-1}}.
$$

The fixed point is $cC(v)/D(v)$. The conductor $D(v)$ is odd and
coprime to $m$. Comparison of constants in $H F_v=F_{v'}H$ gives
exactly $C(v')=\lambda C(v)+\mu D(v)$. Composition proves the same
conjugacy for the entire cyclic concatenation. Common $H$ makes every
adjacent block boundary agree.

Let $D$ be the full conductor and $n$ the source state at a block
boundary. The corresponding target boundary is both $H(n)$ and
$cC'/D$. Under the coefficient hypothesis it belongs to

$$
\mathbb Z[1/(2m)]\ \cap\ D^{-1}\mathbb Z=\mathbb Z.
$$

Every rotation has the same $D$. Its carries satisfy
$mC_i+D=2^{a_i}C_{i+1}$. Since $D$ is coprime to 2, divisibility
$D\mid cC_i$ propagates around the word. The carries and $c$ are odd,
so the integer states are odd; the displayed recurrence makes each
exponent exact. All carries are positive. Positivity of the source
forces $c/D>0$, which also proves positivity of every target phase.

A nontrivial positive unit-3 source never visits 1, and
$2^A=\prod_i(3+1/n_i)<4^K$. A presentation of the fixed cycle 1 has
$A=2K$. Thus the equal-clock target cannot have primitive cycle 1.

Support is separate. For $m=5,c=1$, the common map
$H(x)=(13x+1)/10$ conjugates the two blocks
$(1)(1,5)$ to $(1)(3,3)$. It sends the actual cycle
$(13,33,83)$ to $(17,43,27)$ at the selected boundaries. Primes 17
and 43 are absent from the source support $\{2,3,5,11,13,83\}$.
This is an integral transfer whose target is not source-supported.

For general rational coefficients, the missing arithmetic is full
$p$-integrality of $H(n)$ at primes in their denominators. A denominator
prime coprime to $D$ cancels automatically by the second expression
$cC'/D$; a prime shared with $D$ needs the complete valuation test.
Merely locating that prime in the source support is insufficient.
