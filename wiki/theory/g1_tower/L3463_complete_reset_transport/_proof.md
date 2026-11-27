---
name: theory/g1_tower/L3463_complete_reset_transport/_proof
desc: Coupled source and prefix transport, coefficient norm comparisons, and the distinct-even-state product estimate.
tags: []
sources: []
created: 2026-10-27T17:30:00Z
updated: 2026-10-27T17:30:00Z
---

# theory/g1_tower/L3463_complete_reset_transport/_proof

## Conventions and the coupled prefix

The shortcut map is $T(x)=(3x+1)/2$ on odd positive integers and
$T(x)=x/2$ on even ones. At a maximal odd-run reset write
$x=2^d M_s-1$ and keep one original positive integer bank $M$, with
$M_s=(3^S M+E)/2^T$, $E\ge0$. The actual reset series has
$f=\Phi(2/3)=-3^d M_s$ in $\mathbb Z_2$.
Write $K(D,L)$ for rational polynomial pairs of degree at most $D$
with $Q\Phi-P=O(X^L)$, normally $L>D$. Evaluation means
$(A,B)=(3^DP(2/3),3^DQ(2/3))$. Set

$$
 a=2^T,\quad b_0=3^d E,\quad c=3^{S+d},\quad b=b_0+c,
 \qquad W_v(Z)=aA+b_0B+cBZ.
$$

The full coefficient one-norm and Euclidean norm are

$$
 C_D(P,Q)=\sum_{j=0}^D2^j3^{D-j}(a|p_j|+b|q_j|),
 \qquad
 E_D(P,Q)^2=\sum_{j=0}^D2^{2j}3^{2(D-j)}(a^2p_j^2+b^2q_j^2).
$$

A complete block of resets satisfies
$\Phi=F+2^GX^r\Psi$, where $F\ge0$, $\deg F<r$,
$G$ counts even steps and $r$ sums the succeeding reset depths.
For a single reset of even gap $g$ and next depth $d'$, one has
$F=2^g-1$, $G=g$, $r=d'$. Concatenation gives the general identity.
Put $K=3^rF(2/3)\in\mathbb Z_{\ge0}$. Substituting the bank
recurrence gives exactly

$$
 a'=a2^{G+r},\quad b_0'=aK+b_0 3^r,\quad c'=c3^r,
 \qquad b'=aK+b3^r.
$$

These are coupled original-prefix weights, not freely chosen parameters.

## Forward transport

For $(P',Q')\in K_\Psi(D,L)$, take
$Q=Q'$ and $P=FQ'+2^GX^rP'$. Then
$Q\Phi-P=2^GX^r(Q'\Psi-P')$, giving the stated degree and
contact. Its evaluated row is

$$
 v=(2^{G+r}A'+KB',3^r B'),\qquad W_v=W'_{v'}.
$$

The error identity is
$A-fB=2^{G+r}(A'-\Psi(2/3)B')$. Thus the local precision
shift is exactly compensated by the prefix clock. Full content and all
roots are preserved. This is an algebraic identity for rational lifts;
integer rows and their precision must still be warranted independently.

For $J_D(R)=\sum_j2^j3^{D-j}|R_j|$, convolution gives
$J_{D+r}(FQ')\le KJ_D(Q')$ and
$J_{D+r}(2^GX^rP')=2^{G+r}J_D(P')$.
Consequently $C_{D+r}(P,Q)\le C'_D(P',Q')$.

For the Euclidean comparison put $\eta=aK/b'<1$. In weighted
coefficient coordinates the $P'$ channel is an isometric shift, the
convolution from $Q'$ to $P$ has operator norm at most $\eta$, and
the $Q$ channel has norm factor $1-\eta$. If the input channel norms
are $u,v$, the output square is at most

$$
 (u+\eta v)^2+(1-\eta)^2v^2\le(1+\eta)(u^2+v^2).
$$

The last inequality follows by completing the associated two-dimensional
quadratic form; its difference matrix has nonnegative diagonal and
determinant $2\eta^2(1-\eta)$. This prices the entire block.

## Backward transport

Suppose $(P,Q)\in K_\Phi(D,L)$ and $L-r>D$. Set

$$
 Q'=Q,\qquad P'=(P-FQ)/(2^G X^r).
$$

The first $r$ coefficients of $P-FQ$ vanish by contact, so this is a
rational polynomial pair. Its degree is at most $D$, and its contact is
$L-r$. Evaluation at degree $D$ gives

$$
 v'=((3^rA-KB)/2^{G+r},B),\qquad W'_{v'}=3^rW_v.
$$

If $v$ is integral and $A-fB\in2^e\mathbb Z_2$ for
$e\ge G+r$, then $3^rf-K=2^{G+r}\Psi(2/3)$ shows that
the displayed numerator is divisible by $2^{G+r}$. Thus $v'$ is
integral and its independently inherited precision is at least
$e-G-r$. Rational coefficient clearing uses L3461; it adds no
primitive precision.

The triangle inequality yields

$$
 C'_D(P',Q')\le3^r\kappa C_D(P,Q),\qquad
 \kappa=1+2(a/b)F(2/3).
$$

Indeed, after division by $3^r$, the $P$ contribution is unchanged,
the subtracted convolution costs at most $(a/b)F(2/3)$ times the
old $Q$ contribution, and the new $Q$ weight is multiplied by
$1+(a/b)F(2/3)$. For the Euclidean norm, set
$k_0=(a/b)F(2/3)$. The two channel norms after the same division
are bounded by $(u+k_0v,(1+k_0)v)$. Its operator norm is at most
$1+\sqrt2 k_0\le\kappa$.

The scalar $3^r$ is exactly a common odd factor of the entire new
bank polynomial. Dividing full content therefore cancels it. Both
normalized costs grow by at most $\kappa$, and every homogeneous
primitive-bank root guard survives. Padding degree by $j$ likewise
multiplies evaluation, cost and bank content by $3^j$; it is
projectively free but does not add contacts.

## Distinct even states bound the whole block

Put $y=x+1$. An odd step sends $y$ to $3y/2$; an even step sends
it to $(y+1)/2$. Over the complete block let

$$
 \Pi=\prod_{t:\,x_t\ \mathrm{even}}\left(1+\frac1{x_t+1}\right).
$$

Comparing this multiplicative identity with the affine reset identity
gives
$\Pi=1+F(2/3)/(3^dM_s)$. On a divergent orbit all states are
distinct: a repeat would make the deterministic orbit eventually
periodic. Sort the $G$ even states increasingly. The $i$th is at
least $2i$ for $1\le i\le G$, so

$$
 \Pi\le W_G:=\prod_{i=0}^{G-1}\frac{2i+4}{2i+3},
 \qquad W_G^2\le G+1.
$$

The second inequality follows by induction from $W_0=1$, since
$(G+1)(2G+4)^2\le(G+2)(2G+3)^2$; the difference after
division by $G+2$ is one. Furthermore

$$
 (a/b)F(2/3)
 =\frac{3^SM+E}{3^S+E}(\Pi-1)\le M(\Pi-1).
$$

Hence $\kappa\le1+2M(\sqrt{G+1}-1)\le2M\sqrt{G+1}$.
The original $M$ stays fixed, including for a block starting at a later
cut. No short-block selector is needed for this cost estimate.

For the $1\leftrightarrow2$ cycle, two occurrences of even state 2
give $\Pi=(4/3)^2$ and $\Pi^2=256/81>3$. Thus distinctness
cannot be dropped. The proof bounds only transport: it does not imply
fresh direction selection, new precision, or a cofinal contact bound.
