---
name: theory/models_computation/tao_power_rate/L13902_powers_of_endpoint_weights/_proof
desc: |
  Subtract the periodic contribution to the pole on successive
  ternary scales. Bound all derivatives of a signed source atom
  by counting its visits. The return factor then gives the same
  limit on cycles and on paths of distinct sites.
tags: []
sources: []
created: 2026-12-15T20:30:02Z
updated: 2026-12-15T20:30:02Z
---

# theory/models_computation/tao_power_rate/L13902_powers_of_endpoint_weights/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L13902_powers_of_endpoint_weights/_index|the statement]].
The proof uses the decomposition and estimates of
[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_index|L13901]].
In particular $p_C>0$ and $\sum_Cp_C=1$. For $n\ge1$
and $0\le i<n$ we use
$$
 \begin{aligned}
 \mu_n(y)&=U_n(y)+G_n(y),\\
 U_n(y)&=K_{\min(n,\lceil\log_3 y\rceil)}(y)/y,\\
 G_n(y)&=\sum_{0\le i<n}\sum_{x\ge1}\sigma_i(x)m_{ix}(y),\\
 m_{ix}(y)&=\sum_{j=0}^{n-i-1}[T^j x=y].
 \end{aligned}                                                \tag{4}
$$
In particular $U_n(1)=1$. For $a=\log_3 2<1$ we have
$\tfrac12 y^{-1-a}\le U_n(y)\le 2y^{-1+a}$.
The $K_j$ have periods $3^j$, mean one and bounds
$2^{-j}\le K_j\le2^j$. Write $\operatorname{av}$ for
the average over a common period. For every $D>0$ and
integer $k\ge0$ we use
$$
 \begin{aligned}
 \operatorname{av}|K_j-K_{j-1}|&\ll_D j^{-D}
                                          &&(j\ge1),\\
 \sum_{i\ge0}\sum_{x\in C}\sigma_i(x)&=\alpha_C=cp_C,\\
 \sum_{i,x:\,w_{ix}>0} w_{ix}(1+|\ln w_{ix}|)^k&<\infty,
                         \qquad w_{ix}=|\sigma_i(x)|.
 \end{aligned}                                                \tag{5}
$$
For $s>0$ the power sum in $R_n$ converges. At most
$2^n$ inputs have the same endpoint, so the sum even
without the denominator is at most $2^{ns}\zeta(1+s)$
by convexity. Fix $S>0$ and $k\ge0$ throughout.

## 1. Removing the pole

First consider
$$
       F_n(s)=\sum_{y\ge1}U_n(y)^{1+s}-\zeta(1+s).
$$
We prove that $F_n$ extends to $[0,S]$ with $C^k$ norm
bounded independently of $n$. Telescope from $U_0(y)=1/y$.
In the $j$th difference put $X=3^{j-1}$ and
$$
 \begin{aligned}
 b_s(y)&=K_j(y)(K_j(y)/X)^s
              -K_{j-1}(y)(K_{j-1}(y)/X)^s,\\
 g_s(u)&=u^{-1-s}\qquad(u\ge1).
 \end{aligned}
$$
Using $U_j(y)\le2^j/y$ gives convergence for fixed
$j$ and $s>0$. By (4) the difference is exactly
$$
        \frac1X\sum_{y>X} b_s(y)g_s(y/X).                     \tag{6}
$$
In particular $y=X$ is excluded even at $j=1$.

Every derivative of $b_s$ in $s$ through order $k+1$
has mean absolute value $O_{k,S,D}(j^{-D})$ for any
$D>0$. Indeed on $2^{-j}\le v\le2^j$ the derivative
in $v$ of $v(v/X)^s\ln^r(v/X)$ is $O_{r,S}((1+j)^r)$
since $v/X\le2$ and $|\ln(v/X)|\ll j$. Apply (5)
with a larger power.

Let $\bar b_s=\operatorname{av} b_s$. For the centered
part in (6), partial sums of each derivative of
$b_s-\bar b_s$ are bounded by twice the period $3X$
times the mean absolute bound. Each derivative in $s$
of $g_s$ through order $k$ tends uniformly to zero at
infinity and has uniformly bounded variation on
$[1,\infty)$. Its derivative in $u$ is bounded by
$O_{k,S}(u^{-2}(1+\ln u)^k)$. Thus partial summation,
including on tails for each fixed $j$, gives a $C^k$
extension of the centered part of norm $O_{k,S,D}(j^{-D})$.

For the mean part set
$$
 E_X(s)=\frac1X\sum_{y>X}g_s(y/X)-\int_1^\infty g_s(u)\,du
                 \qquad(s>0).
$$
Subtract the integral on each interval
$[(y-1)/X,y/X]$ separately. The same variation bound
shows that these differences extend in sum to $[0,S]$
with $C^k$ norm $O_{k,S}(1/X)$. The mean part in (6)
is $\bar b_s E_X(s)+\bar b_s/s$. Here $\bar b_0=0$, so
$$
     \frac{\bar b_s}{s}=\int_0^1\bar b'_{vs}\,dv.
$$
Its $C^k$ norm too is $O_{k,S,D}(j^{-D})$. Summing the
bounds over $j$ proves the assertion for $F_n$.

At zero the last integral gives $\bar b'_0=D_j-D_{j-1}$,
since the two means of $K$ are equal. Hence
$D_n\to D_\infty$ and, with summation in increasing $y$,
$$
        F_n(0)=D_n+\sum_{y\ge1}(U_n(y)-1/y).                  \tag{7}
$$
Indeed the centered part at zero is the corresponding
ordinary sum for the difference at step $j$, while
$\bar b_0 E_X(0)=0$. Direct substitution at zero in the sum of
powers would miss the extra constant.

## 2. Periodic sites

Let $\Pi$ be the set of all periodic sites. Each positive
length $l$ word gives at most one fixed point since its
affine slope is $3^q/2^l\ne1$, with $q$ odd departures.
Thus $L_n>1$ only on a finite subset of $\Pi$.

We need the stronger bound
$$
          \sup_n\sum_{y\in\Pi} U_n(y)(1+\ln y)^k<\infty.       \tag{8}
$$
First, $|\Pi\cap[1,Y]|\ll Y^{1-\eta}$ for some $\eta>0$.
Take $m=\lfloor\log_2 Y\rfloor$. Each length $m$ word
is one residue class modulo $2^m$. In fact extending
the word by one letter separates the two lifts since
adding $2^m$ to the input adds $3^q$ to the endpoint.
There are at most two positive representatives of each
class through $Y$. The fraction of words with more
than $3m/5$ odd departures is exponentially small in
$m$, bounded by $((1+v)/(2v^{3/5}))^m$ for $v>1$
sufficiently close to one by weighting each word by
$v^q$. The other words give outputs at most
$3^{3m/5}2^{-m}Y+(3/2)^m$. The second term bounds
the affine offset by summing the geometric series of
the additions of $1/2$. Since $3^3<2^5$, this bound
is $O(Y^{1-\eta'})$ for some $\eta'>0$. Distinct
periodic sites have distinct images at time $m$,
which proves the count.

On $Y\le y<2Y$ with $Y$ dyadic, first use
$U_b$ for $b=\min(n,\lfloor(\eta/2)\log_2Y\rfloor)$.
Its sum over periodic sites here is $O(Y^{-\eta/2})$
since $U_b(y)\le2^b/y$. For $b<j\le n$ use the bound
on $B_j=U_j-U_{j-1}$ from L13901 (4). Its absolute
sum over this interval is $O_D(j^{-D})$. The tail in
$j$ therefore saves every fixed inverse power of
$1+\ln Y$, giving (8) after summation.

Since $1\le L_n(y)\le n$ and $|\ln U_n(y)|\ll1+\ln y$,
inserting $L_n^{-s}$ into the power sum defining $F_n$
costs $O_{k,S}((1+\ln n)^k)$ in $C^k$ by (8). After
division by $n$ the entire $U_n$ contribution with
$\zeta(1+s)$ subtracted tends to zero in $C^k$.

## 3. Uniform truncation of the signed sum

For $0\le r\le k$ let
$$
 \phi_{s,r}(u)=
 \begin{cases}
   u^{1+s}(\ln u)^r & (u>0),\\
   0 & (u\le0).
 \end{cases}
$$
The zero extension allows negative values when only
part of the signed sum in (4) has been taken. On any
fixed bounded interval, uniformly in $0\le s\le S$,
$$
 |\phi_{s,r}(u)-\phi_{s,r}(v)|
    \ll |u-v|(1+\ln^+(1/|u-v|))^k                             \tag{9}
$$
for $u\ne v$, where $\ln^+ z=\max(0,\ln z)$. Indeed on
the positive part integrate the bound
$O((1+\ln^+(1/u))^k)$ for the derivative in $u$.
The integrand decreases, and its integral from zero
to $t$ is $O(t(1+\ln^+(1/t))^k)$ by setting $u=tv$.

Write $\lambda_y=L_n(y)$ for the rest of the proof.
For one pair $(i,x)$ in (4) put $m_y=m_{ix}(y)$. Then
$$
          m_y\le \lambda_y,\qquad
          \sum_{y:\,m_y>0} \lambda_y\le 2n .                  \tag{10}
$$
In fact a path visits a nonperiodic site at most once.
If it spends $b$ steps on a cycle of length $l$, at most
$\min(b,l)$ periodic sites contribute, with total at most
$\min(b,l)\lceil n/l\rceil\le b+n$. Adding the transient
part proves the sum bound, also when $l>n$. Each
periodic site is visited at most $\lceil b/l\rceil$
times, proving the other inequality in (10).

By (5) and (10) the ratio $(U_n+G_n)/L_n$ for any
partial sum is bounded in absolute value by
$2+\sum_{i,x}w_{ix}$. The contribution still to be
handled in $R_n$ is
$$
 \frac1n\sum_y \lambda_y\left[
      \phi_{s,0}\left(\frac{U_n(y)+G_n(y)}{\lambda_y}\right)
       -\phi_{s,0}\left(\frac{U_n(y)}{\lambda_y}\right)\right].
                                                                  \tag{11}
$$
For a finite list of pairs the sum is finite and the
$r$th derivative replaces $\phi_{s,0}$ by $\phi_{s,r}$.
Adding one pair of weight $w=w_{ix}>0$ changes that
derivative by at most a constant depending on $k,S$ times
$$
 \frac{w}{n} \sum_{m_y>0}m_y
       \left(1+|\ln w|+\ln(\lambda_y/m_y)\right)^k
              \ll_k w(1+|\ln w|)^k .                         \tag{12}
$$
The estimate holds even with the absolute value taken
inside the sum over sites. Use (9) with argument
difference $w m_y/\lambda_y$, then bound
$(1+\ln(\lambda_y/m_y))^k\ll_k \lambda_y/m_y$ and apply (10).

By (5), (12) is summable over all pairs independently
of $n$. Hence (11) is the $C^k$ limit on $[0,S]$ of
its finite truncations with the errors uniform in $n$.
For the identification, at each site (4) gives the
pointwise limit, with a positive final argument since
the all-even predecessor always exists. The estimate
with absolute values inside the sum ensures convergence
to that sum and justifies termwise differentiation
including right derivatives at zero.

## 4. Contribution from one component

Fix the finite list first. For any component represented
on it let $a_C$ be the sum of its signed weights. On
a cycle of length $l$ each listed path in that component
visits each cycle site $n/l+O(1)$ times, since the time
to reach the cycle and the omitted length $i$ are fixed.
At these sites $\lambda_y=\lceil n/l\rceil$, so $G_n(y)/\lambda_y$
for the partial sum tends to $a_C$ and $U_n(y)/\lambda_y$
tends to zero. Also $l\lambda_y/n\to1$. The finitely many
transient sites contribute $O(1/n)$.

For a component without a cycle, choose one orbit in
it. Its states are distinct. Each listed path joins it
with a fixed shift, so the common interval along this
orbit has $n+O(1)$ sites of weight $a_C$. Only $O(1)$
other sites from the list occur in this component.
All have $\lambda_y=1$. Along the common orbit $y$ tends to
infinity, so $U_n(y)$ tends to zero uniformly in $n$
there by the power bound following (4).

In both cases the contribution to the $r$th derivative
of (11) tends to $\phi_{s,r}(a_C)$ uniformly in $s$
by (9). In the second case choose a fixed initial
part so that $U_n$ on the remaining orbit is uniformly
as small as desired. The cost of discarding this
initial part tends to zero with $n$. The same modulus
applied to the sums within components bounds the cost
of adding each further pair to these limits by
$O_{k,S}(w(1+|\ln w|)^k)$. Now enlarge the list using
(5) and (12). It follows that the limit in (1) has
$r$th derivative $\sum_C\phi_{s,r}(\alpha_C)$, with
absolute uniform convergence. This proves (1) including
the extension at zero. It gives all the stated moments
by taking $s=0$ and using $|\ln p_C|\le |\ln\alpha_C|+|\ln c|$.

Since $\sum_Cp_C=1$, the derivative at zero is
$\sum_C cp_C\ln(cp_C)=c\ln c-c\mathcal H(p)$. At $s=1$
the subtraction $\zeta(2)/n$ tends to zero. This proves
(2). Both equalities in the criterion require the
probability $(p_C)$ to be concentrated on a single
component. Indeed $-p\ln p$ and $p-p^2$ are positive
for $0<p<1$ and vanish for $p=1$. Since every component
has positive density, concentration means there is only
one component. Every member then reaches one since the
orbit of one consists of one and two. Conversely, all
starts reaching one belong to its component.

## 5. Restoring the ordinary powers

At $s=0$ the finite correction from $L_n$ vanishes.
By (7) and (11),
$$
 nR_n(0)=D_n+\lim_{Y\to\infty}
                 \sum_{y\le Y}\big(\mu_n(y)-1/y\big).
$$
Here $\sum_y|G_n(y)|<\infty$ for each fixed $n$ by
(4)–(5). On the residue class of one length $n$ word
with $q$ odd departures, the condition $T^n x\le Y$
moves the input cutoff from $Y$ to
$2^n3^{-q}Y+O_n(1)$. The signed change in the sum of
$1/x$ on this class tends to
$2^{-n}(n\ln2-q\ln3)$ by integral comparison on the
progression. Averaging the count over words gives
$n/2$, proving $nR_n(0)=cn+D_n$.

Write $Q_n(s)$ for $R_n(s)$ without $\lambda_y^s$ in the
denominator. Then
$$
 Q_n(0)=R_n(0),\qquad
 Q_n'(0)=R_n'(0)+\frac1n\sum_y\mu_n(y)\ln \lambda_y.
$$
For fixed $t>0$, on $0\le s\le t/n$ we have
$Q_n''(s)=O_t((1+\ln n)^2)$. Indeed use $F_n/n$ from
Section 1 and multiply each summand of (11) by $\lambda_y^s$.
The multiplier and its first two derivatives are
bounded by $e^t(1+\ln n)^2$. Apply the product
rule and the absolute-sum version of (12) with $k=2$.

Taylor expansion now gives
$$
 nQ_n(t/n)=cn+D_n+t R_n'(0)
        +\frac tn\sum_y\mu_n(y)\ln \lambda_y
        +O_t((1+\ln n)^2/n).
$$
Finally $\zeta(1+s)=1/s+\gamma_{\rm E}+O(s)$ follows
from $E_1$ in Section 1 since
$1+E_1(0)=\lim_{Y\to\infty}(\sum_{y=1}^Y1/y-\ln Y)$
for integral $Y$. Add $\zeta(1+t/n)$ and apply (2)
and $D_n\to D_\infty$ to obtain (3).

## Author's checks

The author checked the constant separately at $n=1$.
Here $L_1=1$ and the three values of $K_1$ are
$1/2,2,1/2$, so $D_1=(\ln2)/3$. For $H_b=\sum_{x=1}^b1/x$
the one-step inverse branches give
$$
 \sum_{y\le3M}(\mu_1(y)-1/y)
   =-\tfrac12 H_{3M}+\sum_{j=0}^{M-1}\frac1{2j+1}
   =-\tfrac12 H_{3M}+H_{2M}-\tfrac12 H_M
      \longrightarrow c.
$$
Thus (7) adds $(\ln2)/3$ to the ordinary cutoff limit
in $R_1(0)$. The author also checked (10) when a path
ends before completing one circuit, the application
of (9) across zero for signed partial sums, and the
positive sign in $Q_n'(0)-R_n'(0)$ by differentiating
$1-L_n(y)^{-s}$ at zero.
