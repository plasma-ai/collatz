---
name: theory/models_computation/tao_power_rate/L14361_increments_of_the_reciprocal_square/_proof
desc: |
  Bound the variation of products at distinct parents before
  contracting cycles. The denominator jumps on multiples of
  the period. A second cut at the first tilted minimum controls
  the pointwise tail and compares the square with the overlap
  of two paths up to a convergent error.
tags: []
sources: []
created: 2026-12-23T00:43:53Z
updated: 2026-12-23T00:43:53Z
---

# theory/models_computation/tao_power_rate/L14361_increments_of_the_reciprocal_square/_proof

***

Use the [notation of the statement](_index.md). L13901 gives
a signed expansion of the arrival weights, and L13902 gives
$S_n/n\to Q$. For the pointwise tail and comparison with two
paths we use the law of L13778 and the strict arrival bounds
in the proof of L14006. No bound on the number of cycles
is assumed.

## 1. Variation of a single weight

Include $\mu_0(y)=1/y$. By L13901 (3) to (6) there are rows
$B_i$ and signed masses $\sigma_i(x)$ with
$$
 \mu_n(y)=\sum_{i=0}^n B_i(y)+
    \sum_{0\le i<n}\sum_{x\ge1}\sigma_i(x)
           \sum_{0\le j<n-i}[T^j x=y].
$$
Here $B_0(y)=1/y$. For $i\ge1$, $B_i(y)$ vanishes at
$y\le3^{i-1}$ and is $O(2^i/y)$ elsewhere. For every
$A>0$ its absolute sum on $[Y,2Y)$ is $O_A((1+i)^{-A})$
uniformly in $Y\ge1$. The $\sigma_i(x)$ sum absolutely and
their total on $C$ is $\alpha_C$. Put
$$
 U^*(y)=\sum_i |B_i(y)|,\quad w_x=\sum_i|\sigma_i(x)|,\quad
 W_C=\sum_{x\in C}w_x,\quad
 F(y)=\sum_{x:\,T^j x=y\text{ for some }j\ge0}w_x .
$$
We have $U^*(y)\ll y^{-1+\log_3 2}$ by the support bound.
Its sum is bounded on each dyadic interval, so $U^*$ is
square summable.

Write $\Pi$ for the set of periodic sites. Each of $\Pi$,
any segment of distinct successive sites and the set of
immediate parents of either has $O(Y^{1-\eta})$ members
in $[Y,2Y)$ for some fixed $\eta>0$, uniformly in the
segment. To see this put $b=\lfloor\log_2 Y\rfloor$, setting
aside the last $b$ sites of a finite segment. Each $b$-bit
word prescribes one residue modulo $2^b$, since two lifts
differing by $2^b$ have $b$th images differing by a power
of three and hence opposite next bits. The binomial tail
for more than $3b/5$ odd departures saves a power of $Y$.
All other images are at most
$$
                   2Y\,3^{3b/5}2^{-b}+(3/2)^b .
$$
Indeed the additive term is at most that for all odd steps.
These images are distinct, since $T$ permutes $\Pi$ and
the segment has no repetition. Both exponents are below
one. Each site has at most two immediate parents at
comparable heights, proving the assertion for them too.

On every such set $E$ we have $\sum_{y\in E}U^*(y)\ll1$
uniformly. In a dyadic interval use $O(2^i/Y)$ for
$i\le(\eta/2)\log_2 Y$, giving $O(Y^{-\eta/2})$ in all.
For later indices the interval bound with $A=4$ gives
$O((1+\log_2 Y)^{-3})$.

Use the norm $\|u\|=|u_0|+\sum_{n\ge0}|u_{n+1}-u_n|$,
ending at the last available index on a finite interval.
It bounds the supremum, and
$\|uv\|\le2\|u\|\|v\|$ by differencing the product.
Each source visits a nonperiodic $y$ at most once, so
its count as a function of $n$ is a single step or zero.
Hence
$$
                 \|\mu_\bullet(y)\|\le U^*(y)+F(y).            \tag{8}
$$
This also holds through $n<d$ at a site of a cycle $K$
of least period $d$. Write $C_K$ for its component and
$\alpha_K=\alpha_{C_K}$. For $n\ge1$, $k=\lceil n/d\rceil$
and $y\in K$,
$$
 \frac{\mu_n(y)}k\le U^*(y)+W_{C_K},\qquad
             \frac{\mu_n(y)}k\longrightarrow\alpha_K .         \tag{9}
$$
Each source contributes at most $k$ visits and every
fixed source in the basin contributes $k+O_{i,x,K}(1)$.
Divide first and use absolute summability.

## 2. Pairs of different parents

For any output define
$$
 h_n(y)=\sum_{\substack{Tu=Tv=y\\u\ne v}}\mu_n(u)\mu_n(v),
 \qquad H_n=\sum_{y\notin\Pi}h_n(y).
$$
At $y\in K$ let $a_n(y)$ be the weight at its periodic
parent and $b_n(y)$ the weight at the outside parent,
zero if absent. Put $B_{K,n}=\sum_{y\in K}b_n(y)$ and
$$
 J_n=H_n+\sum_K\left(B_{K,n}^2-\sum_{y\in K}b_n(y)^2\right).
                                                                  \tag{10}
$$
The last term at a cycle counts different outside parents
even if they lead to different cycle sites. On the ordinary
cycle the only outside parent is four.

We show that the variation norms of the terms in (10) sum.
For $H_n$ use (8) on both factors. Products of two $U^*$
terms sum by square summability, since each parent has one
image and at most one partner. For a mixed product fix a
source in $F$. Its opposite parents are among the parents
of a distinct segment, so their $U^*$ sum is bounded uniformly.
Sum against $w_x$. For two $F$ terms fix the two sources.
They can arrive through opposite parents at only one
nonperiodic join. After a common site the paths have the
same continuation, and a reversed order of two common
sites would make them periodic. This costs at most
$(\sum_x w_x)^2$ before the product norm factor.

Also $\sum_{y\in\Pi}\|b_\bullet(y)\|<\infty$. Use the
bound on $U^*$ over parents of $\Pi$ and the fact that
each source can enter a cycle from outside only once.
Thus the root terms in (10) have summable norms and $J_n$
has a finite limit. For fixed $K$ the sequence $B_{K,n}$
converges and equals the difference between total weights
on $K$ at $n+1$ and $n$. By (9) the latter totals divided
by their dates tend to $\alpha_K$. Averaging the differences
gives $B_{K,n}\to\alpha_K$.

## 3. The full return correction

Every fiber of $T^n$ has size at most $2^n$, whence
$\sum_y\mu_n(y)^2\le2^n\sum_x x^{-2}$. Group the squares
at time $n$ by their next output. At $y\notin\Pi$ the
difference is $h_n(y)$. At $y\in K$ write $d=d_K$ for
the period and $k=\lceil n/d\rceil$. Abbreviating the two
parent weights to $a,b$, the difference is
$$
 \frac{(a+b)^2}{k+[d\mid n]}-\frac{a^2}k-b^2
 =2\frac ak b-(1-1/k)b^2
                  -[d\mid n]\frac{(a+b)^2}{k(k+1)} .
$$
In particular the last numerator is the **new** square.
Set
$$
 \begin{aligned}
 A_{K,n}&=\sum_{y\in K}
       \left(2\frac{a_n(y)}k b_n(y)-(1-1/k)b_n(y)^2\right),\\
 R_{K,n}&=\frac1d\sum_{y\in K}\frac{\mu_{n+1}(y)^2}{k(k+1)} .
 \end{aligned}
$$
This gives the exact identity
$$
          \Delta_n=H_n+\sum_K A_{K,n}
                        -\sum_{K:\,d_K\mid n}d_K R_{K,n}.       \tag{11}
$$

By (9) and Section 2 the suprema of $|A_{K,n}|$ sum over
$K$ and $A_{K,n}\to2\alpha_K^2-\sum_{y\in K}b_\infty(y)^2$,
where $b_\infty(y)=\lim_n b_n(y)$. Also
$$
 R_{K,n}\to\alpha_K^2,\qquad
 \sup_{n\ge1}R_{K,n}\ll W_{C_K}^2+
                     \frac1{d_K}\sum_{y\in K}U^*(y)^2 .         \tag{12}
$$
Use (9) at $n+1$, whose return count is at most $k+1\le2k$.
The right side sums over cycles.

The first two terms in (11) therefore equal $J_n+P+o(1)$.
In the last term the cost of replacing $R_{K,n}$ by
$\alpha_K^2$ tends to zero in absolute Cesàro mean. Indeed
the replacement holds for any finite list, and for each
remaining cycle the mean of $d_K[d_K\mid n]$ through $N$
is at most one. Use (12) for the tail. The mean of the
penalty thus tends to $P$. As $(S_{N+1}-S_1)/N\to Q$ by
L13902 (2), the limit of $J_n$ is $Q$. This proves (1).

## 4. Detecting cycles at a finite date

First use the detection rule of (4) without the height
cutoff. Its difference from $J_n$ is the sum for $d_K>n+1$
of
$$
          2\sum_{y\in K}a_n(y)b_n(y)
           -\left(B_{K,n}^2-\sum_{y\in K}b_n(y)^2\right).
$$
For each $K$ extend this sequence by zero at detection.
Doing so at most doubles its norm, since the last absolute
value is bounded by the preceding norm. On the undetected
range (8) bounds the norm of each $a_n(y)$ uniformly.
The norms of the $b$ terms sum by Section 2. The difference
therefore has summable absolute changes and tends to
zero by domination over $K$.

For a cycle of length $d$ with $j$ odd departures, each
cycle site satisfies $(2^d-3^j)y=B$ with
$0<B\le3^d-2^d$. Indeed the word must have an odd departure
and the affine numerator of the additions is largest for
all odd steps. Thus every cycle detected by $n+1$ lies
below $4^{n+1}$. An omitted output $y>4^{n+1}$ requires
$x+1>(8/3)^{n+1}$ at the start, since $Tx+1\le(3/2)(x+1)$.
Its pair term is bounded by $\mu_{n+1}(y)^2$. Summing the
omitted terms costs at most
$$
     2^{n+1}\sum_{x+1>(8/3)^{n+1}}x^{-2}=O((3/4)^n).
$$
This is summable, so discarding them preserves the limit
and bounded variation. All retained weights are finite
inverse sums. This proves (4).

## 5. Frequencies and the extreme subsequences

Averaging $d[d\mid n]\exp(2\pi i nt)$ gives limit one
if $dt$ is integral and zero otherwise. The absolute
averages are bounded by one. Equation (1) now gives
(3) and the other two frequency claims. There is no
positive fixed point. To recover $P_d$ for fixed $d\ge2$,
start with the sum over all its multiples. By finite
inclusion and exclusion remove multiples of $dr$ for
all primes $r$ through a cutoff, using (3) at the
required product denominators. The remaining mass
decreases to $P_d$ as the cutoff tends to infinity.

The penalty in (11) is nonnegative. To attain the upper
limit, take $m$ a common multiple of any finite list of
cycle lengths. Along $n\equiv1\bmod m$ no listed period
contributes. For every $d$ coprime to $m$ the mean of
$d[d\mid n]$ on this progression through $N$ tends to
one. Other periods contribute zero. All these means
are at most $2m$ for large $N$ by counting over all
integers. For fixed $m$ use (12) to pass to the mean of
the penalty. It is at most the omitted sum of $\alpha_K^2$.
Exhaust the list to get $\limsup\Delta_n=Q+P$.

On simultaneous multiples of a finite list, (12) gives
$\liminf_n\Delta_n\le Q+P-\sum_K d_K\alpha_K^2$ on
exhausting the list. This proves the lower-limit claim
when the sum diverges. For the converse when it is finite
we need pointwise control.

## 6. The first tilted minimum through the date

Let $l_z$ be the last date through which
$2^{j/128}T^jz\ge z$ holds without interruption from zero.
Write $\mathcal D=\{z:l_z=\infty\}$. Off $\mathcal D$ one
has $l_z<128\log_2 z$, since a failure is impossible beyond
that threshold. Write $G_{z,h}$ for the sum of $z/x$ on
$T^h x=z$ with $T^i x>2^{(h-i)/128}z$ for all $0\le i<h$.
This includes $h=0$. The proof of L14006 (4), (6) with
both costs one gives bounded constants $\kappa_z$ with
$$
 \sum_{h\ge0}|G_{z,h}-\kappa_z|\ll1,\qquad
             \kappa_z/z=c\pi(z)\quad(z\in\mathcal D).           \tag{13}
$$
In particular $G_{z,h}$ is bounded uniformly in $z,h$ and
converges for each $z$. Cutting at the first minimum of
$2^{i/128}T^i x$ through date $n$ gives
$$
 \mu_n(y)=\sum_{z\ge1}\frac1z
     \sum_{\substack{0\le j\le\min(n,l_z)\\T^jz=y}} G_{z,n-j}.
                                                                  \tag{14}
$$
The strict inequalities before the minimum and the weak
ones after it specify the cut uniquely, even on ties.

For $E$ with $\#(E\cap[1,Y])\ll Y^{1-\eta}$ the proof
of L14006 (8) bounds the sum of $1/z$ over $z\ge M$
visiting $E$ by $l_z$ by $O(M^{-\rho})$ for some $\rho>0$.
Constants depend only on the sparsity bounds. The same
proof gives a power tail for $\sum_{z\in\mathcal D}1/z$.
Put
$$
        V(y)=\sum_{z\notin\mathcal D}\frac1z
                         \sum_{0\le j\le l_z}[T^jz=y].
$$
Then $\sum_{y\in E}V(y)\ll1$ since each contributing $z$
costs at most $(1+128\log_2 z)/z$ and dyadic summation
absorbs the logarithm. This holds for $E=\Pi$ and uniformly
for the distinct sites of any orbit, by Section 1.

At $y\in K$ restrict first to inputs prime to three and
write their row as $\mu_n^\circ$. All subsequent sites are
prime to three. By L13778 one has $\pi(z)\asymp1/z$ for
$z\in\mathcal D$ prime to three, and $\pi(C_K)=p_{C_K}$.
Indeed every $z\in\mathcal D$ is odd, since an initial
halving would violate the tilt. Each $z$ in (14) can visit
$y$ at most $1+\lfloor n/d_K\rfloor$ times. Thus the
$\mathcal D$ terms and the remaining terms give
$$
          \mu_n^\circ(y)\ll(1+\lfloor n/d_K\rfloor)p_{C_K}+V(y).
$$
All periodic sites are prime to three. An input divisible
by three has the form $2^h v$ with $v$ odd divisible by
three. Before reaching $y$ it must go through $Tv$, a
unit. The map $v\mapsto Tv$ on these inputs is injective
and $1/v\le2/(Tv)$. Hence
$$
 \mu_n(y)\le\mu_n^\circ(y)+2\sum_{h=0}^{n-1}2^{-h}
                        \mu_{n-h-1}^\circ(y)
       \ll (1+\lfloor n/d_K\rfloor)p_{C_K}+V(y).
$$
Applying this at $n+1$ in (11) yields
$$
          d_K\sup_{n\ge1} R_{K,n}
            \ll d_K p_{C_K}^2+\sum_{y\in K}V(y)^2 .
$$
The right side sums over $K$ when $\sum_d dP_d<\infty$.
By (12) we may then replace $R_{K,n}$ by $\alpha_K^2$
in (11) with pointwise error $o(1)$. This proves the
remaining lower bound in (2) and the pointwise assertion
in (1).

Since $P\le Q\le c^2$ and all component densities are
positive and sum to one, $Q=c^2$ forces a single component.
It contains the ordinary cycle, in which case $P=P_2=Q=c^2$.
Equations (1), (2) and (4) now give both convergence tests
and the two subsequence limits.

## 7. A convergent error in the comparison of two paths

We first show $\sum_y V(y)^2<\infty$. For origins in
$[2^b,2^{b+1})$ and fixed duration $j\le128(b+1)$,
take the corresponding vector in $V$. Its mass is at
most one. For $j<b/2$ its maximum is at most $2^{j-b}$
by the inverse count, so the squared norm is bounded by
the same quantity. If $j\ge b/2$ the tilt holds through
$s=\lfloor b/2\rfloor$. All inputs through that date exceed
16 for large $b$. Thus with $i$ odd departures through
the first $s$ steps,
$$
          (49/16)^i\ge 2^{127s/128},\qquad i\ge3s/5.
$$
The first inequality follows from $3+1/x\le49/16$ at
these inputs. For the second use $(49/16)^3<29$ and
$(32/29)^{10}>1+30/29>2$, which imply
$(49/16)^{3/5}<2^{127/128}$.
Parity lifting and a binomial tail give exponentially
small mass in $b$ and therefore exponentially small
norm. Summing the norms in both ranges proves the claim.

Define signed coefficients and vectors
$$
 \begin{aligned}
 d_{z,h}&=G_{z,h}/z-c\pi(z)[h\ge1] &&(z\in\mathcal D),\\
 U_n(y)&=c\sum_z\pi(z)m_n^z(y),\\
 A_n&=\sum_{z\in\mathcal D}\sum_{0\le h\le n}
                        d_{z,h}\delta_{T^{n-h}z}.
 \end{aligned}
$$
Here $\delta_u$ denotes a unit atom at $u$. By (13) and
the head tail, $\sum_{z,h}|d_{z,h}|\ll
\sum_{z\in\mathcal D}1/z<\infty$, including the adjustment
at $h=0$. The indicator $h\ge1$ makes $U_n$ count dates
strictly below $n$. Let $V_n$ be the part of (14) from
$z\notin\mathcal D$. Thus
$$
                 \mu_n=U_n+A_n+V_n,\qquad 0\le V_n\ll V .
$$
For fixed $y$, $V_n(y)$ converges by (13), the bound on
$G_{z,h}$ and domination by the sum defining $V(y)$.

Expand the square using weights $1/L_n(y)$. The contribution
of $U_n^2$ is $c^2\mathbb E K_n(Z,W)$. We check convergence
of each remaining part.

* For $V_n^2$ use square summability of $V$ and convergence
  of $1/L_n(y)$ at fixed $y$. In the product with $U_n$,
  $m_n^z(y)/L_n(y)\le1$ tends to the indicator that $z$
  visits $y$. The bound on the sum of $V$ over the distinct
  sites of any one orbit allows both summations.
* In $A_n V_n$, for fixed $z,h$ the value of $V_n/L_n$
  at $T^{n-h}z$ tends to zero. On a nonrepeating orbit this
  follows from square summability of $V$. On a cycle the
  denominator tends to infinity.
* For $A_n^2$, two fixed shifted trajectories that coincide
  at one common date remain together. Their weighted overlap
  therefore tends to zero on a common cyclic tail and one
  on a common escaping tail. It is zero if they never agree.
* In $A_n U_n$ evaluate $m_n^w/L_n$ at $T^{n-h}z$.
  Different components give zero and a common cyclic
  component gives limit one. On a common escaping component
  fix $T^a z=T^b w$. For large $n$ the only possible visit
  by $w$ is at $n-h-a+b$. It lies in $[0,n)$ eventually
  exactly when $b-a<h$.

In the last three products absolute summability of the
coefficients dominates the sums, as all the evaluated
factors are uniformly bounded. This gives a finite constant
$C_0$ in (5). Also $K_n(z,w)\le n$ by reading $m_n^z/L_n$
along the $n$ dates of $w$. It vanishes between different
components. Since $\Pr(Z,W\text{ meet})=\sum_C p_C^2=Q/c^2$,
this proves the upper estimate and the separation identity
on the card.

## 8. Meeting and diagonal deficits

On meeting pairs write the deficit as $n-K_n(z,w)$.
It equals $n$ if $\tau\ge n$. If $\tau<n$, choose a
witness with maximum date $\tau$. Reading $m_n^z/L_n$
along $w$ includes a common segment of length $n-\tau$,
also present in the diagonal reading along $z$. Each of
the other $\tau$ diagonal terms is at most one. Thus
$$
       n-K_n(z,w)\le \min(n,\tau)+n-K_n(z,z).                 \tag{15}
$$
The diagonal deficit vanishes unless $a=a(z)<n$ and
$d=d(z)<n$ both exist. On the cycle put $k=\lceil n/d\rceil$
and $m_y=m_n^z(y)$. Its exact contribution is
$$
             \sum_{y\in K}\frac{m_y}k(k-m_y)
                    \le dk-(n-a)\le a+d .
$$
This proves both bounds for $D_n$ in the first line of (6).

Conversely $2K_t(z,w)\le K_t(z,z)+K_t(w,w)$ by the
weighted square inequality. For $a,d\le n$ and $2n\le t<4n$
the cycle counts at date $t$ satisfy
$$
        m_t^z(y)\ge\lfloor(t-a)/d\rfloor\ge t/(4d),\qquad
        \lceil t/d\rceil\le 2t/d .
$$
The diagonal deficit is at least
$(a+d\lceil t/d\rceil-t)/8$. In the $2n$ dates there are
at least $n$ positions in full periods of the remainder
$d\lceil t/d\rceil-t$, with mean $(d-1)/2\ge d/4$ since
$d\ge2$. The time average of the deficit is therefore
at least $(a+d)/64$. Integrate the square inequality on
meeting pairs. By symmetry the diagonal for $z$ receives
weight $\pi(z)p_{C(z)}$. This proves the second line of (6).

## 9. Bounded error and the periodic term

By (5) bounded error is equivalent to bounded $D_n$.
Then (6) bounds $B(n)$, whose limit is the sum of the
weighted entry cost and $c^{-2}\sum_d dP_d$. For meeting
pairs on escaping paths $K_n(z,w)=(n-\tau)_+$. Indeed
from the first common site the paths share one tail,
with no repeated sites on either path. Their deficit
therefore bounds their truncated meeting time with
equality. On a common cyclic component with entry dates
$a,b$ and period $d$, one has $\tau\le\max(a,b)+d$.
Its integral on these pairs is bounded by twice the
limit of $B(n)$. Thus bounded $D_n$ also bounds $M(n)$.
The converse is immediate from (6).

For fixed heads on a common cyclic component let $s$
count their common nonperiodic sites. At large $n$ the
cycle counts are $(n-a)/d$ and $(n-b)/d$ up to errors
bounded by one and summing separately to zero over the
cycle. Therefore
$$
             K_n(z,w)=s+\frac{(n-a)(n-b)+O(d^2)}
                                      {d\lceil n/d\rceil}.
$$
Subtract $d\lceil n/d\rceil-n$ from the deficit to obtain
the limit $a+b-s$. By (15) and the diagonal bound, the
absolute value after subtraction is bounded by
$\tau+a+2d$. This is integrable under the bounded error
conditions. On escaping meeting pairs the deficit tends
to $\tau$ and is bounded by it. Dominated convergence,
using $c^2\Pr(Z,W\in C_K)=\alpha_K^2$, proves (7) with
a finite constant $C_1$.

## 10. Polynomial dates and decisions

Every positive $x\le Y$ reaches a supported head through
$2Y$ in $O(\log(2Y))$ steps. Strip initial halvings, take
one odd step to a unit $u\le2Y$, then take its first
global tilted minimum. Beyond $128\log_2 u$ the tilt
alone would exceed $u$. The minimum site is odd and a
unit, hence supported by L13778. For a finite list of
sites one can test support by the same deadline.

Suppose $S_n\ge nQ-O(n^{1-\delta})$ for $0<\delta\le1$.
Equations (5) and (6) give $D_n,B(n)\ll n^{1-\delta}$.
Two supported heads through $2Y$ meeting at $\tau\ge1$
contribute $\gg\tau/Y^2$ to $D_\tau$ by (6) and the atom
lower bound of L13778. A supported head there repeating
at $n=a+d$ contributes $\gg n/Y^2$ to $B(n)$ since its
component contains the head itself. Both dates are thus
$O(Y^{2/\delta})$. Passing to the supported heads changes
neither eventual meeting nor eventual repetition, and
adds only the initial logarithmic delay to the witnesses.

Conversely suppose all true witnesses through $Y$ have
deadlines $O(Y^A)$ with $A\ge1$. By Section 6 and L13778,
$\Pr(Z>Y)\ll Y^{-\rho}$ for some $0<\rho<1$. A true
meeting with $\tau>t$ requires one head larger than a
fixed positive multiple of $t^{1/A}$. The same holds for
a repeat with $a+d>t$. Both probabilities are
$O(t^{-\rho/A})$. Sum the tails through $2n$, since
$a,d\le n$ implies $a+d\le2n$, to get
$M(n)+B(n)\ll n^{1-\rho/A}$. Equations (5) and (6)
give the desired power estimate.

Replacing $Q$ by $c^2$ in the lower bound forces $Q=c^2$
by (5). Under full convergence, pair each head with the
fixed head one, of positive mass. The meeting cost at
$\tau$ is then $\gg\tau/Y$, giving entry by
$O(Y^{1/\delta})$. Under full convergence bounded error
is equivalent to finite mean entry time by Section 9.
This implies $a(z)=o(z)$ along supported heads, by
$\pi(z)\gg1/z$. The initial logarithmic delay and the
bound $z\le2x$ transfer $o(x)$ to all starts, since
bounded heads have bounded delays.

Finally (2) gives
$$
 \frac{Q+P}{c^2}=\Pr(Z,W\text{ meet})
           +\Pr(Z,W\text{ meet and both repeat}).
$$
Both events admit increasing finite tests by following
finite lists of heads for increasing numbers of steps.
L13778 gives rational approximations to $\pi$ in total
variation, so finite tests and increasing lower bounds
on individual atom weights give increasing rational lower
approximations to $Q+P$. For decisions through $Y$ include
all supported heads through $2Y$. Compute a positive rational
lower bound within a factor two of the least mass on this
list. Every missing true meeting would increase the first
term by at least its square, and a missing true repetition
would increase the second term by at least that much on
the diagonal. Multiply by $c^2$, using a fixed positive
rational lower bound for it. The resulting threshold is
$\gg Y^{-2}$. A rational upper estimate within
$\kappa/Y^2$ for a sufficiently small absolute $\kappa$
therefore allows the tests to stop when the remaining gap
is smaller than this threshold. Transfer the answers to
the original starts using their computed heads. In the
opposite direction the two oracles evaluate both events
on finite lists and the computable law controls the tails.
This proves the decision statements.
