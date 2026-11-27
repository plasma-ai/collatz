---
name: theory/g1_tower/L3222_convex_contact_image_places/_proof
desc: "Exact dyadic source precision and triadic denominator for convex moments. Proof."
tags: []
sources: []
created: 2026-10-27T21:00:00Z
updated: 2026-10-27T21:00:00Z
---

# theory/g1_tower/L3222_convex_contact_image_places/_proof

***

The integer kernel localizes to the complete contact kernel at each
prime, by exact localization of its defining rational equations.
At two all coefficients and $z$ are integral, so
[[theory/g1_tower/L3221_evaluated_contact_image_ideal/_index|L3221 computes the image determinant]].
This is the integer kernel completed at two, not a completion of
$\mathbb Z[1/6]$, which already inverts two.

## Dyadic determinant and source

For a Hankel rectangle $(f_{1+i+j})$ with $r$ consecutive rows,
strict convexity makes the reversing permutation the unique
minimum-weight determinant term in its first $r$ columns.
Its valuation is $r e_r$. An exchange of any two equally ordered
row and column indices strictly decreases the exponent sum.
Any later choice of columns has ordered indices at least
$0,\ldots,r-1$, so cannot give a smaller value. Consequently

$$
\nu_2\Delta_r=r e_r.
$$

This proves the required ranks. Reversing the columns of the two
contact rectangles in L3221 and using $\nu_2(z)=D+1$ gives
$\nu_2\Delta_2(I)=P$.

A determinant alone does not identify the source. Set $b_0=1$
and solve the $c$ contacts for a polynomial of degree at most $c$.
The denominator determinant in Cramer's rule has unique minimum
valuation $c e_N$. Replacing column $i$ by column zero gives
$i$ exponents $e_{N+1}$ and $c-i$ exponents $e_N$.
For every $k\ge N+c+1$, the bordered remainder determinant has
unique minimum exponent $c e_{N+1}+e_{k-c}$. Thus

$$
\nu_2(b_i)=i(e_{N+1}-e_N),\qquad
\nu_2([BF]_k)=c(e_{N+1}-e_N)+e_{k-c}.
$$

When $c=0$, these statements reduce to $B=1$ and $[BF]_k=f_k$.
Clear an odd denominator, leaving $b_0$ odd. Since $z$ is even,
$U=B(z)$ is odd. The first remainder term has strictly smaller
valuation than all subsequent ones, so this image vector has
evaluation valuation

$$
P_0=(N+c+1)(D+1)+(c+1)e_{N+1}-c e_N>P.
$$

The inequality follows because
$(c+1)e_{n+1}-c e_n=e_n+(c+1)(e_{n+1}-e_n)$
strictly increases with $n$, and $N>c$.
For this vector $u=(U,V)$ and any image vector $v=(U_v,V_v)$,

$$
U(U_vF(z)+V_v)-U_v(UF(z)+V)=\det(u,v).
$$

Its right side is divisible by $2^P$, so every image evaluation
is divisible by $2^P$. Both the image and the asserted source
congruence have index $2^P$ in $\mathbb Z_2^2$; hence they agree.
In particular the evaluation ideal attains valuation $P$.
This whole argument uses only the valuations of the moments: the
unique minimum terms prevent cancellation for arbitrary odd units.
It also uses only $\delta=\nu_2(z)\ge1$ from the evaluation point.
For any such rational $z$, replace $D+1$ by $\delta$ in
$P$ and $P_0$. This includes $z=2$ in the grouped-cycle
control. The following triadic assertion retains its stated
$z=2(2/3)^D,\ D\ge1$ hypotheses.

## Triadic denominator and image

At three, solve the contacts for $b_0,\ldots,b_{c-1}$, leaving
$b_c,\ldots,b_N$ free. Strict convexity makes the least-valuation
determinant term unique, with valuation

$$
-\sum_{\ell=1}^{c}e_{g+2\ell}.
$$

For a Cramer numerator replacing column $i<c$ by $j\ge c$,
the largest possible moment exponent sum occurs at $j=c$.
The loss from the denominator's sum is then

$$
\sum_{\ell=1}^{c-i}
   (e_{g+2\ell}-e_{g+2\ell-1})
\ \ge\ e_{N-i}-e_g.
$$

For the inequality, compare its $\ell$-th increment with
$e_{g+\ell}-e_{g+\ell-1}$, and use $N-i=g+c-i$.
Thus the solved coefficients are integral and
$\nu_3(b_i)\ge e_{N-i}-e_g$ for $i<c$.
Every integral choice of the free coefficients gives an integral
kernel element, and every integral kernel element arises this way.

Every coefficient of $A_B$ of degree at most $N$ has valuation
at least $-e_g$: for $i<c$ use the displayed bound and
$e_{k-i}\le e_{N-i}$; for $i\ge c$, use $e_{k-i}\le e_g$.
Therefore

$$
\nu_3(B(z))\ge-DN,\qquad
\nu_3(A_B(z))\ge-DN-e_g.
$$

Only powers of three occur in the evaluated rational pairs for
integer $B$. This proves that $L$ is an integer lattice and
that its three-adic completion lies in
$3^{e_g}\mathbb Z_3\times\mathbb Z_3$.

For equality, use the Smith expansion of the augmented contact and
evaluation matrix, after clearing its contact rows at three.
This identity is valid without an integral monic-division change
at the nonintegral $z$. Each coefficient of the $A_B(z)$ row
has its unique least-valuation term at degree $N$. In the
maximal minors, the unique least-valuation assignment gives the
$B(z)$ row column $N$, and the other $c+1$ rows columns
$0,\ldots,c$ in reverse order. Its valuation is

$$
-2DN-\sum_{\ell=0}^{c}e_{g+2\ell}.
$$

To check the column choice, the $B(z)$ exponent cannot exceed
$DN$, and the other rows' moment sum is maximized by the
smallest $c+1$ columns. For those columns, strict convexity
uniquely pairs the largest row with the smallest column.
Both maxima are simultaneously attained by the displayed choice.
Subtracting the contact determinant valuation gives
$\nu_3\Delta_2(I)=-2DN-e_g$. Scaling gives
$\nu_3\det L=e_g$. The containing lattice has precisely this
index, proving equality, and the second coordinate attains a
three-adic unit after clearing. The denominator exponent is exact.
The same calculation includes the empty contact system $c=0$.

Multiplication of $f_k$ by integers coprime to six changes
neither place's unique leading determinant terms and adds no
denominator primes. This proves the asserted two-place extension.
It asserts no formula for the remaining odd-prime index.
