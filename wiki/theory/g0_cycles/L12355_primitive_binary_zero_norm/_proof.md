---
name: theory/g0_cycles/L12355_primitive_binary_zero_norm/_proof
desc: "The full cyclic algebra has primitive binary zero-norm source words."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L12355_primitive_binary_zero_norm/_proof

***

Put $X=2^a$, $d=2pq$ and let $b_j$ be the two-mask indicator. Splitting the
literal polynomial into its $k$-letter blocks gives

$$
P_w(z)=\sum_{j=0}^{d-1}X^jz^{k(d-1-j)}
 [P_V(z)+b_j(P_W(z)-P_V(z))].                              \tag{1}
$$

Choose a primitive $d$th root of unity $u$ and a complex number $z$ with
$z^k=Xu$. Then $z^{kd}=X^d=2^A$. Each scalar summand in (1) is
$X^{d-1}u^{d-1-j}$. Its full geometric sum vanishes. The even-mask sum has
ratio $u^{-2p}$ of order $q\ge2$ and vanishes; the odd-mask sum has ratio
$u^{-2q}$ of order $p\ge2$ and vanishes. Thus $P_w(z)=0$.

The modulus $z^{kd}-X^d$ is separable in characteristic zero. Evaluation at
all its roots diagonalizes multiplication over the complex numbers. One
eigenvalue is zero, so the multiplication determinant is zero. Primitivity
of the word is proved in
[[theory/g0_cycles/L12352_primitive_sparse_binary_sources/_index|L12352]].
The evidence independently constructs the $36$ by $36$ multiplication
matrix for $p=2,q=3$ and computes determinant zero by exact Bareiss
elimination.

These counts are not coprime. Replacing the full algebra by a smaller field
can lose closing-divisor information, as $22$ already illustrates. This
result does not contradict a nonzero norm theorem in the coprime Kummer
field and yields no ordinary exclusion: a zero norm supplies no positive
size lower bound.
