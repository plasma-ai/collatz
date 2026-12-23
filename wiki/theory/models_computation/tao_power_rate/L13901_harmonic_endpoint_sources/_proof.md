---
name: theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_proof
desc: |
  Compare a shortcut step with a fair choice of height on a
  full binary and ternary period. Cut the resulting differences
  at their ternary scale. The component masses follow from
  the change of a site cutoff. A finite set of restart paths
  then suffices to remove the upper input tail.
tags: []
sources: []
created: 2026-12-15T20:30:02Z
updated: 2026-12-22T21:32:38Z
---

# theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_index|the statement]].
For (1)–(6) only two inputs are needed. The tilted minimum law in
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
gives the component densities. We use the local comparison
and the agreement after stopping in
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|L13790, Sections 1 and 2]].
The [signed row proof](signed_row.md) gives the estimates
in (A)–(C) for the last positions in (5).
Write $\theta=\log_2 3$ and $\gamma=1-\theta/2$, so
$c=\gamma\ln2$. A uniform start at height $b$ is uniform
on the positive integers through $2^b$.

## 1. Comparing two successive periods

A word of $j$ parities specifies exactly one residue
modulo $2^j$. Indeed if $k$ odd departures have been
prescribed in $j$ steps, then on that class the endpoint
is affine of slope $3^k/2^j$. Adding $2^j$ preserves the
word and changes the endpoint by $3^k$, flipping its
parity. This proves the assertion by induction from
the empty word.

Consider the two maps $x\mapsto x/2$ and
$x\mapsto(3x+1)/2$ modulo $3^r$, dividing by inversion
of two. Start uniformly and choose the maps by independent
fair bits. For $0\le j\le r$ the density after $j$
steps relative to uniform measure is $K_j$ reduced
to this modulus. To see it, suppose $j<r$ and the
density has period $3^j$. The first map has inverse
$2y$. The second has three preimages for $y=2\bmod3$
and none otherwise. The three have equal density since
they agree modulo $3^{r-1}$. Thus the new density is
exactly (2), with period $3^{j+1}$. This proves the
claim and the mean-one assertion. In (2) the even term
alone gives the lower bound $2^{-(j+1)}$ by induction,
and the two terms together give the upper bound $2^{j+1}$.

On ordinary inputs uniform through any positive multiple
of $2^j3^r$ the first $j$ parities and the initial
residue modulo $3^r$ are independent and uniform, by
the binary bijection and the Chinese remainder theorem.
Consequently the ordinary endpoint reduced modulo $3^r$
has exactly the law just described when $j\le r$.

Use the following comparison from
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|L13790, Section 1]].
At large real height $b$, replace the first departure
by a fair bit $e$ and take a fresh uniform start at
height $b-1+\theta e$. At any time at least
$1+\lfloor b^{1/8}\rfloor$ the endpoint laws differ
in $\ell^1$ by $O_D(b^{-D})$ for every $D>0$, counting
the bit as one step. Indeed the cited comparison couples
the states and counts by that time, and equal states
stay equal.

Take $r=j+1$ and $b=(j+1)(1+\theta)$. The original
interval has length $2^{j+1}3^{j+1}$. The two fresh
intervals have lengths $2^j3^{j+1}$ and $2^j3^{j+2}$.
Thus modulo $3^{j+1}$ the original density at time
$j+1$ is $K_{j+1}$ and both fresh densities after
the remaining $j$ steps are $K_j$. For large $j$
the comparison applies, and reduction cannot increase
the distance. The resulting $\ell^1$ distance is
precisely $\operatorname{av}|K_{j+1}-K_j|$. Enlarge
the constant for bounded $j$.

For $i\ge1$ a nonzero contribution to $B_i$ on
$[X,2X)$ requires $2X>3^{i-1}$. Bound the cutoff by
one. The numerator $K_i-K_{i-1}$ then has period
$3^i<6X$. Cover the interval by full
periods of total length $O(X)$, use the preceding
mean absolute bound and divide by $X$. For $i=0$
sum $1/y$ on the interval. This gives (4).

## 2. Cutting the periodic differences

Let $V$ push forward along $T$ with factor one on
even departures and $3x/(3x+1)$ on odd departures
from $x$. Then $V^j h(y)=K_j(y)/y$ by (2).
For the odd predecessor $x=(2y-1)/3$ the coefficient
of $K_j(x)$ after multiplying by $y$ is
$3y/(3x+1)=3/2$, and for the even predecessor it
is $1/2$. Write
$$
               W_i=V^{i+1}h-V^i h .
$$
For $i\ge1$ we have $B_i(y)=[y>3^{i-1}]W_{i-1}(y)$.
At a fixed $y$, among positive indices through $n$
exactly those up to $\min(n,\lceil\log_3 y\rceil)$
are retained by the cutoff. For $y=3^k$ this means
indices at most $k$, including no positive index
at $y=1$. Telescoping proves the formula for $U_n$.
Since $2^{\lceil\log_3 y\rceil}\le2y^a$, the period
bounds give both inequalities in (5).

All vectors here are well defined site by site, since
a site has at most two predecessors. By the definition
of $\sigma_i$,
$$
       A U_k-U_{k+1}=\sum_{i=0}^k\sigma_i.
$$
Iterate from $U_0=\mu_0$. The difference $\mu_n-U_n$
is $\sum_{k=0}^{n-1}A^{n-1-k}\sum_{i=0}^k\sigma_i$,
giving exactly the range $0\le j<n-i$ in (5).

To prove (6), first consider $(A-V)B_i$. An odd input
$x$ carries an extra factor $1/(3x+1)$ and an even
input contributes nothing. Also $x/2\le Tx\le2x$.
Thus for $2^r\le x<2^{r+1}$, $r\ge0$, the contribution
to the first absolute moment sum of order $m$, bounded
before combining terms at a common image, is at most
$$
         O_{D,m}\big(2^{-r}(1+i+r)^m(1+i)^{-D}\big)
$$
by (4). This is summable in $i,r$ for $D>m+1$.

The rest of $\sigma_0$ is $Vh-B_1-h=[y=1]W_0(y)$.
For $i\ge1$, the remaining difference is
$$
 V B_i-B_{i+1}
       =V\big([x>3^{i-1},\ Tx\le3^i]W_{i-1}(x)\big).          \tag{7}
$$
Indeed $VW_{i-1}=W_i$ and $Tx>3^i$ implies $x>3^{i-1}$.
Thus the sign is positive on the retained input term
in (7), with the sign of $W_{i-1}$ itself unrestricted.
All inputs there lie in $3^{i-1}<x\le2\cdot3^i$.
Here $W_{i-1}=B_i$, the weights of $V$ are at most
one, and the interval is covered by a bounded number
of octaves. Its contribution is $O_{D,m}((1+i)^{m-D})$
by (4), proving the first bound in (6).

For $0<w_{ix}<e^{-i}x^{-4}$ use
$$
 w_{ix}(1+|\ln w_{ix}|)^m\ll_m
             \sqrt{w_{ix}}\le e^{-i/2}x^{-2}.
$$
The remaining positive weights are bounded above
by the first sum for $m=0$, and $-\ln w_{ix}\le i+4\ln x$.
The first bound now proves the second.

## 3. The mass in a component

The relation defining the components is an equivalence
relation since paths agreeing at a site agree thereafter.
Each component indicator $f$ satisfies $f(Tx)=f(x)$.
By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778, parts (a) and (b)]]
its density equals its probability under the law of
the first minimum of $2^{j/128}T^j x$ in the limit
of uniform starts. The probabilities therefore sum
to one. Each component contains an integer prime
to three, by removing initial halvings and taking
one odd departure. From this integer every later
site is prime to three. The site at its first tilted
minimum is odd since a halving decreases the tilted
value. It is its own tilted minimum by restricting
to the remaining path. Such a site has positive
probability under the cited law, proving $p_C>0$.

Fix $f=[x\in C]$ and put
$H_X(x)=[Tx\le X]-[x\le X]$. Testing the sources
through $X$ gives the exact identity
$$
 \sum_{i\ge0}\sum_{y\le X} f(y)\sigma_i(y)
           =\sum_{i\ge0}\sum_x f(x) B_i(x)H_X(x).              \tag{8}
$$
The subtraction at $i=0$ supplies $B_0=h$, and
invariance moves $f$ from the output back to the input.
Both expressions are finite at fixed $X$ by the
cutoffs and the bound $x\le2X$ on relevant inputs.
The left side tends to the signed mass $s_C$ by (6).

On the right, $H_X$ is supported in $[X/2,2X]$.
The tail after index $m$ costs at most $E_m$ with
$E_m\to0$, uniformly for $X\ge2$, by (4). At fixed
$m$ the sum through $m$ uses $U_m=V^m h$ on this
band for all large $X$. One may replace it there
by $A^m h$ at cost $o_{X\to\infty}(1)$. Indeed
$$
        A^m h-V^m h=
         \sum_{r=0}^{m-1} A^{m-1-r}(A-V)V^r h
                  \ \in\ell^1,
$$
since $V^r h\le2^r h$, the weight difference saves
a factor at most $1/x$, and $A$ contracts $\ell^1$.
The band tends to infinity.

Average these comparisons for $0\le m<N$ with $N$
fixed. Moving $A^m$ onto the test and telescoping,
we obtain
$$
 \limsup_{X\to\infty}\left|
 s_C-\frac1N\sum_x\frac{f(x)}x
                  \big([T^N x\le X]-[x\le X]\big)
                    \right|
        \le\frac1N\sum_{m=0}^{N-1}E_m .                       \tag{9}
$$
On a word of length $N$ and odd count $k$, the first
cutoff on $x$ in (9) is $2^N3^{-k}X+O_N(1)$. The
reciprocal sum in a fixed class modulo $2^N$ between
$\alpha X+O_N(1)$ and $\beta X+O_N(1)$ tends to
$2^{-N}|\ln(\beta/\alpha)|$ for fixed positive
$\alpha,\beta$, by partial summation. Thus replacing
all first cutoffs by $e^{cN}X$ costs in the limit
at most
$$
     \frac1N\mathbb E|N\ln2-J\ln3-cN|=O(N^{-1/2}),
                 \qquad J\sim\operatorname{Bin}(N,1/2).
$$
Here we bounded $f$ by one on every word class.
The replacement leaves the sum of $f(x)/x$ over
$X<x\le e^{cN}X$, divided by $N$. At fixed $N$ this
tends to $cp_C$ by the ordinary density and partial
summation. Letting $N$ tend to infinity in (9)
proves (3).

## 4. The signed part in total variation

Write
$$
        M_n=\sum_C\frac{p_C}n\sum_{j=0}^{n-1}
                                     \Delta_{T^j z_C}.
$$
We first prove
$$
                     \|G_n/(cn)-M_n\|_1\longrightarrow0.       \tag{10}
$$
For a fixed $(i,x)$ with $x\in C$, compare
$$
    \frac1n\sum_{0\le j<n-i}\Delta_{T^j x}
           \quad\text{and}\quad
    \frac1n\sum_{0\le j<n}\Delta_{T^j z_C}.
$$
If $T^r x=T^t z_C$, the two initial segments
cost at most $(r+t)/n$ for all sufficiently
large $n$. The remaining lists agree for their
common length, and the length difference costs
$|i+r-t|/n$. Thus the norm of the difference
tends to zero for every fixed atom. It is at most
two for all $n$, taking the first sum empty for
$i\ge n$. Multiply by $\sigma_i(x)/c$ and sum.
Absolute summability in (6) justifies passage to
the limit, and (3) identifies the result as (10).
No bound uniform in the atom on either meeting
time is needed.

## 5. Restricting the inputs

Let $\nu_n$ denote the first measure in (1). To
pass from (10) to $\nu_n$, we show that a set of
$O_R(n)$ sites contains all but a small part of
$\nu_n$ for large fixed $R$. The positive background
$U_n/(cn)$ has vanishing mass on any such set.

Use the state comparison in
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|L13790, Section 2, (3)]].
Couple a uniform start $X$ at integer height $b>R$
with a sequence of mutually independent fair bits.
Write $J_j$ for the count of ones through $j$ bits and set
$$
        b_j=b-j+\theta J_j,\qquad
        \tau=\min\{j\ge0:b_j\le R\}.
$$
There is a coupling with a restart
$Y\le2^R$ such that, outside probability $O(R^{-2})$
uniformly in $b>R$, one has
$$
                T^n X=T^{n-\tau}Y
                    \quad(n\ge\tau+C_0 R^{1/8})
$$
for an absolute $C_0$. Only this equality of
ordinary states is used.

Fix a large integer $R$ and let
$$
 S_{n,R}=\{T^j y:1\le y\le2^R,\ 0\le j\le n\},\qquad
 b_*=\lfloor\gamma n-n^{2/3}\rfloor .
$$
For $R<b\le b_*$ put $k=n-\lceil C_0R^{1/8}\rceil$.
For large $n$ the mean of $b_k$ is
$b-\gamma k\le-n^{2/3}+O_R(1)$ and its variance is
$O(n)$. Therefore $\Pr(\tau>k)\le\Pr(b_k>R)=O(n^{-1/3})$
uniformly over those $b$ by Chebyshev's inequality.
It follows that
$$
     \Pr(T^n X\notin S_{n,R})\ll R^{-2}+n^{-1/3}.
$$
The sum of $1/x$ on $2^{b-1}<x\le2^b$ for the same
exceptional endpoints is at most twice this probability,
by bounding each weight by $2^{1-b}$. Sum over $b$.
The omitted initial and final ranges have total harmonic
mass $O(R+n^{2/3}+1)$ since $e^{cn}=2^{\gamma n}$.
After normalization this gives
$$
           \limsup_{n\to\infty}\nu_n(S_{n,R}^c)\ll R^{-2}.
                                                                  \tag{11}
$$

By (5), $U_n(y)\le2y^{-1+a}$ with $0<a<1$.
The sum on a set of $m$ sites is $O(m^a)$ by
comparison with the first $m$ sites. Since
$|S_{n,R}|\le2^R(n+1)$, the sum on $S_{n,R}$
is $o_R(n)$ as $n$ tends to infinity at fixed $R$.
Pointwise $\nu_n\le\mu_n/(cn)$. Hence
$$
 \sum_y(\nu_n(y)-M_n(y))_+
     \le \nu_n(S_{n,R}^c)+\frac1{cn}\sum_{y\in S_{n,R}}U_n(y)
                             +\|G_n/(cn)-M_n\|_1 .
$$
Let $n$ tend to infinity and then $R$ tend to infinity.
By (10)–(11) the positive part tends to zero. The
mass of $\nu_n$ tends to one by the harmonic sum,
and $M_n$ has mass one. Thus the negative part has
the same zero limit, proving (1).

## The difference of two consecutive dates

Subtract (5) at $n-1$ from (5) at $n$. Each summand indexed
by $i<n$ leaves just the term at $j=n-1-i$, so
$$
 \mu_n-\mu_{n-1}=B_n+\sum_{0\le i<n} A^{n-1-i}\sigma_i.
$$
For $n\ge3$ we have $2^n\le3^{n-1}$. Hence $B_n$ vanishes
through $2^n$, proving the signed row identity. Both dates
use this same output range. The input cutoff in (1) plays
no role. The [remaining proof](signed_row.md) estimates
this sum by cutting paths at their first tilted minimum.

## Author's checks

The author checked the first source directly from the
inverse branches. We have $U_1(1)=U_1(2)=1$ and
$\mu_1(1)=1/2$, $\mu_1(2)=1+1/4$. Hence
$\sigma_0(1)=-1/2$ and $\sigma_0(2)=1/4$. The negative
term at one agrees with $W_0(1)$ in Section 2.
The author also checked the three interval lengths
in Section 1, the strict cutoff at $y=3^k$, the
sign of (8) by taking the cutoff back to the input,
and the order of limits in (9) and (11).
