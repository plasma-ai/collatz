---
name: theory/g1_tower/L12224_coupled_reset_images/_proof
desc: "Complete integral elimination, localized image ideals, explicit original norm thresholds, and exact finite-source hypotheses."
created: 2026-10-29T09:29:01Z
updated: 2026-10-29T09:29:01Z
---

# theory/g1_tower/L12224_coupled_reset_images/_proof

Use the notation of [[theory/g1_tower/L12224_coupled_reset_images/_index|L12224]].
All images below use the whole polynomial. Translation by the integral
$A$ is unimodular. Write $R=\mathbb Z_{(2)}$, the rationals with odd
denominator; an odd-saturated integral lattice is its $R$-span intersected
with the integer coefficient lattice. Polynomials used to measure size are
in the original variable $X=-Y$, with norm
$\|P\|_C=\sum_j|[X^j]P|C^j$.

## The literal source

For the shortcut map, an odd step multiplies $(p-2)x+1$ by $p/2$,
and an even step sends that affine quantity $T$ to $(T+1)/2$.
From $x_0=a(km-1)/(p-2)$, the initial even block has exactly length $r$.
The next odd state has affine quantity $km$. Exactly $h$ odd steps
give $Bm$. The relation $Bm+1=2k^3l$ says that the following even block
has length one, and that the next odd state has affine quantity $k^3l$.
Exactly $3h$ odds then give $B^3l$. The condition
$v_2(B^3l-1)=1$ makes the following even block have exactly one step.
Here $p-2$ is odd; the stated divisibility ensures every displayed state
is an integer. Thus the literal word begins $E^rO^hEO^{3h}E$, and

\[
F(z)=A+a z^h+2a z^{4h}+O(z^{4h+1}).
\]

This proof fixes one ordinary integer per instance. It does not construct a
divergent or H1 source by varying the instance parameters.

## Cap $D=h$

Separate the $z$ exponents by their residue modulo $h$:

\[
S=P(U)+z^hQ(U)+\sum_{i=1}^{h-1}z^i c_iU^4.
\]

The displayed form of the nonzero residues follows from their first four
contact equations. The zero residue has precisely

\[
p_0=0,\quad q_0=-ap_1,\quad q_1=-ap_2,\quad q_2=-ap_3,
\quad a^3q_3=-2ap_1-a^4p_4.
\]

The last equation is the integral denominator constraint
$p_1=(a^2/2)t, q_3=-t-ap_4$, with integer $t$. Specializing and
clearing $p^h=B$ therefore gives the five generators

\[
\begin{aligned}
g_1&=-ka^3/2+(Ba^2/2)U-kU^3,\\
g_2&=-kaU+BU^2,\\
g_3&=-kaU^2+BU^3,\\
g_4&=-kaU^3+BU^4,\\
g_5&=2U^4.
\end{aligned} \tag{1}
\]

For the last generator the specialization weights are
$2p^{h-1},\ldots,2^h$, including the $q_4$ term. Their gcd is two,
so Bezout gives an integral lift, including when $h=1$. The other four
generators are the free parameters $t,p_2,p_3,p_4$. Thus (1) is the
**entire integral image**. Its determinant is $2^{4h+6r}$, so it is
already odd-saturated.

Over $R$, reduction by $g_2,g_3,g_4$ leaves constant and linear
coordinates, with $U^j=(ka/B)^{j-1}U$ for $j\ge1$. The surviving
linear coefficient of $g_1$ is

\[
d=\frac{a^2(B^3-2k^3)}{2B^2},\qquad v_2(d)=2r-1.
\]

The remaining generator is $2k^3a^3U/B^3$. The least valuation of an
entry in this two-dimensional presentation is $2r-1$. Its determinant,
together with the three unit pivots, gives Smith exponents

\[
(0,0,0,2r-1,4h+4r+1). \tag{2}
\]

Eliminating the linear coordinate also gives the exact constant intersection
$2^{4h+4r+1}\mathbb Z$. Indeed its valuation is
$(h+3r-1)+(3h+3r+1)-(2r-1)=4h+4r+1$.

At the actual source $U=-(C+A)=-akm$,

\[
g_1(-akm)=a^3k^4(m^3-l),\qquad
g_2(-akm)=2a^2k^5ml. \tag{3}
\]

The other values are $Ug_2,U^2g_2,2U^4$. The source conditions imply
$\gcd(m,l)=1$ and $m^3\equiv l\pmod4$. Thus, if $r\ge h$, the gcd
of all values is exactly $2^W$, $W=2r+5h+1$: the binary minimum is
attained by $g_2$, and its odd common divisors with $g_5$ divide $m$,
whereas $g_1$ is coprime to $m$ at odd primes.

In original coordinates $g_2$ gives

\[
q(X)=B(X+A)^2+ka(X+A),\quad
\|q\|_C=q(C)=2^Wml. \tag{4}
\]

Every coefficient is nonnegative and their gcd is one. To prove that this is
the exact minimum, set $b=km-1$, $Q=k^2m(Bm+1)$, and
$H_2=\lfloor Q/b^2\rfloor$. The sufficient conditions are

\[
\begin{split}
C^3&>Qa^2,\\
a/2&>BQ/b+(2B+k)H_2,\\
2^{4h+1}a^2&>Q+H_2(B+k)/B.
\end{split} \tag{A}
\]

An integral polynomial of norm at most $Qa^2$ has degree at most two by
the first condition. Write it $c_0+c_1X+c_2X^2$. Reduction of (1) in
the two coordinates above implies

\[
Bc_1-(2BA+ka)c_2\in(a^2/2)\mathbb Z.
\]

Here $|c_1|\le Qa/b$, $|c_2|\le H_2$, so the second condition forces
that expression to be zero. Since $\gcd(B,ka)=1$, it follows that
$c_2=Bt, c_1=(2BA+ka)t$ for an integer $t$. The difference from
$tq$ is a constant in the image, of absolute value at most
$[Q+H_2(B+k)/B]a^2$. The third condition makes this smaller than the
least nonzero constant. The difference vanishes. Only $q$ and $-q$
can be nonzero polynomials of norm at most $\|q\|_C$.

## Cap $D=2h$

Put $lambda=ka/B$ and $K_0=k^4a^2$. The complete $R$-image is
the degree-at-most-four part of the ideal

\[
I=(U^2-\lambda^2,\ 2(U-\lambda),\ K_0). \tag{5}
\]

Here is an elimination proving both inclusions. For the zero residue write
$P(U)+z^hQ(U)+z^{2h}T(U)$. Its equations are

\[
\begin{gathered}
p_0=0,\quad q_0=-ap_1,\quad t_0=-a^2p_2-aq_1,\\
t_1=-a^2p_3-aq_2,\quad
p_1=(a/2)v,\quad t_2=-v-a^2p_4-aq_3.
\end{gathered} \tag{6}
\]

The $p_2,p_3,p_4$ generators give $U^2-\lambda^2$ and its
$U,U^2$ multiples, up to odd units. The $v$ generator, before an
irrelevant odd clearing, is

\[
(a/2)(U-\lambda)-(k^2/B^2)U^2.
\]

Modulo $U^2-\lambda^2$ this is
$(a/2)(U-\lambda)-K_0/B^4$. The contact
$z(U-az^h)U^j$, $0\le j\le3$, already has degree cap $h+1$
and supplies $2(U-\lambda)U^j$ up to odd units. Since $r\ge2$,
subtracting a multiple of this linear relation isolates $K_0$.

For the reverse inclusion, reduce (6) by the three generators in (5).
The remaining $q_1,q_2,q_3$ images are multiples of
$(k/B)(U-\lambda)U^j$, $j=0,1,2$, and $k$ is even.
The free $q_4,t_3,t_4$ images reduce to constants divisible by $K_0$.
For a nonzero residue $1\le i<h$, only $z^i(P+z^hQ)$ is allowed.
Its equations through order $4h$ are
$p_0=0,q_0=-ap_1,q_1=-ap_2,q_2=-ap_3$.
Every image has the extra even factor $2^i$. Reducing
$U^2=\lambda^2$ and $2U=2\lambda$ leaves constants divisible by
$K_0$; for example $U^4$ leaves $\lambda^4$, and
$(k/B)U^3$ leaves $k^4a^3/B^4$. This exhausts all free parameters
and proves (5).

After reducing by the monic quadratic, its affine part is exactly

\[
d_0+d_1U:\quad d_1\in2R,\quad d_0+\lambda d_1\in K_0R. \tag{7}
\]

Consequently the Smith exponents are $(0,0,0,1,2r+4h)$. At the actual
source, the linear generator has valuation $W'=r+4h+2$, the quadratic
has valuation $2r+5h+2$, and $K_0$ has valuation $2r+4h\ge W'$.
The constant generator rules out an odd common divisor. Thus the exact
uniform binary value conductor is $W'$.

The positive original polynomial

\[
L(X)=2B(X+A)+2ka,\quad
\|L\|_C=L(C)=2^{W'}l \tag{8}
\]

is in the odd-saturated image and has coefficient gcd two. Set
$M_0=4k^4l$. The sufficient minimum conditions are

\[
C^2>M_0a,\qquad
k^4a>M_0\left(B+\frac{B+k}{km-1}\right). \tag{B}
\]

A polynomial of norm at most $M_0a$ is affine. For its original
coefficients, (7) says $c_1$ is even and
$Bc_0-(BA+ka)c_1\in K_0\mathbb Z$. The second condition (B) bounds
the magnitude of this expression strictly below $K_0$, so it is zero.
Since $\gcd(B,BA+ka)=1$, $c_1=2Bt$ and the polynomial is $tL$.
This proves the exact minimum (8).

Every cap $h+1\le D\le2h$ has odd-saturated image contained in (5):
increasing the clearing degree multiplies its image only by an odd number.
The contact $z(U-az^h)$ already gives (8) at cap $h+1$. Thus the
minimum is the same for all these caps. The very unequal bands
$\deg Q_0\le h+1,\deg Q_1\le1,Q_2=Q_3=Q_4=0$ suffice for that class.

For fixed $h,m,l$, conditions (A) and (B) hold for sufficiently large
$r$, since $C=a(km-1)+1$. Applying
[[theory/g1_tower/L12222_primitive_original_image_price/_index|L12222's complete primitive-price identity]]
to (4) and (8) gives margins $-\log_2(ml)$ and
$-\log_2 l$ at their respective uniform conductors. The gcd two of
$L$ lowers both its norm and conductor by one binary unit. Odd clearing
is removed only by the full coefficient gcd. At the specified contact order
$N$, subtract the additional conductor $W-N$ or $W'-N$.

## Prefix quotient

Evaluation of (5) at $U=\lambda$ has image $K_0R$. For an integral
polynomial of degree at most four outside the prefix factor, its nonzero
value there has magnitude at least $K_0/B^4$, after clearing its odd
rational denominator. If $C\ge A+\lambda$, comparison with its original
norm gives $\|P\|_C\ge K_0/B^4$. This condition is distinct from
nonzero original evaluation at $Y=-C$; neither condition implies the other
in general. This quotient is a first local test for a source-conditioned selection theorem,
not such a theorem itself.
