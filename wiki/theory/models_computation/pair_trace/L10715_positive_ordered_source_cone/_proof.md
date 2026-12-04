---
name: theory/models_computation/pair_trace/L10715_positive_ordered_source_cone/_proof
desc: "Positive ordered phase rows attain a bounded real center; their primitive arithmetic price remains open."
tags: []
sources: []
created: 2026-10-29T06:50:00Z
updated: 2026-10-29T06:50:00Z
---

# theory/models_computation/pair_trace/L10715_positive_ordered_source_cone/_proof

***

## Definitions and construction

Write $e_n=x_n\bmod2$, $o_n=\sum_{j<n}e_j$ and
$a_n=\theta_{n+1}-\theta_n=e_n/(3\lambda_n)\ge0$.
Fix $M\ge1$ and set

$$
v_j=(a_j,\ldots,a_{j+M-1}),\qquad D_j=v_j-v_{j+1}.
$$

We first construct a finite rational nonnegative solution

$$
\sum_{j<h}z_jD_j=v_h.                                      \tag{1}
$$

Put $q_n=1/\lambda_n$. Directly in either parity,
$q_{n+1}-q_n=q_n-4a_n$. Summing and using the hypotheses gives
$\sum_{n\ge0}q_n=4(Z-m)-1<\infty$. Thus $a_n\to0$ and the
tail telescopes absolutely. The vector $\lambda_jD_j$ depends only
on the length-$(M+1)$ parity word starting at $j$. Denote its finitely
many occurring types by $d_\sigma$. Choose $h$ after the first occurrence
of every type that ever occurs, and representatives $p_\sigma<h$.
Then

$$
v_h=\sum_\sigma\beta_\sigma d_\sigma,\qquad
\beta_\sigma=\sum_{\substack{j\ge h\\\operatorname{type}(j)=\sigma}}q_j.
$$

The real coefficients $z_{p_\sigma}=\lambda_{p_\sigma}\beta_\sigma$
solve (1). Since the type remembers its first parity,
$\sum z_ja_j=Z-\theta_h$. A zero vector type necessarily has first
parity zero, so removing it loses neither a constraint nor objective value.

There is a rational nonnegative solution with at most $M$ nonzero
coordinates and objective $\sum z_ja_j\le Z-\theta_h$. Indeed, if the
positive support columns are dependent, move along a relation in a direction
with nonpositive change of this nonnegative objective and with a negative
coordinate. Such a direction always exists: for a relation of one sign
subtract that sign, and for a mixed relation choose the favorable orientation.
Stop at the first vanishing coordinate. Iterating leaves independent support
columns. Their unique solution to the rational system is rational, and the
objective has not increased. This argument does not bound $h$ or denominators.

## Ordered signs and actual phases

Define $u_0=-z_0$, $u_j=z_{j-1}-z_j$ for $0<j<h$, and
$u_h=1+z_{h-1}$. Then

$$
\sum u_j=1,\quad \sum_{\ell\le j}u_\ell=-z_j\le0\ (j<h),\quad
\sum_{j=0}^h u_ja_{i+j}=0\ (i<M).
$$

Summation by parts, with the terminal term kept, gives

$$
\Theta=\sum u_j\theta_j=\theta_h+\sum_{j<h}z_ja_j,
\qquad m\le\Theta\le Z.                                  \tag{2}
$$

The carry constraints imply that $\sum_j u_j\theta_{i+j}=\Theta$
for every $0\le i\le M$. Use the actual phases

$$
s_j=\max_{0\le i\le M}(o_{i+j}-o_j-o_i),\qquad
w_{ij}=3^{s_j+o_i-o_{i+j}+o_j}.
$$

Choose $\alpha>0$ rational so that
$f_j=\alpha u_j/(3^{s_j}\lambda_j)$ are integers. One may divide
their whole coefficient gcd and change $\alpha$ accordingly. Then

$$
W_i=\sum_jf_jw_{ij}x_{i+j}=\alpha\lambda_i\Theta.
$$

Equivalently these rows kill $E_{ij}=e_{i+j}w_{i+1,j}$.
All $W_i$ are integers, and $2W_{i+1}=3^{e_i}W_i$. Hence
$2^M\mid W_0=\alpha\Theta>0$.
This is the phase identity supplied by
[[theory/models_computation/pair_trace/L10714_phase_weighted_quotient_transport/_index|L10714]].

## Complete source price

Let $c_j=2^jx_j-3^{o_j}m\in\mathbb Z$. Expansion at the original source gives

$$
A=\sum_jf_j3^{s_j+o_j}2^{h-j}=2^h\alpha,\qquad
B=\sum_jf_j3^{s_j}c_j2^{h-j}=A(\Theta-m).
$$

Thus $A,B$ are integers, $A>0$, $B\ge0$, and $Am+B=2^hW_0$.
Write $g=\gcd(A,B)=2^\nu g_{\rm odd}$, $(a,b)=(A/g,B/g)$ and
$L=M+h-\nu$. When $L\ge0$, the exact conclusion is

$$
2^L\mid am+b,\qquad 0<am+b\le aZ.                         \tag{3}
$$

The missing strict supplier would give

$$
\frac{\alpha Z}{g_{\rm odd}}<2^M,
\quad\text{equivalently}\quad aZ<2^L.                     \tag{4}
$$

If (4) held then $L>0$, since $aZ\ge am\ge1$, and it would contradict
(3). No assertion of (4) is part of this theorem. Whole source content is
different from coefficient content; an even source factor debits precision.
The construction uses only types from one fixed ordinary source. It supplies
no translation-uniform constant, no Haar substitution, and no finite upper
bound on the first occurrence positions.
