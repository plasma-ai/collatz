---
name: research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/normal_selection_limits
title: Normal-order selection limits and paid staircase transformations
desc: Weighted homogeneous shortness, a pure-power change of series and truncation products retain exact limitations; signed affine lifts still owe their integral price.
created: 2026-10-29T05:03:34Z
updated: 2026-10-29T07:46:42Z
---

# Normal-order selection limits and paid staircase transformations

The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/selected_source_characters|source-character sketch]]
needs an inexpensive escaping form at its exact normal orders. The
arguments below are author-recorded repairs and limitations of particular
suppliers, not a solution of
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]]. The
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/prefix_preserving_lifts|prescribed-prefix construction]]
is the live affine alternative; its joint index and correction estimate
remains open.

Keep $\rho=2/3$, $\alpha=\log_2 3$, $\beta=\alpha-1$, the literal
series $F=\sum c_lz^l$ and one unchanged positive integer source
$C=x_0+1$, with $F(\rho)=-C$ in $\mathbb Q_2$. At normal order $n$,
$N=2n-2$, $d=n-1$, $\deg Q_0\leq d$ and $\deg Q_j\leq n-2$
for $1\leq j\leq4$. The finite positive prefix bound of
[[theory/g1_tower/L10454_distinct_source_polynomial_bound/_index|L10454]]
is polynomial in $n$ on a divergent positive orbit. The bounds below
use that finite envelope. The stronger real convergence in
[[theory/g1_tower/L10463_finite_real_source_mass/_index|L10463]]
supports the separate
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/one_sided_source_lifts|one-sided affine consumer]]
and still does not supply a selected price. The integer source evaluation is
$I_C=3^d\sum_{j=0}^4Q_j(\rho)(-C)^j$.

## Weighted homogeneous shortness does not select an evaluation

There are $U=4(n-1)$ coefficients $q_{j,a}$, $0\leq a\leq n-2$.
For $B\geq1$, put each coefficient in
$0\leq q_{j,a}\leq\lfloor B\rho^{-a}\rfloor$. This box has more
than $B^U\rho^{-\sum_{j,a}a}$ points. The image of a cancellation
row $l$ has at most

$$
 B\operatorname{poly}_C(n)\rho^{-l}+1
$$

values: multiply the convolution row by $\rho^l$ and bound its
positive sum by the first four powers of the finite prefix envelope.
For $N=tn+O(1)$ and fixed $1<t<5$, comparison of the two counts
guarantees a nonzero homogeneous vector for some width satisfying

$$
 \log_2 B\leq
 \max\left(0,\frac{\beta(t^2-5)}{2(5-t)}n\right)
 +O_C(\log n).                                      \tag{1}
$$

Indeed the leading logarithmic difference is
$(5-t)n\log_2 B+\beta(5-t^2)n^2/2$, up to
$O_C(n\log n)$. At the exact normal orders, $t=2+O(1/n)$,
the choice $B=1$ itself works eventually. Two equal row images give
a nonzero homogeneous kernel vector with

$$
 \sum_{j,a}|q_{j,a}|\rho^a\leq4(n-1).
$$

Its determined $Q_0$ also has polynomial weighted norm. Neither
conclusion states that its original-source evaluation is nonzero.

This distinction persists for Gaussian selection. Let $\Lambda$ be the
full integral normal kernel, $g=\gcd I_C(\Lambda)>0$, and
$h=(I_C/g)\bmod3$. Apply the diagonal coordinate weights $\rho^a$
to obtain a Euclidean lattice $L$ of rank $r$. Set
$M=C^4+\max(1,\sum_{l<n}c_l\rho^l)^4$. Every selected vector has
weighted $l^1$ norm at least $g/(3^d M)$, hence Euclidean norm at
least $g/(\sqrt U3^dM)$. For the probability $p_h(s)$ that the
Gaussian of mass proportional to $\exp(-\pi\|v\|^2/s^2)$ has
$h(v)\ne0$, splitting the Gaussian exponent and using
$\theta_L(\sqrt2s)\leq2^{r/2}\theta_L(s)$ gives

$$
 p_h(s)\leq2^{r/2}
 \exp\left(-\frac{\pi g^2}{2U3^{2d}M^2s^2}\right).    \tag{2}
$$

The positive nonliteral control
[[theory/g1_tower/L10459_positive_nonrational_source_control/_index|L10459]]
has fixed $C=3$, a bounded envelope, cofinal source escape and
$g\geq2^N$. At polynomial widths the right side of (2) is doubly
exponentially small. Thus a polynomial homogeneous weighted price and
generic row entropy cannot supply Gaussian nonconcentration. A
quantitative estimate using the complete literal ordered powers remains
open.

The same improvement does not rescue the two-form tangent determinant
estimate in degree four. Its optimistic surplus, when $t\geq\sqrt5$,
requires

$$
 (t-2\alpha)(5-t)>\beta(t^2-5).
$$

The difference is
$-\alpha t^2+(5+2\alpha)t-5\alpha-5$, whose discriminant is
$25-16\alpha^2<0$. For $t<\sqrt5$, even zero weighted height
leaves $t-2\alpha<0$. This bounds this determinant estimate only;
it is not a lower bound on every signed normal lift.

## The pure-power staircase has a fully paid change of series

Define $B_l=1+\sum_{i<l}c_i$ and $B(z)=\sum B_lz^l$. Literal
even blocks give $B_l=2^{E_l}$. The exact identities are

$$
 zF=(1-z)B-1,\qquad B(\rho)=3-2C=-D,\qquad D=2C-3>0.
$$

For finite real prefixes,

$$
 \sum_{l=0}^d B_l\rho^l
 =3+2\sum_{i<d}c_i\rho^i-3\rho^{d+1}B_d
 \leq3+2\sum_{i<d}c_i\rho^i.                         \tag{3}
$$

Thus the staircase has a polynomial envelope too. For a form $Q$ of
$X$-degree at most $k$, full coefficient degree at most $d$, and
contact at least $N$ with $F$, set

$$
 H(z,Y)=z^kQ\left(z,\frac{(1-z)Y-1}{z}\right).
$$

It is integral, has coefficient degree at most $d+k$ and contact at
least $N+k$ with $B$. Its padded integer evaluation is

$$
 3^{d+k}H(\rho,-D)=2^k3^dQ(\rho,-C).                 \tag{4}
$$

Conversely, from a form $H$ of coefficient degree $d_H$ use

$$
 \widetilde Q(z,X)=(1-z)^k
 H\left(z,\frac{1+zX}{1-z}\right).
$$

This increases degree by at most $k$, preserves contact and preserves
the padded integer value. The composite is exactly
$z^k(1-z)^kQ$, not an isomorphism of full integral normal kernels.
Starting at normal order $n$ and padding the forward degree to $n+k-1$
leaves a contact deficit $k$ at the new normal order $n+k$.

For $\|Q\|_{\rho,C}=\sum_jC^j\sum_a|q_{j,a}|\rho^a$ and
$C\geq3$, binomial expansion gives the uniform bounds

$$
 \|H\|_{\rho,D}\leq(10/3)^k\|Q\|_{\rho,C},\qquad
 \|\widetilde Q\|_{\rho,C}\leq(5/3)^k\|H\|_{\rho,D}. \tag{5}
$$

For the first, $1+(1+\rho)D\leq(10/3)C$; for the second,
$(1+\rho C)/D\leq5/3$. These comparisons retain all polynomial
coefficients, including $Q_0$. One may apply the qualitative source
escape theorem L10462 directly to the nonrational series $B$ at its
own normal orders. No inexpensive comparison of complete image gcds
at the same order follows from (4).

Monotone powers of two do not give a fixed sign to adjacent Toeplitz
minors. For the unit word below, $B_0=1$, $B_1=B_2=2$ and
$B_5=B_6=2$, $B_7=4$. Thus
$B_1^2-B_0B_2=2$ and $B_6^2-B_5B_7=-4$. A positivity argument
requiring either sign for every such minor fails on a literal word.

## Truncation products fail, while signed evaluated cones survive

For the unit word, the even blocks have length one and successive odd
gaps are $d_i=4+i+t_i$, where $t_i$ is the parity of the binary digit
sum of $i$, starting at $i=1$. Its support begins $0,6,13,20,29$.
Let $P_i$ be a nonempty truncation of $F$, ending at support $a_i$,
and let $b_i$ be the next support. For a nonzero polynomial $S$,

$$
 Q(z,X)=S(z)\prod_{i=1}^k(P_i(z)-X),\qquad1\leq k\leq4,
$$

has contact $\operatorname{ord}_0S+\sum b_i$ and full coefficient
degree at least $\deg S+\sum a_i$, since its constant coefficient is
$S\prod P_i$. With full degree at most $n-1$, its contact is at most
$n-1+4\Delta(n)$, where $\Delta(n)$ is the largest next-support gap
after a support at most $n$. The lower bound
$\sum_{i=1}^j d_i\geq j(j+1)/2+4j$ gives
$\Delta(n)\leq\sqrt{2n}+6$. Hence these products miss normal contact
$2n-2$ for every $n\geq128$. Repeated factors and a nonconstant
$S$ are included. General signed forms lie outside this obstruction.

In particular, imposing a sign on every coefficient is unnecessarily
restrictive. Write $A_j=3^{n-1}Q_j(\rho)$. It suffices that the five
evaluated coefficients satisfy $(-1)^jA_j\geq0$, with at least one
strict inequality: then $I_C=\sum A_j(-C)^j>0$ for every $C>0$.
The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/prefix/_index|exact finite replay]]
retains signed forms with this property at unit orders $32$ and $48$,
of unweighted coefficient norms $23$ and $261$. Their complete
source-image gcds are $2^{67}$ and $2^{102}$, and $I_C/g$ is a unit
modulo three. The same unchanged positive finite source supplies both.
These are witnessed upper bounds, not minimum prices or a cofinal
estimate. They motivate the affine signed repair without supplying
its missing joint index and height bound.

## Controls and scope

The positive nonliteral control defeats generic selection, not a
construction requiring literal ordered powers. Native and negative
rational cycles have zero complete normal source image in the finite
replay. Negative three loses positive-source inequalities; multiplier
five has negative normal allowance $2-\log_2 5$. The native calibration
remains $\Delta(s)=9(s-7)/4096$, with exit $26$ and $C=27$.
The polynomial envelope uses distinct positive states of one integer;
formal words and their changing finite realizers do not supply that
premise. None of the finite witnesses realizes an infinite divergent
orbit or closes the arbitrary-H1 source-character price.
