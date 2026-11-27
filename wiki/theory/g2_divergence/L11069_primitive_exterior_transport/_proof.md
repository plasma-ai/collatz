---
name: theory/g2_divergence/L11069_primitive_exterior_transport/_proof
desc: "Complete author proof with full content, source and scope qualifications."
tags: []
sources: []
created: 2026-10-29T00:42:18Z
updated: 2026-10-29T00:42:18Z
---

# theory/g2_divergence/L11069_primitive_exterior_transport/_proof

***

This proves [[theory/g2_divergence/L11069_primitive_exterior_transport/_index|the stated conditional result]].

For a row prefix $D_k$ and a $k$-element column set $J$, let
$U_{k,J}$ denote its raw minor. Expansion in the last row gives

$$
U_{k,J}=\sum_{j\in J}(-1)^{k+\operatorname{pos}(j,J)}D_{k,j}
U_{k-1,J\setminus\{j\}},\qquad U_{0,\varnothing}=1,
$$

where positions are numbered from one. This is a division-free complete
state. Each summand is divisible by $g_{k-1}$, so $g_{k-1}\mid g_k$.
Full terminal rank makes every row prefix independent, hence $G_k,g_k>0$.
Cauchy-Binet identifies $G_k$ with the sum of the squares of all its
minors. Thus $U_k=\sqrt{G_k}/g_k$ is the norm of the entire primitive
exterior vector, including every content division.

Gram-Schmidt gives $G_k=\rho_k^2G_{k-1}$. Appending $v$ as an
additional row gives $Z_k(v)=\sigma_k(v)^2Z_{k-1}(v)$ whenever the
preceding augmented rows are independent. If $Z_{k-1}=0$, $v$ already
lies in the preceding span and $Z_k=0$ too; the displayed equality
still holds, but is not used as a ratio. Division by the positive
$g_k^2$ proves the two identities. At terminal codimension one the
signed maximal minors are $g_h\beta_i$, so the augmented determinant
is, up to sign, $g_h\sum_i\beta_iv_i$. This proves the terminal formulas.

For $v_x=(1,x,\ldots,x^h)$, $N=h+1$, the full price from
[[theory/g2_divergence/L11065_complete_weighted_source_price/_index|L11065]]
therefore has the concrete bound

$$
\mathcal P_\xi(B)\leq
\frac{\xi r^{h+1}\|v_x\|_2}{b^K}
\prod_{k=1}^h\frac{\sigma_k(v_x)}{d_k}
+\frac{c}{2a^K}\left(
\sqrt N\prod_{k=1}^h\frac{\rho_k}{d_k}+|B(1)|\right).
$$

The first term is exact. The second uses only
$\|B\|_1\leq\sqrt N\|B\|_2$ and
$Q=(\|B\|_1+|B(1)|)/2$. A zero augmented branch is retained as a
zero product. This identity does not assert that the product is small.
It specifies every local factor whose cumulative cost remains to be bounded
on the actual path.

A smaller Hankel exchange is also division-free. Define
$H_{n,s}=\det(e_{s+i+j})_{0\leq i,j<n}$ and

$$
C_{n,s}(X)=\det\begin{pmatrix}
(e_{s+i+j})_{0\leq i<n,\,0\leq j\leq n}\\
X^n\quad X^{n-1}\quad\cdots\quad1
\end{pmatrix}.
$$

The two-row, two-column determinant identity gives

$$
H_{n-1,s+2}C_{n,s}
=H_{n,s}C_{n-1,s+2}-XH_{n,s+1}C_{n-1,s+1}.
$$

One may prove that identity first when the shared middle square is
invertible by eliminating that square and taking the determinant of
the remaining two-by-two Schur complement. Clearing its determinant
makes a polynomial identity in the entries, which then holds for all
entries, including singular middle squares. The row of monomials
supplies the factor $X$ after deletion of its last column.

If $C_{n,s}=gB$, with corresponding primitive contents $g_0,g_1$ in
the two children, a nonzero pivot yields the paid triangle bounds

$$
|H_{n-1,s+2}|g\,|B(x)|
\leq |H_{n,s}|g_0|B_0(x)|+x|H_{n,s+1}|g_1|B_1(x)|,
$$

and the analogous $\ell^1$ bound without $x$ on the second term.
A zero child cofactor contributes zero. A zero pivot supplies no ratio;
the full exterior state above remains defined. Replacing a singular
step by a zero-one Hadamard bound is possible but is an explicitly
paid restart, not extra modulus.

For state-bordered determinants, linearity and
$by_{j+1}=ay_j+Me_j$ give the corresponding exact identity
$b\det(D;y_{t+1+j})=a\det(D;y_{t+j})+M\det(D;e_{t+j})$.
All states and all subsequent guards belong to the same source.
