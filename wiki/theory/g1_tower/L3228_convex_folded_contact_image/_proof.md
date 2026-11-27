---
name: theory/g1_tower/L3228_convex_folded_contact_image/_proof
desc: "Telescoping block boundaries, extreme matchings and an explicit integral kernel basis identify the source image."
tags: []
sources: []
created: 2026-10-27T23:20:00Z
updated: 2026-10-27T23:20:00Z
---

# theory/g1_tower/L3228_convex_folded_contact_image/_proof

***

All coefficient calculations in this proof take place over $\mathbb Z_2$.
The increasing positive increments make $w_k\to\infty$, so $F(1)$
converges. With columns indexed by $i=0,\ldots,m$, put

$$
C_{r,i}=\sum_{t=s_r}^{s_r+L-1}a_{t-i}\quad(1\le r<m),
\qquad V_i=-\sum_{k=0}^{p-i}a_k.
$$

The first term in each block is uniquely least, so
$\nu_2(C_{r,i})=w_{s_r-i}$. For increasing rows and columns,
strict convexity makes the equally ordered matching uniquely least
in every square subdeterminant. An exchange of any inversion decreases
the exponent sum strictly. Among maximal minors of $C$, the least
valuation is attained at columns $2,\ldots,m$ and equals

$$
d_C=\sum_{r=1}^{m-1}w_{s_r-r-1}.
$$

This proves contact rank $m-1$. Empty determinants have value one when
$m=1$.

Adjoin the evaluation rows $(1,\ldots,1)$ and $(V_0,\ldots,V_m)$.
Replace every noninitial column by its difference from its predecessor,
using the original columns (or performing the operations right to left).
Expanding the constant row leaves a first row $a_{s_1-i}$ and contact
rows $a_{s_r-i}-a_{s_{r+1}-i}$, for $i=1,\ldots,m$.
Successive elementary row operations give the exact identity

$$
\left|\det\begin{pmatrix}1&\cdots&1\\V_0&\cdots&V_m\\&C&\end{pmatrix}\right|
=\left|\det(a_{s_r-i})_{r,i=1}^m\right|.
$$

The right determinant has uniquely least exponent sum
$d_E=\sum_{r=1}^m w_{s_r-r}$. By
[[theory/g1_tower/L3221_evaluated_contact_image_ideal/_index|the saturated-kernel image determinant identity]],
the evaluated image has index $2^{d_E-d_C}=2^P$ in $\mathbb Z_2^2$.
This establishes rank and index, but still needs the actual source.

Solve the contact equations on columns $2,\ldots,m$ with $b_0,b_1$
free. Every Cramer replacement of one of those columns by column zero
or one has strictly larger minimum exponent sum than $d_C$.
Thus all solved coordinates are integral and even when either free
coordinate is one and the other zero. These two solutions form a
$\mathbb Z_2$ basis of the full coefficient kernel, and both have odd
$U=\sum_i b_i$.

The imposed blocks cover every index from $p+1$ through $s_m-1$.
For the basis vector with $b_1=1,b_0=0$, border the contact matrix
with the remainder row $(a_{k-i})$ on support $1,\ldots,m$.
For $k\ge s_m$ the least determinant exponent is

$$
\sum_{r=1}^{m-1}w_{s_r-r}+w_{k-m}.
$$

Subtracting $d_C$, the first uncovered coefficient at $k=s_m$
has valuation $P$. Later coefficients have strictly larger valuation.
Therefore $UF(1)+V$ has exact valuation $P$.
For the other basis vector use support $0,2,\ldots,m$; the first
row's match changes from column one to column zero. Its value has
valuation $P+w_{s_1}-w_{s_1-1}>P$.

All kernel values therefore lie in $2^P\mathbb Z_2$, with one
generating that ideal. The image is contained in the actual-source
congruence lattice, whose index is also $2^P$; equality follows.
This proves all the stated assertions.

For gap-one depth tapes a useful specialization is
$a_k=2^{e_k+(D+1)k}/3^{e_k+Dk}$. Here the evaluation point has been
absorbed into the coefficient variable. The resulting integral
coefficient lattice differs from the lattice of polynomials evaluated
at $z=2(2/3)^D$. The two presentations must not share a determinant
cutoff without the corresponding lattice change. Neither presentation
supplies an Archimedean height bound from this local proof.
