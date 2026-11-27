---
name: theory/g1_tower/L3663_proportional_gap_rational_image/_proof
desc: Rational normalization gives an exact denominator, uniform dyadic lower value and rank-two
  affine image. Proof and scope.
tags: []
sources: []
created: 2026-10-27T12:29:05Z
updated: 2026-10-27T12:29:05Z
---

# theory/g1_tower/L3663_proportional_gap_rational_image/_proof

***

Write $\mathcal F=\mathbb Q(t)$, $t^{20}=2$, and $\mathcal O=\mathbb Z[t]$.
Use the positive root only for ordinary norms, and the totally ramified
extension of $\mathbb Q_2$ for dyadic values. Normalize $v_2(t)=1/20$.
Define $\pi:\mathcal F\to\mathbb Q$ on the power basis by

$$
\pi(1)=\pi(t^3)=1,\qquad
\pi(t^8)=\pi(t^{11})=\pi(t^{15})=\pi(t^{16})=2,
$$

with the other basis values zero. Put
$r=t^{26}/a$, $z_0=t^{295}/a^{11}$, $z_1=z_0a/2$,
$b=(a/2)^{10}$ and $\Theta(z)=\sum_{k\ge0}r^{k(k-1)/2}z^k$.
Then the original bank of L3650 is

$$\rho=\frac{\eta}{a^{10}}\pi\bigl(\Theta(z_0)-b\Theta(z_1)+b\bigr). \tag{1}$$

To verify this identity in the dyadic extension, the $t$ exponent of
$r^{k(k-1)/2}z_0^k$ is $13k^2+282k$, whose residues over a period are
$0,15,16,3,16,15,0,11,8,11$. The projection supplies exactly the periodic
correction in L3650's $G_k$; explicitly

$$\pi(a^{-10}r^{k(k-1)/2}z_0^k)=2^{R_k+k}/a^{S_{k+1}}.$$

The projected index $k+1$ term multiplied by $b(a/2)^{k+1}$ is $2^{g_k}$
times the projected index $k$ term. After the index-zero correction in (1), the resulting series is
$-\eta\sum_{k\ge0}(2^{g_k}-1)2^{R_k+k}/a^{S_{k+1}}$,
exactly L3650's reset series because $S_{k+1}-10=S_k+k$.
The index-shift identity follows directly from
$R_{k+1}-R_k=d_k+g_k$ and $d_{k+1}=11+k$.

In the power basis the twenty terms have distinct fractional valuations.
The least possible loss under $\pi$ is $3/20$, attained at $t^3$; hence

$$v_2(\pi(F))\ge\lceil v_2(F)-3/20\rceil. \tag{2}$$

## Exact rational image

For $H$ in the statement and $HU=\sum_i f_i v^i$, define

$$
A_U(z)=\sum_i f_i r^{-i(i+1)/2}z^i,\qquad
B_{s,U}(z)=[A_U(z)\Theta(z_sz)]_{\le m},
$$

$$C_U=\eta a^{-10}\bigl(B_{0,U}(1)-bB_{1,U}(1)+bA_U(1)\bigr).$$

For $k\ge\deg(HU)$, the coefficient of $z^k$ in the untruncated product is

$$r^{k(k-1)/2}z_s^k H(r^{-k}/z_s)U(r^{-k}/z_s). \tag{3}$$

It vanishes for $m<k\le m+h$. If $A_U(1)$ is rational, it commutes
with $\pi$, so $A_U(1)\rho-\pi(C_U)$ is the projected remainder in (3).
No inverse of $A_U(1)$ enters.

For $U=t^ev^j$, record the nineteen nonconstant power-basis coordinates
of $t^eA_{v^j}(1)$ followed by
$(-\pi(t^eC_{v^j}),(t^eA_{v^j}(1))_0)$.
Clear the common denominator $D$. The integer row lattice intersected
with zero in its first nineteen coordinates is precisely the asserted
integer image on the last two coordinates. Unimodular integer HNF
computes this intersection and its image, without using bank digits.

## Complete common denominator

Set $A_j=A_{v^j}(1)$, $C_j=C_{v^j}$ and

$$
\alpha_j=\frac{(N+j)(N+j+1)}2,\quad
\beta_j=(N+j)(m+11)-\frac{m(m+21)}2-10,
$$

$$\gamma_j=13m^2+282m-(N+j)(26m+295).$$

At the dyadic place the constant coefficient of $H$ has exact order

$$20v_2(H_0)=-52hm-26h^2-596h.$$

Omitting $i$ of its roots raises the order by at least
$i(26(m+1)+275)$ in this normalization. The subsequent twist in $A_j$
subtracts $13i(i+2j+1)$; for $m\ge N+\ell$ this leaves a strictly
positive difference if $i>0$. Thus the $i=0$ term is uniquely least,
with order $20v_2(H_0)-13j(j+1)$.
In each bracket defining $C_j$ the constant term is $1$; its other
terms have positive dyadic order, the smallest possible being $75/20$.
Consequently the same least order applies. Taking all coordinates
and $0\le j\le\ell$ proves the exact exponent $d$ stated for $D$.
Multiplication by $t^e$, $0\le e<20$, cannot worsen it.

Every odd denominator is a power of $a$. In the ring with powers of two
inverted, coefficientwise leading terms are

$$
a^{-\alpha_j}A_j\equiv t^{-26\alpha_j}\pmod a,\qquad
a^{-\beta_j}C_j\equiv\eta t^{\gamma_j}(1-t^{-6})\pmod a. \tag{4}
$$

Here reduction modulo $a$ means discarding terms with an additional
factor $a$; for a prime $p\mid a$, the leading orders are multiplied
by $v_p(a)$. To check (4), the cheapest root of $H$ in $a$-order is
$r^{-(m+1)}/z_1$, of order $m+11$; all others have strictly larger
order. In $A_j$ the unique least contribution is $i=N$.
In $B_{0,j}$ the last partial-sum terms with $i=N,N-1$ tie, with the
second divided by the first equal to
$-r^{-1}z_0/z_1=-t^{-6}$. Removing two or more roots costs an
additional $a$-factor. Earlier partial-sum indices also cost more.
The second source in $C_j$ is at least $m-(N+j)+10$ powers higher,
and the $bA_j$ correction is higher as well. This proves (4).
Choose $e$ so that $\gamma_j+e\equiv0\pmod{20}$. Then the projection
of its leading term is a power of two, because $\pi(1-t^{-6})=1$.
Thus the odd denominator exponent $\max(0,-\beta_0)$ is attained.
Both prime parts of the complete common denominator are now accounted for.

## Uniform lower value

Let $k_0=m+h+1$ and $L=N+\ell$. For $k\ge k_0$, the dyadic order of
$v=r^{-k}/z_s$ is strictly smaller than that of every root of $H$.
The smallest separation, between the two source types at adjacent
indices, is $3/10$. Hence $v_2(H(v))=Nv_2(v)$ and, since $U\in\mathcal O[v]$,
$v_2(U(v))\ge\ell v_2(v)$.
The second source gives the smaller bound; its $z_1$ order is $275/20$
and its multiplier $b$ has order $-10$. The resulting order increases
strictly with $k$. Combining the first omitted term with (2) proves

$$
v_2(Q(\rho))\ge d+
\left\lceil\frac{26\{k_0(k_0-1)/2-k_0L\}+275(k_0-L)-203}{20}\right\rceil.
$$

This includes the zero output. Dividing by complete content subtracts
its dyadic order from the lower value and its full logarithm from the norm.
No exact tail cancellation or nonvanishing is assumed.

## Rank two

For $\ell\ge1$, put $W=A_1C_0-A_0C_1$. The two leading orders in (4)
differ by

$$(\alpha_0+\beta_1)-(\alpha_1+\beta_0)=m-N+10>0.$$

The lower coefficient is a nonzero monomial multiple of $1-t^{-6}$,
so $W\ne0$. The field vectors $(A_0,C_0),(A_1,C_1)$ are independent.
Taking $(u_0,u_1)=(A_1z,-A_0z)$ makes $A=0$ and $C=Wz$.
Multiplication by $W$ is invertible and $\pi(1)=1$, so this supplies
a nonzero rational constant output. A second vector has $A=1$.
Clearing rational denominators puts multiples of both in $\mathcal O^2$.
The integer image therefore has rank exactly two. This proves algebraic
independence of output directions, not a short-basis theorem.

## Controls and integrality

For the actual constant-depth banks $(a,\eta,d,g,M)=(3,-1,2,1,1)$
and $(5,1,2,3,1)$ the correctly normalized generating function is
$\Phi(z)=(1-q)/(1-qz)$, $q=2^{d+g}/a^d$. Its tail is killed by
$v-q^{-1}$. Thus rationally normalized forms are multiples of $x-1$,
and their output image has rank at most one. The growing-clock
hypotheses above are essential. The multiplier-five chart also requires
$2^dM\equiv\eta\pmod3$.

Only after a short output and integer nonvanishing are supplied can one
substitute the same positive integer $M=\rho$. A real theta value,
a rational bank, or changing finite realizers does not supply that premise.
