---
name: theory/g1_tower/L3965_nonconvex_full_content_image/_proof
desc: "Endpoint valuation separation replaces convexity at two free coefficients."
tags: []
sources: []
created: 2026-10-28T03:50:00Z
updated: 2026-10-28T03:50:00Z
---

# theory/g1_tower/L3965_nonconvex_full_content_image/_proof

***

## Complete contacts and the actual source

Write $h_j=\sum_{k=0}^j a_k$ and
$R_j=\sum_{k=j}^{\infty}a_k$ in $\mathbb Q_2$.
Strictly increasing integral valuations imply
$\nu_2(h_j-h_{i-1})=w_i$ for $i\le j$, and
$\nu_2(R_j)=w_j$. These are unique least terms, with no sign assumption.

The one complete contact row is

$$
C_i=h_{t-1-i}-h_{s-1-i},\qquad i=0,1,2.
$$

Its valuations are $w_s,w_{s-1},w_{s-2}$, respectively. Consequently
the complete kernel over $\mathbb Z_2$ has the basis

$$
b^{(0)}=(1,0,-C_0/C_2),\qquad
b^{(1)}=(0,1,-C_1/C_2).                         \tag{1}
$$

All entries are integral at two, and both sums $U_j$ are odd.
For every contact vector,

$$
UF+V=\sum_{i=0}^2b_iR_{s-i}
     =\sum_{i=0}^2b_iR_{t-i}.                    \tag{2}
$$

For $b^{(1)}$ the two terms on the right have valuations
$w_{t-2}+v$ and $w_{t-2}+u$. They differ, so the value has exact
valuation $P=w_{t-2}+\min(u,v)$. For $b^{(0)}$, the two terms
have valuations $w_t$ and $w_{t-2}+w_s-w_{s-2}$, both strictly
greater than $P$. Thus the entire image lies in the claimed
source congruence lattice and its value ideal is exactly $2^P\mathbb Z_2$.

For the index, elementary row and column differences give

$$
\left|\det\begin{pmatrix}C\\(1,1,1)\\(-h_{s-1},-h_{s-2},-h_{s-3})\end{pmatrix}\right|
 =|a_{t-1}a_{s-2}-a_{t-2}a_{s-1}|.              \tag{3}
$$

The two terms on the right have valuations
$w_{s-2}+w_{t-2}+v$ and $w_{s-2}+w_{t-2}+u$.
The determinant of the image of (1) is (3) divided by $C_2$, up to
sign, so has valuation $P$. A rank-two integral local lattice with this
index, contained in the source congruence lattice of the same index,
equals it. This proves rank, odd-$U$ directions, exact cutoff and image.
Nothing in the proof orders the intervening increments.

## Actual run-gap moments and the complete prefix

For the shortcut $3x+1$ map put $y=x+1$. A run of $d$ odd steps
multiplies $y$ by $(3/2)^d$; $g$ following even steps send it to
$(y+2^g-1)/2^g$. Backward iteration along the compatible infinite word
therefore gives

$$
F=\sum_{k\ge0}(2^{g_k}-1)2^{G_k}(2/3)^{S_k},
\qquad F=-3^D(x+1)/2^D.                         \tag{4}
$$

This is a two-adic statement, never an identification with a real sum.
The factors $2^{g_k}-1$ are odd, so the moment valuations are exactly
$w_k=S_k+G_k$, with increments $d_k+g_{k-1}>0$.

After any complete actual prefix
$x=(3^oM+b_0)/2^T$, the original pair is

$$
(A,B)=(-3^{D+o}U,-3^D(b_0+2^T)U+2^{T+D}V).    \tag{5}
$$

Its first-coordinate functional on (1) is odd. Equation (4) gives
$AM+B=2^{T+D}(UF+V)$, and the determinant of (5) has dyadic
valuation $T+D$. Hence the original image is exactly the congruence
lattice at the actual original source and cutoff $H=T+D+P$.
The data through the complete block $t-1$ already contain more than
$H$ original parity letters: $P\le w_{t-1}$ and the last even gap
is nonempty. Later coefficients cannot change the guaranteed cutoff.

An H1 positive integer orbit has pd times beyond every index and
arbitrarily large depths at those times. A pd point of positive depth
lies in an odd run whose total depth is at least its remaining depth.
There are infinitely many finite odd runs: an infinite odd tail would
force $x+1$ divisible by every power of two, impossible for positive
integer $x$; an infinite even tail is likewise impossible.
Thus the run depths are unbounded at unbounded indices. Fix $s$.
At cofinally many later runs $t-1$, $d_{t-1}+g_{t-2}>u$, giving the
separated endpoints above and $H\to\infty$. Every intervening moment
is retained in $C$. This proves only rank and precision selection.
The stronger tending horn must still enter a useful height argument.

## Full odd content and its price

Take a saturated integral coefficient-kernel basis $K$, its original
rational image $E_{\rm orig}K$, and its least common denominator $L$.
The denominator is odd. Put $J=L E_{\rm orig}K$ and
$RJV=\operatorname{diag}(d_1,d_2)$ in Smith form. The local image
theorem implies $d_1$ is odd and $\nu_2(d_2)=H$.
Write $q=\operatorname{oddpart}(d_2)$; then $d_1\mid q$.

For

$$
\Lambda=V\operatorname{diag}(q/d_1,1)\mathbb Z^2,
$$

direct multiplication shows

$$
q^{-1}J\Lambda=R^{-1}\operatorname{diag}(1,2^H)\mathbb Z^2. \tag{6}
$$

This is precisely the odd saturation: it has the same localization
at two as the original image and no odd index. It is the actual-source
congruence lattice by the proved local image. For an ordinary primitive
parameter vector the odd part of its image gcd divides $q$, and $q$
is attained by a Smith column. This follows equally prime by prime:
two coprime Smith coordinates cannot both supply an extra prime factor.

Let $\|b\|_W=\sum_iW_i|b_i|$ be the complete original coefficient
charge, with the positive column weights taken after (5). The exact
rational lift of an integer image vector $z$ is

$$
b(z)=LKJ^{-1}z,\qquad h(z)=\|b(z)\|_W.
$$

For $z=q^{-1}Jt$, $t\in\Lambda$, this is
$h(z)=(L/q)\|Kt\|_W$. Clear the entire lift, divide its coefficient
gcd, and then divide the complete image gcd. All common scalings cancel;
if $c=\gcd(z_1,z_2)$, the resulting primitive image is $z/c$ and its
charge is exactly $h(z)/c$. Its actual valuation drops by $\nu_2(c)$.
This is the complete-lift accounting of
[[theory/g1_tower/L3229_paid_image_contraction/_index|L3229]], not an
estimate of $h$ and not a free clearing dividend.

The lattice for content away from six replaces $q$ by its part coprime
to six. Minimizing its unscaled coefficient norm and inspecting only
a few nearby rays need not find (6)'s paid minima. A posteriori full
gcd division on those few rays does not repair that omission.

For two independent vectors in (6), at least one evaluates nontrivially
at any fixed integer $M$. Consequently a cofinal bound
$\lambda_2(h,C_H(M))/2^H\to0$ would contradict the integer ceiling.
The algebra above supplies the exact optimization problem, not that bound.

## The three-adic factor in the gap-one model

Suppose $g_k=1$ and $d_{t-1}>d_{s-1}$. Now
$a_k=2^{S_k+k}/3^{S_k}$. Every finite interval sum has three-adic
valuation equal to its last summand's valuation. Thus, over $\mathbb Z_3$,
another saturated kernel basis is

$$
(-C_1/C_0,1,0),\qquad(-C_2/C_0,0,1).
$$

The two ratios have three-adic valuations $d_{t-1}$ and
$d_{t-1}+d_{t-2}$, so both $U$ coordinates are units.
Set $\ell=S_{s-2}$. The first $V$ coordinate is
$(C_1/C_0)h_{s-1}-h_{s-2}$ and has valuation $-\ell$:
its first term has strictly larger valuation by
$d_{t-1}-d_{s-1}>0$. The second $V$ coordinate has valuation
strictly greater than $-\ell$. Their image determinant therefore has
valuation $-\ell$.

The original image (5) has least three-adic denominator $3^\ell$;
there are no other denominator primes. After clearing, one intercept
is a three-adic unit, so $\nu_3(d_1)=0$. The determinant valuation
is $\ell+D+o$, proving $\nu_3(d_2)=\ell+D+o$.

For completeness, over $\mathbb Z[1/6]$ let
$\delta=\gcd(C_0,C_1,C_2)$ with positive generator coprime to six.
The mixed-minor divisor is also $\delta$: after removing the common
row divisor, divisibility of all $C_i-C_j$ by a prime would make all
$C_i$ congruent; the other mixed minors then multiply that common
residue by the unit differences $h_{s-1}-h_{s-2}=a_{s-1}$ and
$h_{s-2}-h_{s-3}=a_{s-2}$, forcing it to vanish. The same argument
with valuations proves equality at prime powers.
Equation (3) has prime-to-six part
$3^{d_{t-1}-d_{s-1}}-2^{d_{t-1}-d_{s-1}}$.
By [[theory/g1_tower/L3960_directional_primitive_content/_index|L3960]],

$$
q=3^{\ell+D+o}
\frac{3^{d_{t-1}-d_{s-1}}-2^{d_{t-1}-d_{s-1}}}{\delta}.   \tag{7}
$$

Here $d_1=1$: its two-adic, three-adic and remaining prime factors
have all been excluded. Choosing a direction with (7)'s content still
pays its full coefficient vector and the complete prefix. In particular
this is not a prefix-content dividend of the kind excluded by L3162.

## Signed and multiplier controls

For multiplier $a$ and offset $\eta=\pm1$, use
$y=(a-2)x+\eta$. Then odd steps multiply $y$ by $a/2$ and even
gaps send it to $(y+\eta(2^g-1))/2^g$. Replace $(2/3)^{S_k}$
by $(2/a)^{S_k}$ in the moments and use

$$
(A,B)=(-a^{D+o}(a-2)U,
 -a^D((a-2)b_0+\eta2^T)U+\eta2^{T+D}V),
$$

where the complete prefix is $x=(a^oM+b_0)/2^T$.
The valuation proof is unchanged for odd $a$, whereas the
source, roots and height are not unchanged.

The constant cycles $(a,\eta,d,g,M)=(3,1,1,1,1),(3,-1,2,1,5),
(5,1,2,3,1)$ have geometric moments and singular contacts. More
strongly, the $3x-1$ cycle through $17$ has alternating run-gap pairs
$(4,1),(3,3)$ and satisfies separated endpoint hypotheses at infinitely
many cuts. Its first minimum is the actual zero $(1,-17)$; the other
minimum obeys the nonzero integer ceiling. The complete seed-seven
preperiod followed by the $1,2$ cycle similarly retains $(1,-7)$.
Thus increasing precision, rank two and full odd saturation do not
remove the zero exception. The separate identity $9(s-7)/4096$
keeps precisely its original seed-seven root.
