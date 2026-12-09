---
name: theory/g1_tower/L10441_complete_block_ancestry/_proof
title: Proof of complete block ancestry
desc: Prefix valuations identify every removed factor; full-word carries give the charged bounds and the forced-merge inequality.
created: 2026-10-28T15:31:21Z
updated: 2026-12-09T08:21:53Z
---

# Proof of complete block ancestry

For a binary word $w$ of length $G$, let a letter $1$ mean an odd step
of $T$ and a letter $0$ an even step. Write $o$ for its odd count and

$$
\operatorname{Car}(w)=
\sum_{j:w_j=0}2^j3^{\#\{i>j:w_i=1\}}.
$$

In $y=x+1$ coordinates the two branches are $3y/2$ and $(y+1)/2$.
Thus the word acts as $(3^o y+\operatorname{Car}(w))/2^G$.
If it starts and ends with $0$, its carry $A$ is positive and odd and

$$
A\geq3^o,\qquad A\geq2^{G-1},\qquad
A<2^G(3/2)^o.                                      \tag{1}
$$

For the last inequality, order the even letters from left to right with
zero-based rank $a$. Their contributions divided by $2^G(3/2)^o$ are
at most $2^{a-E}$, where $E=G-o$ is the even count: the additional
factor $(2/3)^{\#\text{preceding odd letters}}$ is at most one.
Their sum is at most $1-2^{-E}<1$.

The complete reset is therefore

$$
2^{K_i}m_{i+1}=3^{D_i}m_i+A_i.
$$

There is also an exact finite converse. Given a boundary-zero word $w$,
positive odd $m,m'$, and $d,d'\geq1$, the equality
$2^{G+d'}m'=3^{d+o}m+\operatorname{Car}(w)$ forces the orbit of
$2^dm-1$ to follow $d$ odd letters, then $w$, and to reach depth
exactly $d'$ and bank $m'$. Each word has one binary residue cylinder:
its affine endpoint numerator is divisible by $2^G$ exactly on that
cylinder, since its linear coefficient $3^o$ is odd. Backward inversion
of the two branches proves the parity of each preceding letter. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) The
displayed equality puts $3^dm$ in that cylinder. Positivity of the native
branches and oddness of $m'$ give the rest. This converse concerns exact
carry membership; it does not say that no useful intermediate necessary
condition can lie between carry membership and the two bounds in (1).

Let $M=m_0$, $D=\sum D_i$, $K=\sum K_i$. Unrolling gives

$$
2^Km_k=3^DM+\sum_i t_i,\qquad
t_i=2^{\beta_i}3^{\alpha_i}A_i.                     \tag{2}
$$

For a consecutive block define

$$
S_{[l,r]}=\sum_{i=l}^r
 2^{\beta_i-\beta_l}3^{\alpha_i-\alpha_r}A_i.
$$

It satisfies

$$
2^{K_{[l,r]}}m_{r+1}=3^{D_{[l,r]}}m_l+S_{[l,r]}.
                                                               \tag{3}
$$

Crucially, $S_{[l,r]}$ is the carry of the literal word from the exit
of anchor $l$ to anchor $r+1$. The internal deep odd runs are included.
That word has

$$
G'=K_{[l,r]}-d_{r+1},\qquad o'=D_{[l,r]}-d_l.        \tag{4}
$$

The prefix of (2) ending after raw toll $r$ is exactly
$2^{\beta_{r+1}}3^{\alpha_r}m_{r+1}$, of ternary valuation
$\alpha_r+v_3(m_{r+1})$. Once the source and remaining block phases
strictly decrease, each such prefix has the phase of its last block:
its last summand has the unique least valuation. But the block itself is
$2^{\beta_l}3^{\alpha_r}S_{[l,r]}$. Consequently

$$
v_3(S_{[l,r]})=v_3(m_{r+1})=:e,\qquad C=S_{[l,r]}/3^e.
                                                               \tag{5}
$$

Its binary valuation is exactly $\beta_l$, since $S_{[l,r]}$ is odd.
The preceding prefix has phase
$\alpha_r+D_{[l,r]}+v_3(m_l)$, so the phase drop and primitive
endpoint bank are

$$
D'=D_{[l,r]}+v_3(m_l)-v_3(m_{r+1}),\qquad
\operatorname{out}(m_{r+1}).                         \tag{6}
$$

This also proves the statement for the first block after any original-source
absorption: the absorbed source is precisely an actual prefix in (2).
Substitute (4)--(6) into (1) to obtain both claimed lower bounds and

$$
2^{o'}C3^e<2^{G'}3^{o'},\qquad
K'-\log_2 C\leq d_{r+1}+1+e\log_2 3.                \tag{7}
$$

Over all surviving blocks,

$$
\sum\log_2 C_j=\sum\log_2 S_j-(\log_2 3)\sum e_j,
\quad
\sum D'_j=D_{\rm tail}+v_3(m_J)-v_3(m_k),             \tag{8}
$$

where $J$ is the first unabsorbed raw index. The debt telescopes in the
second identity; its sum in the first does not telescope.

For the merge assertion, the left block ending at $i$ has phase at
least $\alpha_i$, and the right block has phase
$\alpha_r+v_3(S_{[i+1,r]})$. If their difference is less than $h$,
then, since phases are integers,

$$
v_3(S_{[i+1,r]})\geq D_{[i+1,r]}-h+1.
$$

Write $D_{[i+1,r]}=d_{i+1}+o'$. The strict upper bound in (1) gives
$3^{d_{i+1}-h+1}<2^{G'-o'}$. Internal odd runs cancel in $G'-o'$,
leaving exactly $\sum_{u=i+1}^r(G_u-o_u)$. An absorbed source has phase
$\alpha_{l-1}+v_3(m_l)\geq\alpha_{l-1}$, so the same proof applies
to its first absorbed block. This argument keeps any additional cancellation;
it never replaces a ternary valuation by the minimum of two equal valuations.

If the right block is a singleton and $2G_{i+1}<3d_{i+2}$, the last
inequality additionally forces
$3d_{i+2}>2((\log_2 3)(d_{i+1}-h+1)+o_{i+1})$.
It is a local restriction, not a cumulative debt bound.
