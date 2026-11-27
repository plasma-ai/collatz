---
name: theory/g0_cycles/L1052_large_minimum_nearfull_conductor_gcd/_proof
desc: "Argument and exact scope for L1052."
tags: []
sources: []
created: 2026-10-24T10:53:50Z
updated: 2026-10-24T10:53:50Z
---

# theory/g0_cycles/L1052_large_minimum_nearfull_conductor_gcd/_proof

***

Choose coprime integers $a,t$ with
$3/2<a/t<2$ and $X=2^a>Y=3^t$. Let

$$
v_i=\lfloor(i+1)a/t\rfloor-\lfloor ia/t\rfloor\quad(0\le i<t),
\qquad r=\rho(v).
$$

The letters are 1 or 2, the last letter is 2, and $0<r<4^t$.
Indeed $E_i\le2i$ implies
$r\le\sum_{i<t}3^{t-1-i}4^i=4^t-3^t$.
Choose $p\ge2$, $q=p+1$, and $d=2pq$.
Set $b_j=1$ exactly at even positions $j=2s$ with $p\mid s$
and odd positions $j=2s+1$ with $q\mid s$; otherwise set $b_j=0$.
Use cyclic indices, so $b_d=b_0=1$.
In copy $j$ of $v$, replace its final letter by
$2+b_{j+1}-b_j$. The resulting word $w$ has
$K=td$, $A=ad$, letters in $\{1,2,3\}$, and $\Delta=X^d-Y^d>0$.
Its prefixes are

$$
E_{jt+i}=ja+\lfloor ia/t\rfloor+b_j-1\quad(0\le i<t).
$$

Since $2^b=1+b$ for binary $b$, the two geometric supports give

$$
\frac{\rho(w)}{\Delta}=
\frac r2\left[\frac1{X-Y}
 +\frac{Y^{2p-1}}{X^{2p}-Y^{2p}}
 +\frac{XY^{2q-2}}{X^{2q}-Y^{2q}}\right]. \tag{1}
$$

Write $F_s=X^s-Y^s$. The Euclidean algorithm and $\gcd(X,Y)=1$
give $\gcd(F_u,F_v)=F_{\gcd(u,v)}$. Thus

$$
L=\operatorname{lcm}(F_{2p},F_{2q})=F_{2p}F_{2q}/F_2.
$$

The reduced denominator $Q$ of (1) divides $2L$; since it also
divides the odd integer $\Delta$, it divides $L$. Consequently
$Q<2^{2a(p+q)}$.

To prove $Q>1$, put $B=F_{2p}/F_2$ and $C=F_{2q}/F_2$.
Then $\gcd(B,CY)=1$. Multiplying (1) by $2L$, all terms except
$rY^{2p-1}C$ are divisible by $B$. An integral value of (1)
would therefore imply $B\mid r$. But

$$
B\ge X^{2p-2}\ge X^2>9^t>4^t>r,
$$

a contradiction. Rotation preserves $Q$ by
$2^{e_0}\rho(\sigma w)=3\rho(w)+\Delta$ and $\gcd(\Delta,6)=1$.
Thus every point of this rational orbit is nonintegral.

The decoration $b$ is primitive. An odd period would interchange its
$q$ even-position ones and $p$ odd-position ones. An even period $2s$
requires $p\mid s$ and $q\mid s$, so its least period is $d$.
Letter 3 occurs at some block boundaries and nowhere else. A period of
$w$ must therefore be a multiple of $t$. Such a period gives a period
of $b_{j+1}-b_j$. If this difference sequence has period $s$, then
$b_{j+s}-b_j$ is constant; summing over $j$ makes that constant zero.
It would be a period of $b$, so $w$ has least period $td$.

The factorization $\Delta=(X-Y)\sum_{j<d}X^{d-1-j}Y^j$
gives $\Delta\ge X^{d-1}$. If $G=\gcd(\Delta,\rho)=\Delta/Q$, then

$$
\log_2G>A-a[1+2(p+q)],\qquad
\log_2Q<2a(p+q). \tag{2}
$$

Every cyclic prefix of the mechanical base has discrepancy less than
one from slope $a/t$; the decoration changes discrepancy by at most one.
For $z=2^{a/t}/3>1$, bounding each numerator term by these discrepancies
and summing a geometric series gives every cyclic rational odd value $x$
the bounds

$$
\frac1{12(z-1)}<x<\frac4{3(z-1)}. \tag{3}
$$

Hence the spread is less than 16. The base has no adjacent ones, since
$a/t>3/2$. A changed 2 becomes 1 only at a falling decoration edge;
two falling edges cannot be adjacent. Such changes are at least $2t$
positions apart. Thus a run of ones has length at most three, and
every block has $k_i\le4$. Its quotient is larger than $x_{\min}/16$.
The odd numerator and odd denominator, together with the rotation
identity, certify the exact prescribed 2-adic exponents of these rational
orbits; they are not just real-valued relaxation points.

Now take the infinitely many sufficiently large upper convergents $a/t$
of $\delta=\log_2 3$. Irrationality follows from unique prime factorization,
and elementary continued fractions give

$$
0<a/t-\delta<1/t^2,\qquad
0<\lambda=a\log2-t\log3<\log2/t.
$$

Set $p=\lfloor t^{1/3}\rfloor$, $q=p+1$. For large $t$, $d=2pq<t$.
Thus $0<\Lambda=d\lambda<\log2$ and $\Lambda\to0$; in particular
$0<\Delta<3^K$. Also $z=e^{\lambda/t}$ gives
$z-1<2\log2/t^2$. From (3),

$$
x_{\min}>\frac{t^2}{24\log2}>\frac{t^2}{24},\qquad
a_i>\frac{t^2}{384}.
$$

Since $K=2tp(p+1)$ is of order $t^{5/3}$, $x_{\min}/K\to\infty$.
Equation (2) gives
$\log_2G/A>1-[1+2(p+q)]/(2pq)\to1$.
As $G\le\Delta<2^A$, the ratio $\log G/\log\Delta$ also tends to one.
Here $\gcd(A,K)=d$, so these are explicitly noncoprime cells.

An elementary alternative parameter regime is
$a=\operatorname{bitlength}(3^t)+1$, $p=2t$, $q=2t+1$ for $t\ge3$.
It has $2Y<X<4Y$, $x_{\min}>t/36$, $a_i>t/576$, and
$\log_2G/A>1-(8t+3)/(8t^2+4t)\to1$; it need not have
$\Lambda\to0$. The same proof applies without requiring $a,t$ coprime.

The evidence checks this alternative for $t=3,5,8,12,20$, and the
near-critical construction at $(t,a,p)=(5,8,2),(41,65,3),(306,485,6)$.
It verifies (1), primitivity, nonintegrality, all cyclic values, spread,
and the exact integer substitutes for the logarithmic inequalities.
The asymptotic conclusions follow from the proof, not the finite samples.
