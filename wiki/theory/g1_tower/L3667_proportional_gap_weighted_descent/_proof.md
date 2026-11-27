---
name: theory/g1_tower/L3667_proportional_gap_weighted_descent/_proof
desc: Five descent equations and a weighted input norm give a positive quadratic height
  budget, with integer escape still open. Proof and scope.
tags: []
sources: []
created: '2026-10-27T16:00:00Z'
updated: 2026-10-31T21:28:12Z
---

# theory/g1_tower/L3667_proportional_gap_weighted_descent/_proof

***

## Field identity and five equations

Put $F=\mathbb Q(t)$, $t^{20}=2$, $\mathcal O=\mathbb Z[t]$,
$r=t^{26}/a$, $z_0=t^{295}/a^{11}$, $z_1=(a/2)z_0$ and $b=(a/2)^{10}$.
Let $\Theta(z)=\sum_{k\ge0}r^{k(k-1)/2}z^k$ and

$$X=\frac{\eta}{a^{10}}\bigl(\Theta(z_0)-b\Theta(z_1)+b\bigr),\qquad \rho=\pi(X).$$

The rational linear projection $\pi$ has weights $1,1,2,2,2,2$ on
$E=\{0,3,8,11,15,16\}$ and zero on the other power-basis elements.
The exponent residues of the source terms are
$0,15,16,3,16,15,0,11,8,11$, periodically, so $X$ is supported on $E$.
The field expression is a convergent dyadic series; its real version is
used below only for an ordinary coefficient bound.

For $N=2h$, $m=4h+4$, form

$$H(v)=\prod_{s=0}^1\prod_{k=m+1}^{m+h}(v-r^{-k}/z_s),\qquad
U(v)=u_0+u_1v+u_2v^2,\quad u_j\in\mathcal O.$$

Write $HU=\sum_i f_iv^i$, and set

$$A_U(z)=\sum_i f_ir^{-i(i+1)/2}z^i,\quad
B_{s,U}(z)=[A_U(z)\Theta(z_sz)]_{\le m},$$
$$A=A_U(1),\quad C=\frac{\eta}{a^{10}}(B_{0,U}(1)-bB_{1,U}(1)+bA).$$

The exact remainder identity is $AX-C=R_U$. The five equations
$\pi(At^e)=\pi(t^e)\pi(A)$ for $e\in E\setminus\{0\}$ imply
$\pi(AX)=\pi(A)\rho$ term by term. They do not treat $\pi$ as
multiplicative on arbitrary field elements.
The pairing $(A,z)\mapsto\pi(Az)$ is nondegenerate: for $z\ne0$ take
$A=z^{-1}$. The five $t^e-\pi(t^e)$ are independent. Since $A_{1}(1)$
(the input $U=1$) is nonzero by L3663's multiplier-leading term,
multiplication by it maps $F$ onto $F$. Thus the five equations on the
sixty rational input coordinates have rank five. Their integer kernel
$S_h$ is saturated and has rank $55$.
The smaller restriction $A\in\mathbb Q+\mathbb Qt^{10}$ also suffices,
but imposes eighteen equations; it is not used in the dimension count.

## Complete denominator and value

L3663's stated common denominator of the rationality and output
matrix covers every basis row $t^ev^j$. With $\ell=2$ and $m=4h+4$
it is

$$d=\left\lceil\frac{234h^2+804h+78}{20}\right\rceil,\quad
D=2^da^{28h+60},$$

so $D\pi(A)$ and $D\pi(C)$ are integers for every
$U\in\mathcal O[v]$ of degree at most two, and
$Q_U(x)=D(\pi(A)x-\pi(C))\in\mathbb Z[x]$.

Since $A$ need not be rational, the value bound is proved directly.
As $(k-i)(k-i-1)/2-i(i+1)/2=k(k-1)/2-ki$, for $k\ge\deg(HU)$ the
coefficient of $z^k$ in $A_U(z)\Theta(z_sz)$ is

$$T_{s,k}=r^{k(k-1)/2}z_s^kH(r^{-k}/z_s)U(r^{-k}/z_s).$$

As $\deg(HU)\le2h+2\le m$,

$$R_U=AX-C=\frac{\eta}{a^{10}}\Bigl(\sum_{k>m}T_{0,k}-b\sum_{k>m}T_{1,k}\Bigr),$$

and $T_{s,k}=0$ for $m<k\le m+h$. For $k\ge k_0=5h+5$ the point
$v=r^{-k}/z_s$ has dyadic order strictly below every root of $H$; the
least separation is $3/10$. Hence $v_2(H(v))=2hv_2(v)$, and
$v_2(U(v))\ge2v_2(v)$ because $U\in\mathcal O[v]$. With $L=2h+2$,
$20v_2(r)=26$, $20v_2(z_1)=275$, $v_2(b)=-10$ and $a$ odd,

$$v_2(bT_{1,k})\ge\frac{26(k(k-1)/2-kL)+275(k-L)-200}{20}.$$

This increases with $k$, and the $s=0$ terms are higher by $k-L+10$.
The twenty power-basis terms have distinct fractional orders, so the
weights of $\pi$ lose at most $3/20$ of order, at $t^3$, and
$\pi(R_U)\in\mathbb Q_2$ has integral order. At $k_0$,
$k_0(k_0-1)/2-k_0L=5h(h+1)/2$, so for every $U\in\mathcal O[v]$ of
degree at most two

$$v_2(\pi(R_U))\ge\left\lceil\frac{65h^2+890h+622}{20}\right\rceil.$$

For $U\in S_h$ the five equations give $\pi(AX)=\pi(A)\rho$, so
$Q_U(\rho)=D\pi(R_U)$ and

$$v_2(Q_U(\rho))\ge K=d+\left\lceil\frac{65h^2+890h+622}{20}\right\rceil
=\frac{299}{20}h^2+O(h).$$

Zero values are allowed. The denominator $D$ is safe for all field
coordinates. The exact denominator of the projected coordinates can be
smaller; if $D$ is reduced by $2^j$, the lower value is reduced by $j$.
In particular the tested orders $h=6,8$ save one dyadic power. These
conventions give the same primitive forms and margins.

## Real tail bound

Let $\rho_{\mathbb R}$ be the real sum of the same rational reset series.
Its first term has magnitude $15/a^{10}$. Since gaps increase by at most
one and $g_i\le3d_{i+1}/10+1$, the ratio of consecutive absolute terms is
at most $(62/15)(5/6)^{11}<3/5$. Consequently
$|\rho_{\mathbb R}|<(5/2)15/a^{10}<1$.
It is not identified with a realizing integer or with an equality of
values between completions.

Use the submultiplicative norm
$\|\sum c_et^e\|_t=\sum|c_e|2^{e/20}$. If $B$ is the largest absolute
integer coordinate of $U$, then $\|u_j\|_t\le40B$. For each omitted
source point $v=r^{-k}/z_s$, $k\ge k_0=5h+5$, one has $|v|>1$ and
each root of $H$ divided by $v$ has norm at most
$r z_1/z_0=2^{3/10}<5/4$. Thus

$$\|H(v)\|_t\le |v|^{2h}(9/4)^{2h},\qquad
\|U(v)\|_t\le120B|v|^2.$$

Write $L=2h+2$, $r_+=5/(2a)$ and $z_+=2^{14}/a^{10}$.
They dominate the positive real $r,z_1$. Since
$k_0(k_0-1)/2-k_0L=5h(h+1)/2\ge0$ and the tail ratio is at most
$z_+<1$, using $|\pi(F)|\le2\|F\|_t$ gives the rational bound

$$\mathcal R_h(B)=\frac{240D}{a^{10}}(1+(a/2)^{10})B(9/4)^{2h}
\frac{r_+^{5h(h+1)/2}z_+^{3h+3}}{1-z_+},$$
$$|Q_U(\rho_{\mathbb R})|\le\mathcal R_h(B),\qquad
\|Q_U\|_1\le2|c_1(U)|+\mathcal R_h(B). \tag{1}$$

The last implication uses only $|\rho_{\mathbb R}|<1$.
All twenty coordinates of each $u_j$ are included in the factor $120$.

## Covolume and weighted construction

Let $\alpha=\log_2a$ and $\alpha_0=h(2h+1)$. The five equations can
be made integral by scaling their $A$ coordinates by $2^d/a^{\alpha_0}$,
using L3663's coefficientwise multiplier divisibility. Put $H_0=H(0)$.
The product formula gives

$$|H_0|=r^{-(2hm+h(h+1))}(z_0z_1)^{-h}.$$

For $j\le2$, the coefficient bound

$$\sum_i\|H_i r^{-(i+j)(i+j+1)/2}\|_t
\le |H_0|r^{-j(j+1)/2}
 (1+z_1r^{m+1-(2h+5)/2})^{2h}$$

follows by elementary symmetric functions in the inverse roots.
The final factor has logarithm $O(h)$. At $m=4h+4$,
$H_0$ has multiplier exponent $9h^2+30h$ and dyadic exponent
$-(234h^2+804h)/20$. Consequently each integral constraint row has
logarithmic norm at most $7\alpha h^2+O(h)$, and the raw output
functional $\ell_h:U\mapsto c_1(U)$ has log-norm at most
$9\alpha h^2+O(h)$. The kernel-minor identity and Hadamard give

$$\operatorname{covol}(S_h)\le2^{35\alpha h^2+O(h)}. \tag{2}$$

Division by the gcd of the maximal constraint minors only improves (2).
Set $p_h=13h^2+80h$ and $E_h(U)=(2^{p_h}U,\ell_h(U))$.
The determinant lemma on the real span $W_h$ of $S_h$ gives exactly

$$\operatorname{covol}(E_h(S_h))=2^{55p_h}\operatorname{covol}(S_h)
\sqrt{1+2^{-2p_h}\|\operatorname{proj}_{W_h}\ell_h\|^2}. \tag{3}$$

At $a=3$, $9\alpha>13$. Minkowski's first theorem in dimension $55$
therefore supplies a nonzero $U_h\in S_h$ with

$$\log_2\|U_h\|\le\frac{44\alpha-13}{55}h^2+O(h),\qquad
|c_1(U_h)|\le2^{((702+44\alpha)/55)h^2+O(h)}.$$

Since $\alpha<8/5$, the respective coefficients are less than
$287/275$ and $3862/275$. Formula (1) bounds the real-tail logarithm
by $[117/10+(5/2)\log_2(5/6)+287/275]h^2+O(h)$.
The elementary inequality $(5/6)^4<1/2$ makes this less than
$(3862/275)h^2+O(h)$. The asserted full norm bound follows.
For a nonzero output, subtraction from $K$ leaves
$(997/1100)h^2-O(h)$.

Minkowski guarantees a nonzero input, not a nonzero output or an
integer-nonvanishing output. This remains the missing condition. The
positive numerical budget uses $a=3$; no corresponding claim for $a=5$
is made. Reversing $\eta$ reverses the constant coefficient and leaves
all these estimates unchanged. The fixed growing windows do not include
the actual constant-depth cycles of the control maps.
