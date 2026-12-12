---
name: theory/models_computation/tao_power_rate/L13783_one_more_parity_bit/_proof
desc: |
  Subtracting an independent gap leaves an absolutely summable
  family of signed measures and one periodic error. The site
  boundary gives the density, and two adjacent cutoffs leave
  just the next parity bit.
tags: []
sources: []
created: 2026-12-12T05:13:17Z
updated: 2026-12-12T05:13:17Z
---

# theory/models_computation/tao_power_rate/L13783_one_more_parity_bit/_proof

[[theory/models_computation/tao_power_rate/L13783_one_more_parity_bit/_index|..]]

***

We use (E2) of [[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756]]
for the last ternary digit jointly with the number of halvings.
Only the implication from zero density to convergence uses
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]].
Write $[A]$ for the indicator of $A$. All sites are positive odd
integers unless indicated otherwise. Write
$$
 g(x)=v_2(3x+1),\quad Sx=(3x+1)2^{-g(x)},\quad
 G_j(x)=\sum_{i=0}^{j-1}g(S^i x),\quad b(x)=\frac{3x}{3x+1}.
$$
One $S$ step takes $g(x)$ shortcut steps.
A list of $j$ gaps of total $t$ fixes one input class of step
$2^{t+1}$. Indeed the first $t+1$ parities specify the positions
of all $j+1$ odd states through the last one. Each extra parity
bit chooses one lift since changing the start by $2^i$ changes
its image after $i$ shortcut steps by the odd number $3^r$, where
$r$ counts odd departures.

## 1. A periodic difference

On arrays at sites $x$ and nonnegative totals $v$, let $P$ send
mass to $(Sx,v+g(x))$. Let $A$ make the same move multiplying by
$b(x)$. Let $C$ add an independent gap of law $2^{-a}$, $a\ge1$,
to the total, leaving the site unchanged. It commutes with both
moves. Set $U_0(x,v)=[v=0]/x$ and $U_j=A^j U_0$.

Take independent gaps $a_i$ in reverse order with this law.
Write $H_j=\sum_{i=1}^j a_i$ and
$Y_j=\sum_{i=1}^j 3^{i-1}2^{-H_i}$. Then
$$
 U_j(y,v)=\frac{3^j}{y}\Pr(Y_j\equiv y\bmod 3^j,\ H_j=v).
$$
Here the congruence divides by powers of two modulo $3^j$.
It is exactly the condition for successive integral inverses
$y\mapsto(2^a y-1)/3$, by peeling off the first gap. Every such
inverse is positive and odd. Each step from $x$ to $y$ has
$b(x)/x=3/(2^{g(x)}y)$, giving the weight. This description also
works at $j=0$ with empty sums.

Put $E_i=U_{i+1}-CU_i=e_i(y,v)/y$. For fixed $v$ the numerator
is periodic modulo $3^{i+1}$ and has mean zero on those residues.
With $\operatorname{av}$ denoting their mean, for every $R>0$,
$$
       \operatorname{av}_y \sum_v |e_i(y,v)|
                      \ll_R (1+i)^{-R}.                         \tag{1}
$$
Indeed uniformizing just the last digit of $Y_{i+1}$ leaves
$Y_i\bmod 3^i$ and retains the total $H_{i+1}$. The extra gap
is independent of the first $i$. Thus the new density is precisely
the numerator of $CU_i$. Apply (E2) with length $i+1$,
zero extra digits and $i$ retained digits. At $i=0$ bound the
difference by the two masses.

## 2. Removing the factor on departure

Set $B_0=U_0$ and $B_j=[y>3^{j-1}]E_{j-1}$ for $j\ge1$. On
each interval $[X,2X)$ the sum of $|B_j|$ over sites and totals
is $O_R((1+j)^{-R})$. For $j\ge1$ this follows by covering by
periods in (1), since a nonempty contribution requires
$2X>3^{j-1}$. Also
$$
 \sup_{Y,H}
 \left|\sum_{y\le Y,v\le H} B_j(y,v)\right|
                \ll_R (1+j)^{-R}\qquad(j\ge1).                    \tag{2}
$$
The limit as $Y\to\infty$ exists. In fact partial sums of the
numerator through total $H$ are bounded by the absolute sum over
one period of odd sites. This is $O_R(3^j(1+j)^{-R})$, so apply
partial summation from the cutoff.

Define
$$
 \sigma_j=P B_j-B_{j+1}-[j=0]CU_0 .
$$
We claim
$$
 \sum_{j\ge0}\|\sigma_j\|_1 <\infty,\qquad
 (P-C)P^m U_0=B_{m+1}+\sum_{j=0}^m P^{m-j}\sigma_j .             \tag{3}
$$
The identity telescopes using commutation. The arrays are
locally finite since a fixed total bounds all the gaps.

First consider $(P-A)B_j$. The extra factor $1-b(x)\le1/(3x)$
and the shell bound give a summable norm by summing shells from
$3^{j-1}$ for $j\ge1$, and from 1 at $j=0$. With $A$ in place of
$P$, the remainder at $j=0$ is $[y=1]E_0$. At $j\ge1$ it is
$$
 A\left([x>3^{j-1},\ Sx\le3^j] E_{j-1}\right)
$$
by $AE_{j-1}=E_j$ and $Sx\le2x$. At gap $a$, these inputs lie
in one class of step $2^{a+1}$ with $x\le 2^a3^{j-1}$ and
$x\ge2^a/6$. Their residues modulo $3^j$ are distinct since
the step is a unit and the progression has fewer than $3^j$
terms. Thus (1) bounds the norm at this gap by
$O_R((1+j)^{-R}\min(1,3^j2^{-a}))$. Summing first over $a$
and then over $j$ proves (3).

## 3. Identifying the signed mass

Let $f$ be any indicator with $f(Sx)=f(x)$, and put
$$
 d_f=\sum_{j,x,v} f(x)\sigma_j(x,v),\qquad
 c=\tfrac12\ln(4/3).
$$
We show that its natural density among the odds is $d_f/c$.

Write a bar for summing over the total and put
$h_X(x)=[Sx\le X]-[x\le X]$. We first prove
$$
 \limsup_{X\to\infty}
 \left|\sum_x\frac{f(x)}x
   \left([S^{m+1}x\le X]-[S^m x\le X]\right)-d_f\right|
                         \ll_R(1+m)^{-R}.                       \tag{4}
$$
All sums on bounded site intervals at fixed depth $i$ are finite
in mass. For a word of total $t$, one has
$2^t/4^i\le x\le 2^t X/3^i$ if $S^i x\le X$. The reciprocal
sum in its class is $O_{i,X}(2^{-t})$, and the number of words
is at most polynomial in $t$ for fixed $i$.

Use the definition of $\sigma_j$ and sum for $0\le j\le J$
on the sites through $X$, testing against $f$. Since $C$ leaves
the site unchanged and $f(Sx)=f(x)$, this gives
$$
 \sum_{j\le J,\,y\le X}f(y)\bar\sigma_j(y)
 =\sum_{j\le J,x} f(x) h_X(x)\bar B_j(x)
          -\sum_{y\le X} f(y)\bar B_{J+1}(y).
$$
The last term vanishes for $3^J\ge X$. The sum with $h_X$ has a
tail after $j=m$ bounded by $O_R((1+m)^{-R})$ uniformly for
$X\ge1$. Indeed at gap $a$ the crossing sites lie between
$X$ and $(2^a X-1)/3$, in $O(1+a)$ dyadic shells. For
$a\le4j$ use the absolute shell bound for $B_j$. For $a>4j$
use $|\bar B_j(x)|\le 2\cdot3^j/x$ and the gap class of
step $2^{a+1}$ with $x\ge2^a/6$. Its reciprocal sum on these
shells is $O((1+a)2^{-a})$. Summing the two bounds, with a
larger exponent in the shell estimate, proves the tail bound.

Let $J\to\infty$ and then $X\to\infty$. For fixed $m$, on the
support of $h_X$ all the cutoffs in $B_1,\ldots,B_m$ are
inactive once $X$ is large, since $x>X/2$ there. Hence
$\sum_{j=0}^m\bar B_j(x)=\bar U_m(x)$ there by telescoping.
Replacing $U_m$ by $P^m U_0$ costs $o(1)$ on this boundary.
Indeed their difference has finite mass, by summing
$P^{m-1-i}(P-A)U_i$ over $0\le i<m$ and using
$\bar U_i(x)\le3^i/x$ and $1-b(x)\le1/(3x)$. Testing
$P^m U_0$ against $f h_X$ now gives (4).

Sum (4) for $0\le m<n$ with $R=2$. Put $r=4/3$. Replacing
the condition $S^n x\le X$ by $x\le r^n X$ costs in the limit
superior at most $\frac12\ln 2\,\mathbb E|H_n-2n|=O(\sqrt n)$.
Indeed on a fixed word of total $t$ the original cutoff on $x$
is $2^t3^{-n}X+O_{n,t}(1)$. The limiting absolute cost without
$f$ is $2^{-t-1}|t-2n|\ln 2$. A contributing $x$ exceeds
$X/2^n$ and is at least $2^t/4^n$, and the upper cutoff is at
most $\max(r^n,2^t3^{-n})X$. Summing in its class therefore
costs $O_n((1+t)2^{-t})$ uniformly for $X\ge1$. This justifies
summing the limits. The independent total has mean $2n$ and
variance $2n$. Hence
$$
 \limsup_{X\to\infty}
 \left|\sum_{X<x\le r^n X}\frac{f(x)}x-nd_f\right|\ll\sqrt n.     \tag{5}
$$

For $\lambda>1$ write $W(X)=\sum_{X<x\le\lambda X} f(x)/x$.
We first prove
$$
              W(X)-\sum_{a\ge1}2^{-a}W(3X/2^a)\to0 .            \tag{6}
$$
In (3), at total $v$ take the interval of sites
$(2^{-v}3^{m+1}X,2^{-v}3^{m+1}\lambda X]$ and test against $f$.
The signed measures on the right contribute $o(1)$ for fixed
$m$ as $X\to\infty$ by summability. The $B_{m+1}$ contribution
has limit superior in absolute value $O_{\lambda,R}((1+m)^{-R})$.
At fixed $v$ this follows from periodicity with bound
$\frac12\ln\lambda\,\operatorname{av}_y|e_m(y,v)|$ in the limit
and then (1). For domination the reciprocal sum on any interval
of ratio $\lambda$ is bounded, and
$\sum_v\max_y|e_m(y,v)|<\infty$ at fixed $m$.

On the left the term with $m+1$ actual steps contributes
$W(X)+o(1)$. For a fixed word the endpoints of the input interval
differ from $X,\lambda X$ by bounded amounts as $X$ grows.
For the term with $m$ actual steps and a last independent gap $a$,
the analogous endpoints are $3X/2^a,3\lambda X/2^a$ up to bounded
errors. The initial indicator $f(x)$ equals the final one.
To sum over words, for $i$ actual steps of total $t$ the input
lies between $(3/4)^i Z$ and $\lambda Z$, with $Z=X$ or
$3X/2^a$ respectively, by $3x\le3x+1\le4x$. Also
$x\ge2^t/4^i$. Its class thus costs $O_{i,\lambda}(2^{-t})$,
including for the comparison interval. Sum the independent gap
with its probability. This proves (6) on letting $m\to\infty$.

Iterating (6) a fixed $q$ times gives
$W(X)=\mathbb E W(3^q X/2^{H_q})+o(1)$ by bounded convergence.
Comparing at $X$ and $2X$ now costs $O_\lambda(q^{-1/2})+o(1)$,
since the sum of absolute first differences of the law of $H_q$
is twice its maximum by unimodality. The maximum is
$O(q^{-1/2})$ by the binomial formula and Stirling's formula.
Let $q$ grow. This proves $W(2X)-W(X)\to0$, and (6) then gives
the same conclusion for tripling. Thus $W(bX)-W(X)\to0$ for
each fixed $b>0$, by density of the multiplicative group generated
by 2 and 3. The limiting upper bound for differences at two
nearby scales $b,b'$ is $|\ln(b/b')|$ by the two end intervals.

Use $\lambda=r$ in (5). The sum is $nW(X)+o(1)$ for fixed $n$,
so $W(X)\to d_f$ by letting $n$ grow. Subdivision into $k$
intervals of ratio $r^{1/k}$ gives limiting mass $d_f/k$ on
each. Concatenation and monotonicity give the limit
$d_f\ln\lambda/\ln r$ for every $\lambda>1$. On
$\epsilon X<x\le X$ approximate $x/X$ by step functions of
$x/X$ against this harmonic measure. The resulting limit for
$X^{-1}\sum_{\epsilon X<x\le X}f(x)$ is
$(1-\epsilon)d_f/\ln r$. Sending $\epsilon$ to zero proves the
density assertion. In particular $d_1=c$.

## 4. Changing the cutoff

For $m\ge1$ and an integer $H$ write
$$
 Z_m(H)=\sum_{j=0}^m\sum_{x,v}
         \sigma_j(x,v)[G_{m-j}(x)+v\le H],
 \qquad F_m(H)=\Pr(H_m\le H).
$$
Sum (3) with total at most $H$ and site at most $X$, then let
$X\to\infty$. The result on the right is
$Z_m(H)+O_R((1+m)^{-R})$ by (2). To evaluate the left, put
$$
 J_m(H)=\lim_{X\to\infty}\sum_{x\le X}\frac1x
 \left([G_{m+1}(x)\le H]
    -\sum_{a\ge1}2^{-a}[G_m(x)\le H-a]\right).
$$
This uses an input cutoff. The expression in parentheses is
periodic of mean zero on the odds by the input classes. Thus
the limit exists.

Changing back to a site cutoff adds
$$
 K_m(H)=\frac12\sum_{a\ge1} 2^{-a}\ln(2^a/3)F_m(H-a)
        =cF_m(H)+O(m^{-1/2}).
$$
In fact, for $i$ actual steps of total $t$ the change from the
input cutoff $X$ to the cutoff $2^t3^{-i}X+O_{i,t}(1)$ gives
$2^{-t-1}\ln(2^t/3^i)$ in the limit on each gap word. Subtract
the contribution with $m$ actual steps and one independent gap
from that with $m+1$ actual steps. Only the last logarithm
remains and only finitely many words enter for fixed $m,H$.
The estimate uses $\sup_H\Pr(H_m=H)\ll m^{-1/2}$ as above,
so moving the argument by $a$ costs $O(a/\sqrt m)$ before
summing with the exponentially decreasing coefficients. We have
proved
$$
 J_m(H)+cF_m(H)=Z_m(H)+O(m^{-1/2}) .                            \tag{7}
$$

## 5. The last bit

Let $N_H$ count odd departures in the first $H$ shortcut steps.
For an odd start, $[G_j\le H]=[N_{H+1}\ge j+1]$ when $H\ge0$.
For $H\ge1$, take twice (7) minus (7) at $H-1$. In the input
sum the geometric coefficients cancel apart from the first.
What remains in the numerator is
$$
 \begin{aligned}
 &2[N_{H+1}\ge m+2]-[N_H\ge m+2]-[N_H\ge m+1]\\
 &\hspace{2em}=[N_H=m+1](2[T^H x\text{ odd}]-1).
 \end{aligned}
$$
The shift by $2^H$ preserves $N_H$ and flips the last sign.
There are $\binom{H-1}{m}$ contributing odd residues, using zero
for an empty row. On each residue, after the first block the
alternating tail is bounded by $2^{-H}$. Thus restricting to
$x<2^H$ costs $O(m^{-1/2})$, by the maximum binomial mass
when $H>m$. With $D(m,H)$ as on the card we have
$$
 D(m,H)+c F_m(H)=2Z_m(H)-Z_m(H-1)+O(m^{-1/2}),                    \tag{8}
$$
since $F_m(H)-F_m(H-1)=O(m^{-1/2})$.

Write $L=2m-H$, $\beta=\log_2(6/5)$ and $V_n=2n-G_n$.
For any fixed atom $(j,x,v)$ in (8), the test in $Z_m(H)$
is $V_{m-j}(x)\ge L+v-2j$. The threshold for $Z_m(H-1)$
is one higher. When $x$ reaches 1, $V_n(x)$ is eventually
constant since $g(1)=2$. For $x$ in the set $E$ missing 1,
each odd departure $u$ satisfies $3u+1\le(10/3)u$. Thus
$$
                 V_n(x)\ge \beta n+\log_2(S^nx/x).
$$
As $L\to+\infty$ with $\limsup L/m<\beta$, both tests tend
to $[x\in E]$. As $L\to-\infty$ both tend to 1. Dominated
convergence by (3) proves the two limits using $d_{[E]}=c\delta$
and $d_1=c$. For $m=5n-1,\ H=9n$ we have $L/m\to1/5<\beta$
and $F_m(H)\to0$ by the mean and variance of $H_m$.

Finally a positive integer missing 1 gives an odd $z$ prime to
three missing 1, by removing powers of two and taking one odd step.
By L13782 with no ternary digits prescribed, at least
$X/(2^{2^{256}}z)$ odd starts below $X$ visit $z$ for all
sufficiently large $X$. Every such start belongs to $E$, so
$\delta>0$. This proves the equivalence.

## 6. Separating escape and cycles

An unbounded orbit escapes to infinity since a repeated site
would make it eventually periodic. On such a ray the sum of
the reciprocals of its odd sites is finite. Indeed take
$k=\lfloor(\log_2 X)/3\rfloor$ for large $X$. Among odd
$u\le X$ those with $G_k(u)<7k/4$ number $O(Xe^{-c_0 k})$
for some $c_0>0$. This event is a union of classes modulo
$2^{\lceil 7k/4\rceil}\le X$. Its fraction on the odds in
a full period is the independent gap probability, exponentially
small by the exponential Markov inequality since the mean per
gap is 2. Covering by full periods costs at most a constant
factor. For the other sites $u\le X$ on the ray,
$$
                 S^k u\le X(10/3)^k 2^{-7k/4}.
$$
These images are distinct. Since $(10/3)^4<2^7$, at most
$O(X^{1-\epsilon})$ sites on the ray are at most $X$ for some
$\epsilon>0$. Sum over dyadic shells to get the assertion.

Writing $\theta=\log_2 3$, on an escaping ray this gives
$$
 (G_i(x)-i\theta)\ln 2
  =\ln(x/S^i x)+\sum_{j<i}\ln(1+1/(3S^j x))\longrightarrow-\infty .
$$
On a cycle of mean gap $s$, the same identity over one full
period gives $s>\theta$, because the logarithm of the endpoint
ratio is zero and each correction is positive. For a fixed
input entering this cycle, $G_i(x)=si+O_x(1)$.

Consequently for $H=\lfloor\theta m\rfloor$ both indicators in
(8) tend at each fixed atom to the indicator of escape. For
$H_\pm$ both include escape and also the indicated cycle basins,
since the shifts $\pm t_m$ decide equality at $s=\alpha$.
All the limiting indicators are invariant. Also $F_m(H)\to0$
in each of these cases by the mean and variance. Use (3),
dominated convergence and the density formula of Section 3
in (8). This proves the remaining limits.
