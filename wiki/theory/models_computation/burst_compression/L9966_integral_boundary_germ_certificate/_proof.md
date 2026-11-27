---
name: theory/models_computation/burst_compression/L9966_integral_boundary_germ_certificate/_proof
title: "An integral boundary-germ certificate for original pair independence: proof"
desc: "Exact argument, controls, and scope of the stated proposition."
tags: []
sources: []
created: 2026-10-29T01:00:00Z
updated: 2026-10-29T01:00:00Z
---

# An integral boundary-germ certificate for original pair independence: proof

***

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/boundary_lifts/conventions|the fixed-word conventions and complete original prices]]. The proof keeps the integral coefficient lattice before
evaluation and the complete original evaluation map.

## The exact zero fibre

For $w\in D_2$, both $w$ and $Sw$ belong to $K$. Directly expanding the
full prefix gives $\mathcal P(Sw)=t\mathcal P(w)$: the difference in the
first coordinate is the normalized row-zero equation for $w$.

Suppose $x\in\Lambda$ has $\mathcal P(x)=0$. The integer polynomial
$X_x(U)=\sum x_kU^k$ has root $a/b$. Because $\gcd(a,b)=1$, Gauss's
lemma gives exact division $X_x=(bU-a)X_u$ in $\mathbb Z[U]$.
Thus $x=(bS-a)u$ with integral $u$ supported through $2n-1$.

To check the extra equation, write $F(X)=\sum_{j\ge0}
q^{\binom j2+C_j}X^j$, $Q_x(X)=X_x(q^MX)$, and
$P_x(X)=\sum_k x_k(q^MX)^k\sum_{j=0}^{M-k}
q^{\binom j2+C_j}X^j$. Its degree is at most $M$ and
$Q_xF-P_x=O(X^{M+n+1})$ by the original equations. Both $Q_x$ and
$P_x$ vanish at $z$. Divide both by $bq^MX-a$. Its nonzero constant
term preserves that formal order, while the numerator degree drops to at
most $M-1$. The divided $Q$ is $Q_u$; truncating $Q_uF$ through degree
$M$ gives $P_u$ with zero coefficient at degree $M$, precisely the
row-zero equation. The subsequent $n$ equations also hold. Therefore
$u\in\Lambda'$. The converse is the shift identity. Hence

$$\ker(\mathcal P|\Lambda)=(bS-a)\Lambda'.$$

At an index where $|u_j|=\|u\|_\infty$, use the next coefficient
$x_{j+1}=bu_j-au_{j+1}$ and $b>a$ to obtain
$\|x\|_\infty\ge(b-a)\|u\|_\infty$.

## Formal quotient coordinates

Put $c=\epsilon_{M-1}$ and take columns
$J=\{1+c,\ldots,n+1+c\}$ on rows $1,\ldots,n+1$.
The constant matrix of $(Y^{\Phi(i-k)})_{1\le i\le n+1,\ k\in J}$ is lower
triangular with diagonal one: $\Phi(-c)=0$ and $\Phi(h)>0$ for
$h<-c$. Thus its determinant is a unit in either formal coefficient
ring. Prescribe $R_0$ and $f_R$, set other free columns to zero, and
solve the $n+1$ equations using this unit inverse. This is an integral
formal section of $\beta$.

If $\beta(R)=0$, write $R=Sw$. The first $n$ equations become the
equations $0,\ldots,n-1$ for $w$, and $f_R=0$ is its row $n$.
Thus $\ker\beta=SG'$, where $G'$ is the formal depth-two kernel.
The unit minors also give the full ranks $n+1$ and $n-1$.

Evaluation at $q\in8\mathbb Z_2$ converges for integral formal series;
the same minor stays odd. The specialized split sequence identifies
$\beta(q)$ with coordinates on
$(\Lambda/S\Lambda')\otimes\mathbb Z_2$ up to an invertible
$\mathbb Z_2$ matrix. Indeed clearing odd denominators in $T(q)$ and
using saturation identifies its integral $2$-adic kernel with the tensor
extension of $\Lambda$; the same argument applies to $\Lambda'$.
Consequently, for $d=\deg R$ and $e=\deg U$,

$$
v_2\bigl(\det_{\Lambda/S\Lambda'}(9^dR(q),9^eU(q))\bigr)
=v_2(\Delta(R,U)(q)).
$$

Both depth-two lattices are saturated in $\Lambda$, since each is the
integer intersection of a rational linear subspace. Each quotient has
rank two. For dependent original pairs a primitive integer combination
of the two rows has zero pair. Its first quotient image is divisible by
$a$, and its second by $b$. At either relevant prime one of the two
combination coefficients is a unit, so the corresponding two-by-two
determinant is divisible by the same prime power. This proves the
certificates and their contrapositive.

## Scope and computation

If one coefficient of $\Delta$ uniquely minimizes
$3j+v_2([Y^j]\Delta)$, this minimum is its evaluated valuation.
Ties need exact evaluation. Terms of degree at least $8n+3$ have
valuation at least $24n+9$, so jets through $8n+2$ suffice for the stated
threshold. This fact supplies no degree or height bound for global rows
having prescribed jets.

[[theory/models_computation/burst_compression/L4470_uniform_rectangular_certificate/_index|The original consumer supplies the full-prefix polynomial cancellation used in the division argument]].
[[theory/models_computation/burst_compression/L4471_rectangular_evaluation_rank/_index|The original rank statement is consistent with the two surviving quotient directions]].
The certificate is sufficient, not necessary for a particular supplied
pair. The concentration example in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/boundary_lifts/_index|the two-direction construction and remaining gaps]] has independent original
pairs while every pair in its displayed family fails this certificate.
