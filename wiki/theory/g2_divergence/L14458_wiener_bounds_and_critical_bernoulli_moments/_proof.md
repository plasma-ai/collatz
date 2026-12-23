---
name: theory/g2_divergence/L14458_wiener_bounds_and_critical_bernoulli_moments/_proof
desc: |
  Compare signed superblock coefficients with the transfer operator
  and the Wiener norm. Exact integer products verify the bias table.
  Relative entropy measures the loss for each binary density.
  Separate continuum tests give conditional critical cutoffs.
tags: []
sources: []
created: 2026-12-23T04:43:54Z
updated: 2026-12-23T04:43:54Z
---

# theory/g2_divergence/L14458_wiener_bounds_and_critical_bernoulli_moments/_proof

***

Use the [card's notation](_index.md) and write $e(t)=\exp(2\pi i t)$.
The transfer and clipping arguments use
[[theory/g2_divergence/L13720_shmerkin_critical_fourier_exponents_and_biased_bernoulli_brackets/_proof|L13720(c)]]
and its Shmerkin input. The two obstructions in Sections 1 and 4
use neither. The continuum tests in Section 5 are separate from the
finite bias table.

## 1. The exact loss for binary polynomials

For $0<p<1/2$ set $r=p/(1-p)$ and $u=sr/2<1$.
Let $a_j=2^j3^{k-1-j}$ and $F=F_{k,s}^{(p)}$. If
$\sum_i\delta_i a_i=m a_j$ with $\delta_i\in\{-1,0,1\}$, reduction
modulo two and division by two successively force $\delta_i=0$
for $i<j$. Starting at the other end, reduction modulo three
and division by three force $\delta_i=0$ for $i>j$. Hence
$m=\delta_j$. In particular all binary sums are distinct.
For each squared modulus $\pi$ in the statement,
$\widehat\pi(m a_j)=0$ for $|m|\ge2$. Orthogonality of the
binary monomials gives $\int\pi_*=1$.

The constant term of $\log(F/\pi_*)$ is
$k(s\log(1-p)+\log(1+u^2))$. At each site the first cosine terms
cancel because $sr=2u$. All remaining harmonics integrate to
zero against $\pi$, by the previous paragraph and absolute
convergence of the logarithmic series for $r,u<1$. Thus
$$
 \int\pi\log(F/\pi)
 = k(s\log(1-p)+\log(1+u^2))-\int\pi\log(\pi/\pi_*).
$$
The last integral is nonnegative by convexity with respect to
$\pi_*\,dt$, and equality requires identical densities. The
polynomials can differ. Replacing $1+u w^{a_j}$ by $u+w^{a_j}$
preserves the squared modulus on the circle.

## 2. Two branches for integer moments

Fix $0<p<1/2$ and $s>0$. Put $A=2^k$, $B=3^k$, and let
$R=\|F\|_{\mathcal A}$ be the sum of the absolute Fourier
coefficients. Analyticity on a strip gives $R<\infty$. We show
$$
 \chi_p(s)\le
 \max\left\{\frac{\log R}{kg},1+\frac{\log P_p(s)}g\right\}. \tag{1}
$$
For $\epsilon>0$ choose a real trigonometric polynomial $G$ of
degree $D$ with $F\le G\le(1+\epsilon)F$ and
$\|G\|_{\mathcal A}\le R+\epsilon$. Truncate the series and add
the absolute tail sum, using the strictly positive minimum of $F$.
Choose fixed $d$ with $2D(A/B)^d<B-A$.

For $n>d$ form
$$
 H(t)=\prod_{j=d}^{n-1}G(A^j B^{n-1-j}t),\quad
 V=\|\widehat H\|_1,\quad C=\max_h|\widehat H(h)|.
$$
The frequency support has diameter less than $B^n$.
We have $1\le V\le(R+\epsilon)^{n-d}$ and, by nonnegativity,
$$
 C\le\int H\le(1+\epsilon)^{n-d}
 \int F_{k(n-d),s}^{(p)}
 \le(1+\epsilon)^{n-d}\|T_{p,s}^{k(n-d)}\|.
$$
Indeed the retained mask product is evaluated at $A^d t$,
which preserves the circle integral. Iteration gives
$$
 (T_{p,s}^m 1)(x)=3^{-m}\sum_{3^m t=2x\bmod 1} F_{m,s}^{(p)}(t).
$$
For each such $t$ take $y_i=2^{i-1}3^{m-i}t$ for $1\le i\le m$.
Then $3y_1=2x$ and $3y_{i+1}=2y_i$ on the circle. These
$3^m$ paths are distinct because multiplication by $2^{m-1}$
separates the terminal arguments on this grid. They exhaust
the paths of the operator. Integrating the average over $x$
gives the mask integral.

Give digit $h$ mass $|\widehat H(h)|/V$ at $2h/B^n$, with
common contraction $\lambda=(A/B)^n$. Clearing denominators and
reducing modulo $B^n$ recovers the last digit of any word
uniquely because $A$ is coprime to $B$ and the support diameter
in $h$ is less than $B^n$. Induction gives distinct words and
separation at least $2B^{-n l}$ for length $l$. Apply
Shmerkin's Theorem 1.11 to this single homogeneous system.
At every finite $q'>1$ its $L^{q'}$ dimension is at least
$\min(1,\log(V/C)/(nkg))$ since the sum of the digit masses
to power $q'$ is at most $(C/V)^{q'-1}$. Bounding the largest
dyadic cell mass by the $\ell^{q'}$ norm and taking $q'$ large
gives mass $O(\rho^\alpha)$ on every radius-$\rho$ interval for
each smaller positive $\alpha$. The trivial exponent zero
always applies.

Take $l=\lceil\log X/(nkg)\rceil$. For $|v|\le X$ the product
$\prod_{i<l}H(2\lambda^i v/B^n)$, starting at $i=0$, dominates
$|\widehat\nu_p(v)|^s$ since the omitted factors are at most
one. Sum with Fejér weights of order $\lceil2X\rceil+1$.
The product is nonnegative also outside the interval. On expanding
it into its signed coefficients, positivity of the Fejér kernel
allows absolute values **after** collecting equal frequencies
within each superblock. The resulting sum is bounded by $V^l$
times the kernel integral for the finite digit law of length $l$.

The omitted infinite tail moves a point by $O_n(1/X)$.
Consequently the finite law has the same interval bound up to
a constant for $\rho\ge1/X$. The kernel is
$O(X/(1+X^2\|t\|^2))$ with distance to the nearest integer
denoted by $\|t\|$. Summing dyadic annuli about the finitely
many relevant integers gives $O_n(X^{1-\alpha})$ for its
integral. Letting $\alpha$ approach the dimension bound gives
$$
 \chi_p(s)\le \max\left\{\frac{\log V}{nkg},
                          1+\frac{\log C}{nkg}\right\}.
$$
Take $n\to\infty$ using the spectral radius formula, then
$\epsilon\downarrow0$, to obtain (1).

## 3. Six bias rows

For $u=sr/2<1$ with $H_2(u^2/(1+u^2))<g$, where $H_2$
is binary entropy in natural logs, the clipped digit inequality
of L13720(c), Steps 1 and 2, is
$$
 g\chi_p(s)\ge g+s\log(1-p)+\log(1+u^2). \tag{2}
$$
It uses $p<1/2$ to bound the logarithm of the mask, $u<1$
for the logarithmic series and the entropy condition to
retain fewer than $(3/2)^k$ binary words after clipping.
These hypotheses also cover $s>2$ in the first row. At every
upper endpoint $u<1/3$. Hence the entropy is below
$H_2(1/10)<g$ by $10^{10}2^{10}<9^9 3^{10}$.

Write $J_s(t)=\prod_{j<k}(1+r e(a_jt))^{s/2}$ with the branch
from the binomial series at zero. Then
$F=(1-p)^{ks}|J_s|^2$. Comparing (1) with (2), the pressure
branch is forced as soon as
$$
 \||J_s|^2\|_{\mathcal A}
 <\left[\tfrac32(1+(sr/2)^2)\right]^k. \tag{3}
$$
Use the following finite partitions. The last column gives
the largest block length used.

| $p$ | Upper endpoint | $L$ | Intervals | Max $k$ |
| --- | --- | --- | --- | --- |
| $1/5$ | $53/25$ | $29/100$ | 31 | 2 |
| $1/4$ | $8/5$ | $41/100$ | 67 | 6 |
| $1/3$ | $26/25$ | $7/10$ | 73 | 6 |
| $17/50$ | $1$ | $73/100$ | 69 | 5 |
| $2/5$ | $3/4$ | $11/10$ | 79 | 6 |
| $19/40$ | $9/20$ | $59/25$ | 78 | 4 |

The [integer calculation](evidence/main.py) verifies
$(1-r)\sum_{i=0}^{14}L^i/i!>1$ in each row. On $[a,b]$,
submultiplicativity and the absolute binomial series for
exponent $-(b-s)/2$ give
$$
 \||J_s|^2\|_{\mathcal A}
 \le\||J_b|^2\|_{\mathcal A}(1-r)^{-k(b-s)}
 \le\||J_b|^2\|_{\mathcal A}(1-L(b-a))^{-k}.
$$
All denominators are positive. For every interval the calculation
bounds $\||J_b|^2\|_{\mathcal A}$ strictly below
$[\frac32(1+(ar/2)^2)(1-L(b-a))]^k$ as follows.

Truncate $(1+rw)^{b/2}$ at degree $D\ge2$ and round each
coefficient toward zero in units of $1/S$ with $S=10^9$.
If the integer vector is $v$ and $m=\sum_i|v_i|/S$, the
one-factor error is at most
$$
 E=(D+1)/S+\left|\binom{b/2}{D+1}\right|r^{D+1}/(1-r)
$$
since subsequent ratios in absolute value are at most $r$.
The $2k$-factor error is at most $(m+E)^{2k}-m^{2k}$ by
expansion. Multiply the integer polynomials and their reversals
at strides $a_j$, which only shifts the autocorrelation.
Divide the absolute coefficient sum by $S^{2k}$ and add the
error. To extract the coefficients exactly, use base $2^w$
with $2^{w-1}>(Sm)^{2k}$. Adding $2^{w-1}$ in every output
position gives digits strictly between zero and $2^w$.
Unpacking and subtracting the offsets recovers the signed
coefficients without carries.

At $p=1/5$ and $s=53/25$, the strict inequality
$[\frac32(1+(53/200)^2)]^{25}(4/5)^{53}>1$ makes (2)
strictly positive, also in a right neighborhood by continuity.
Thus $\theta_*(1/5)>53/25$. Reflection leaves each mask
unchanged. At $p=1/2$, pointwise comparison with $19/40$
gives the stated bound with $P_{19/40}$.

## 4. Obstruction for an individual finite block

Suppose $0<p<1$, $s>0$ is not an even integer, and
$\|F\|_{\mathcal A}\le1$. Absolute convergence and $F(0)=1$
force all Fourier coefficients to be nonnegative.

For $p\ne1/2$, reflection allows $p<1/2$. The series
$G(w)=\sum_{n\ge1}\widehat F(n)w^n$ has radius $R>1$
by strip analyticity. It cannot have finite radius. Indeed
$F(t)=\widehat F(0)+G(e(t))+G(e(-t))$ continues along the
negative imaginary axis, as each base factor is positive
there. This would extend $G$ across $w=R$ by the local
inverse of $e(t)$, since the term at $1/w$ is regular.
For nonnegative coefficients such extension is impossible.
Letting $w\uparrow R$ in each derivative gives the series of
that derivative at $R$ by monotone convergence. Evaluating
the Taylor series at $R+\delta$ for small $\delta>0$ and
interchanging nonnegative sums would then give convergence
of the original series there.

Infinite radius would make $F$ entire. Yet at
$t=(1/2+i\log(1/r)/(2\pi))/a_0$ the first base
$(1+r e(a_0t))(1+r e(-a_0t))$ has a simple zero.
All other factors are nonzero, having smaller frequencies.
The noninteger power $s/2$ prevents holomorphic extension
there from the open strip below it.

For $p=1/2$, $F$ is smooth near zero. Apply
$(2I-\tau_h-\tau_{-h})^m$ there, where $\tau_h$ translates
by $h$. After division by $h^{2m}$ the result is bounded
as $h\to0$ by Taylor expansion. On the Fourier side
the multipliers are $(2\sin(\pi n h)/h)^{2m}$.
Fatou's lemma gives finite moments of every even order
of the nonnegative coefficients. Thus $F$ would be smooth
everywhere. At $1/(2a_0)$ only the first cosine vanishes,
so the factor with local behavior $|t-1/(2a_0)|^s$ rules
this out. This obstruction concerns each fixed block.
It gives no uniform gap as the block length increases.

## 5. Separate continuum certificates

Here is the additional finite hypothesis for each critical cutoff.
Use $B=3^k$, $Q=2^{42}$, $Z=2^{54}$, $N=2^{25}$ and the indicated
row. Write $\widetilde F$ for the block at $s_0$ with mask parameter
$a$ in place of $4p(1-p)$. The last row uses $a=399/400<1$,
so $\widetilde F\ge F_{k,s_0}^{(1/2)}$, including at its zeros.

| $p$ | $a$ | $k$ | $1000s_0$ | $c_0$ | $U$ | $10^9 b$ |
| --- | --- | --- | --- | --- | --- | --- |
| $1/4$ | $3/4$ | 11 | 1681 | 50836986330 | 1 | 1680933899 |
| $1/3$ | $8/9$ | 11 | 1275 | 50836964286 | 3 | 1274949740 |
| $1/2$ | $399/400$ | 10 | 1046 | 76177105026 | 6020 | 1045689566 |

Require a nonnegative integer vector $(c_i)_{0\le i<B}$
with the listed initial entry and $c_0+2\sum_{i>0}c_i=Q$.
Put
$$
 M(t)=\frac{c_0+2\sum_{i>0}c_i\cos(2\pi i t)}Q,\quad
 f=M-\widetilde F,\quad x=2\pi B t .
$$
In the cosine sum $i$ is an integer index. Define
$$
 A_2=\frac{as_0}{8}\sum_j(a_j/B)^2,\quad
 A_4=\frac{as_0}{96}\sum_j(a_j/B)^4,\quad
 v=\sum_{i>0}\frac{i^2 c_i}{QB^2}.
$$
The first vector test is $A_2-v>(A_4+A_2^2/2)/9$.
It gives $M\ge1-vx^2\ge\widetilde F$ on $|t|\le1/(20B)$.
Indeed $|x|<1/3$, and the fourth-order cosine bound gives
$\log\widetilde F\le -A_2x^2+A_4x^4\le0$.
The quadratic Taylor upper bound for the exponential of this
nonpositive quantity gives the claimed comparison.

For the second vector test let $d_i$ be the fixed-point values
of $Z f(i/N)$ calculated below. Write
$D_i=d_{i-1}-2d_i+d_{i+1}$ with reflection about $N/2$ and
$E=1+\lfloor ZU(1571B/(250N))^4\rfloor$. Require
$$
 \min_{\lfloor N/(20B)\rfloor\le i<N/2}
 \left(8\min(d_i,d_{i+1})-
       \max(0,\max(D_i,D_{i+1})+E)\right)>8Z/10^7. \tag{4}
$$

To see why (4) suffices, set $r=1/3,1/2,19/21$ in row order.
The derivative of order $l$ of $\log\widetilde F$ in $x$ is bounded
in absolute value by
$$
 L_l=\frac{s_0}{3^l-2^l}\sum_{m\ge1}m^{l-1}r^m .
$$
This follows from the logarithmic series and the geometric sum
of the normalized frequencies to power $l$. Thus
$|f^{(4)}|\le1+L_1^4+6L_1^2L_2+3L_2^2+4L_1L_3+L_4\le24U/5$,
using $\widetilde F\le1$ and $\deg M<B$. The last inequalities
are rational checks. For $h=2\pi B/N$, a centered second difference
approximates $h^2 f''$ with error at most
$h^4\|f^{(4)}\|_\infty/12$. Linear interpolation of $h^2 f''$
adds at most $h^4\|f^{(4)}\|_\infty/8$. Together these cost at
most $Uh^4<E/Z$. The drop below the smaller endpoint is at
most $h^2\max(0,\sup f'')/8$ on each cell. Consequently a
uniform nodal error $\eta$ costs at most $3\eta/2$ in (4)
after division by $8Z$. The first cell overlaps the region of
the first test. Symmetry covers the remaining half period.

### Fixed-point error

The [continuum calculation](evidence/main.py) adapts the transform
of L13720. The search for $c_i$ is separate from the two tests.
All errors in this paragraph are measured in units of $1/Z$.
Splitting each signed integer at $2^{27}$ gives the exact floor of
a product divided by $Z$. Scalar rotation components and the
power $2^{-s_0/2}$ are enclosed to within two units by interval
arithmetic. After at most 25 complex multiplications the error
in any rotation is below 160 units, by iterating
$T'= (1+3/Z)T+6$ from zero. In the radix-two transform of the
one-sided coefficients the first seven stages group indices
separated by at least $N/128>B$. Each such group contains at
most its initial entry and those stages are exact. Each exact
partial transform has magnitude at most $(1+c_0/Q)/2<0.51$.
The remaining at most 18 stages have errors bounded by iterating
$R'=(2+160/Z)R+90$ from zero, allowing for the rotation and
the four real multiplications. Doubling the real part and
subtracting the constant gives error below $5\cdot10^7$ units.

For the mask, the computed base $1-a(1-\cos(2\pi t))/2$
is within 83 units and exceeds $1/401$. Taking its power
$s_0/2$ amplifies this error by at most 401. At most eight
doublings put the base in $[1/2,1+83/Z]$. Compensate by
multiplying by $2^{-s_0/2}$ per doubling, with error at most
three units per step. For the rescaled base $1-y$ we have
$|y|\le1/2$. In $1-(1-y)^{s_0/2}$ the nonconstant coefficients
are positive and sum to one. The tail after degree 75 costs
at most $Z2^{-75}$ units. Horner evaluation with unit errors
on coefficients and multiplications costs less than six units
by geometric summation. Including the compensation and the
products of at most eleven factors costs below $5\cdot10^5$
units in all, since the exact factors have modulus at most one.
All split products use operands smaller than $2Z$ in magnitude,
so the high parts have magnitude at most $2^{28}$ and each
cross sum fits signed 64 bits. The largest unsplit mask
numerator is bounded by $399(Z+83)<2^{63}$. The index
products and the differences in (4) are also within range.
Thus $\eta=6\cdot10^7/Z$ suffices and $3\eta/2<10^{-7}$.

### Conversion to critical moments

These tests imply $M\ge F_{k,s_0}^{(p)}$, with $M(0)=1$ and
nonnegative coefficients. Write $c=c_0/Q$. By the normalized
majorant and rational dilution inequality of L13720(c),
$\chi_p(t s_0)\le\max(0,1+t\log c/(kg))$ for $0\le t\le1$.
Each row satisfies $c<(2/3)^k$ and
$$
 b-10^{-9}<\frac{s_0 k g}{\log(1/c)}<b.
$$
The scalar calculation reduces logarithms to $1\le y<2$
by powers of two, using $\log 2=\log(3/2)+\log(4/3)$.
For $z=(y-1)/(y+1)$, sum $2z^j/j$ over positive odd
$j\le39$, with remainder bounded by $2z^{41}/(1-z^2)$.
Taking $t=kg/\log(1/c)$ proves the conditional cutoff in each
row. In particular the middle scalar lies strictly above
$1.274949739$.
