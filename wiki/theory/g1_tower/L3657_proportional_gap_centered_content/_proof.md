---
name: theory/g1_tower/L3657_proportional_gap_centered_content/_proof
desc: Triangular source elimination and three confluent vector families give the divisors.
tags: []
sources: []
created: 2026-10-27T01:40:00Z
updated: 2026-10-27T01:40:00Z
---

# theory/g1_tower/L3657_proportional_gap_centered_content/_proof

***

## A uniform Laurent bound

Work in $\mathcal R=\mathbb Z[1/2,a,a^{-1}]$, put $q=a/2$,
$\nu=q^{10}/8$, and use the clocks and affine extension of
[[theory/g1_tower/L3650_proportional_gap_normalization/_proof|L3650]].
Formal $q$-order and formal $a$-order agree.
Every $y_m$ has order at least $-45$: for $m\ge0$ forward
iteration has no negative powers; for $m<0$ backward iteration
uses powers $q^{S_m}$ and $q^{S_m-S_j}$, $m<j\le0$.
The convex quadratic $S_j$ has minimum $-45$ and maximum on
$[m,0]$ at an endpoint, so those exponents are at least $-45$.
In particular the odd denominator of a specialized entry divides
$a^{45}$, and that of the determinant divides $a^{45n}$.

## Two-factor elimination

Let $Ty_m=y_{m-10}$ and

$$
h_m=q^{m+9}2^{-g_{m-1}},\quad
b_m=\eta(1-2^{-g_{m-1}}),\quad
F_k(T)=(1-\nu^kT)(1-\nu^kT/8).
$$

Then $y_m=h_my_{m-1}+b_m$, $F_0(T)b=0$, and
$Th_m=\nu^{-1}h_mT$. Constant-coefficient shift operators commute.
For $U_l=\prod_{k=0}^{l-1}F_k(T)y$ these facts give

$$
U_{l,m}=h_mF_{-1}(T)U_{l-1,m-1}.                       \tag{1}
$$

Induction yields

$$
\operatorname{ord}_q U_{l,m}\ge
lm-\frac{21l^2+l}{2}-45.                              \tag{2}
$$

The coefficient of $T^j$ in $F_{-1}$ has order
at least $-10j$, $j=0,1,2$. Combining this with the induction
hypothesis in (1) gives the least constant increment
$10-21l$, at $j=2$. The sum of those increments is
$-(21l^2+l)/2$. This proves (2).

For column $j$ apply $U_{l_j}$, with $l_j$ as on the card.
Since $2l_j\le j$, these are unit triangular combinations of
the original columns, so the determinant is unchanged.
The $l_j$ are nondecreasing. The least assignment of row indices
against them is the reverse assignment, giving

$$
\operatorname{ord}_q D_{n,s}\ge
\sum_{j<n}\left[l_j(s+n-1+9j)
              -\frac{21l_j^2+l_j}{2}-45\right]=Q_{n,s}.
$$

The bound can be negative; its $-45n$ term retains the backward
denominators. Grouping ten successive $F_k$ recovers the folded
twenty-factor elimination used in L3651. Fewer factors per fine
step do not give a factor-ten improvement in the asymptotic cost.

## The cyclotomic divisor

For $Y_{ij}=y_{s+i+10j}$, put $x_j=\nu^j$, $z_j=8^{-j}$.
The exact row displacement is

$$
Y_{i+1,j}=h_{s+i+1}x_jY_{ij}
                +\eta-\eta2^{-g_{s+i}}z_j.               \tag{3}
$$

Induction expresses

$$
Y_{ij}=f_i(x_j)t_j+g_i(x_j)+z_jh_i^*(x_j),\qquad
t_j=y_{s+10j},
$$

where $f_i,g_i,h_i^*$ are polynomials in $x$ over $\mathcal R$.
Regard their values for $i=0,\ldots,n-1$ as three vector-valued
polynomials.

Let $\Phi_d$ be the $d$th cyclotomic polynomial, and work locally
at any characteristic-zero root $a_0$ of the numerator of
$\Phi_d(a^{10}/2^{13})$. It is simple and nonzero. With local
parameter $\pi=a-a_0$, the $x_j$ reduce to at most $d$ distinct
roots of unity. Taylor-expand the three vector-valued polynomials
at each of these reductions. For each reduction and Taylor order
$k$, there are at most three vectors, multiplied by scalars
divisible by $\pi^k$.

The factors $t_j$ and $z_j$ are scalar elements of the local ring
(with the indeterminate $M$ retained); they add no vector family.
A nonzero determinant term must choose $n$ distinct vectors.
At most $3d$ are available at each order. Every such term is
therefore divisible by

$$
\pi^{b_d},\qquad b_d=\sum_{j=0}^{n-1}\left\lfloor
                                    \frac{j}{3d}\right\rfloor.
$$

This holds at every root and coefficientwise in $M$.
The numerator of $\Phi_d(a^{10}/2^{13})$ is monic in $a$,
with coefficients in $\mathbb Z[1/2]$ and constant term a
unit in that ring. Monic division, or Gauss's lemma after
clearing dyadic denominators, upgrades rootwise divisibility
to divisibility in $\mathcal R$; localizing at $a$ adds no issue.
Different cyclotomic numerators have disjoint roots.

Finally,

$$
b_d=\sum_{k\ge1}(n-3dk)_+.
$$

Factoring each $a^{10m}-2^{13m}$ cyclotomically shows that
the product with these exponents is precisely

$$
E_n(a)=\prod_{1\le m<n/3}(a^{10m}-2^{13m})^{n-3m}.
$$

This is a lower divisor; the full leading Vandermonde need not
divide all coefficients.

## Simultaneous normalization and size

At any odd integer $a>2$, $E_n(a)$ is odd and coprime to $a$.
Thus the two divisors combine, after clearing a sufficiently large
power of two, to the integer polynomial on the card. This also
works when $Q_{n,s}<0$.

For fixed $c\ge0$ and $s=-cn+O(1)$, a Riemann-sum evaluation of
the piecewise linear optimal $l_j/n$ gives
$Q_{n,s}=Q(c)n^3+O(n^2)$, where

$$
Q(c)=
\begin{cases}
((1-c)^2+9(1-c)+27)/42-(1-c)^3/189,&0\le c\le1,\\
(10-c)^3/1134,&1\le c\le10,\\
0,&c\ge10.
\end{cases}
$$

More explicitly $l_j/n=\min(t/2,\max(0,(1-c+9t)/21))+O(1/n)$,
$t=j/n$; integrate
$l(t)(1-c+9t)-(21/2)l(t)^2$ over $[0,1]$.
At odd integer $a>2$, $\alpha=\log_2 a$,

$$
\log_2 E_n(a)=\frac{5\alpha}{27}n^3+O(n^2),
$$

because $\sum_{m<n/3}m(n-3m)=n^3/54+O(n^2)$ and the
logarithms of $1-(2^{13}/a^{10})^m$ contribute only $O(n)$.
Neither this asymptotic nor finite excess contents proves maximality.
