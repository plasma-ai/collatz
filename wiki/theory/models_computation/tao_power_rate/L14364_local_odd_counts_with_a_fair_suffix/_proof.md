---
name: theory/models_computation/tao_power_rate/L14364_local_odd_counts_with_a_fair_suffix/_proof
desc: |
  Keep the first-visit correction when deleting complete laps.
  A stopped fair walk bounds the error from long periods.
  The derivative of the remaining profile detects oscillation.
tags: []
sources: []
created: 2026-12-23T00:46:59Z
updated: 2026-12-23T00:46:59Z
---

# theory/models_computation/tao_power_rate/L14364_local_odd_counts_with_a_fair_suffix/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L14364_local_odd_counts_with_a_fair_suffix/_index|L14364]].
All logarithms written $\ln$ are natural. Constants may depend on
a fixed compact interval $0<v_0\le v\le v_1$.

## The correction and the series

Write
$$
 E_m(x)=\ln\frac{2^m T^m x}{3^{J_m(x)}x}
       =\sum_{\substack{0\le i<m\\ T^i x\text{ odd}}}
           \ln\left(1+\frac{1}{3T^i x}\right).
$$
By L13889 the sum is less than $B=\ln(29/20)$ on a segment
with distinct departures greater than one. A departure from one
adds $\ln(4/3)$, so distinct departures suffice for an absolute
bound. For a first visit to a periodic $y$ one has $0\le e_y\le B$.
Indeed the only way to depart from one before a first visit is to
start at one and go to two. For the ordinary lap $\Lambda=\ln(4/3)$.
For every other lap L13889 gives $0<\Lambda<B$, where we suppress
the subscript $C$.

L14060, in the proof under **The mark on a first visit** and
**Lap phase**, gives the atomless measure $\nu_y$ of mass
$\delta_C>0$ and a null set supporting its projection modulo
$\Lambda$. By the component law in L13790 the densities sum to
at most one and their sum gives the density of eventual periodicity.

Put $D(w)=\exp(w)\mathbf1_{\{w\le0\}}$. The sum of its translates
by $l\Lambda$, $l\in\mathbb Z$, is bounded by
$(1-e^{-\Lambda})^{-1}\ll1/\Lambda$. Each cycle in $F_v$ therefore
contributes at most
$$
 O\left(P\delta_C\phi(v/a_C)/\Lambda\right)
     =O\left(\delta_C\phi(v/a_C)/a_C\right).                    \tag{5}
$$
This is summable uniformly in $t,v$, since $v\ge v_0>0$.
Integration against an atomless measure makes each periodic
summand continuous by dominated convergence. Finite truncation
now gives uniform continuity in $v$, uniformly over all phases,
and continuity in $t$. The ordinary cycle alone gives a strictly
positive contribution.

## A given terminal site

For $J_k(X)=h$ put
$$
 t=(k-b)\ln2-h\ln3
   =\tfrac12 v\sqrt k\ln3+\{\gamma k\}\ln2 .
$$
The inequalities $X\le2^b$ and $T^k X\ge1$ imply $E_k(X)\ge t$.
Thus there must be a repeated site for all large $k$. The terminal
site lies on a cycle.

Fix a terminal $y\in C$. If its first visit precedes the terminal
date by $l$ laps, $l\ge0$, then the first-visit counters and the
size of the start are
$$
 N=k-lP,\quad q=h-lK,\qquad
 \ln(X/2^b)=t+\ln y-e_y(X)-l\Lambda=w_l.
$$
Conversely these counters at first visit force the required terminal
and count. The events for different $l$ are disjoint. The bound on
$e_y$ rules out $l<t/\Lambda-O_y(1)$. For
$l>t/\Lambda+A_y\ln k$ take $A_y$ large enough that every start
is at most $2^b k^{-2}$. All these starts together contribute
$o(1)$ after multiplying the probability by $\sqrt k$.

For the retained $l$ we have, uniformly,
$$
 \begin{aligned}
 N-\theta q&=k-\theta h-l\Lambda/\ln2=\gamma k+O_y(\ln k),\\
 \frac{2q-N}{\sqrt k}
   &=-v+\frac{l(P-2K)}{\sqrt k}
     =-v+\frac{v(P-2K)\ln3}{2\Lambda}+o(1)
     =-v/a_C+o(1).
 \end{aligned}                                                \tag{6}
$$
We need the joint local estimate at these counters even when
$l$ has order $\sqrt k$.

Consider all positive starts $x$ with first visit to $y$ at
$(N,q)$, without a size restriction. Give mass $\sqrt k/x$ to
$e_y(x)$ and call the measure $\rho_{k,h,l}$. Uniformly over the
retained counters and all intervals $I$ we claim
$$
 \rho_{k,h,l}(I)=2c\phi(v/a_C)\nu_y(I)+o(1).                   \tag{7}
$$
Fix $M\ge y$ and split at the first entry into $[1,M]$. For an
entry site $u$ visiting $y$, let $n_u,j_u$ be the time and odd
count to its first visit there. The counters required for entry
are $m=N-n_u$, $i=q-j_u$. Let $F_u(m,i)$ sum $1/x$ over all
starts with these first-entry data, and $d_{M,u}$ be the limiting
mass entering at $u$. For the finite target set L13807 (2) gives,
with $\beta=\log_2 u+m-\theta i$,
$$
 \sqrt{\beta/\gamma}\, F_u(m,i)
   =2c d_{M,u}
       \phi\left(\frac{2i-m-2\log_2 u/\theta}
                        {\sqrt{\beta/\gamma}}\right)+o(1).
$$
Here $\beta=\gamma k+O_{M,y}(\ln k)$ and the argument is
$-v/a_C+o(1)$ by (6). At fixed $M$ the errors are uniform over
the retained counters. Thus replacing each mark by $e_y(u)$
gives the asserted approximation on bounded tests with $\nu_y$
replaced by $\sum_{u\le M,\ u\to y}d_{M,u}\delta_{e_y(u)}$,
where $u\to y$ denotes an eventual visit.

These truncated measures have mass $\delta_C$ and converge
weakly to $\nu_y$. By L14060 proof (3) each mark changes by
$O(M^{-\eta})$ for some $\eta>0$. The total masses of the
$\rho_{k,h,l}$ are bounded by the calculation with test one.
Take $k\to\infty$ and then $M\to\infty$ on Lipschitz tests.
For a finite grid on $[0,B]$ approximate the half-line indicators
at its endpoints from above and below by Lipschitz functions.
Atomlessness allows arbitrarily small $\nu_y$-mass in each
grid cell and near each endpoint. Monotonicity between endpoints
then gives (7), including either choice of open or closed ends.

Multiplying each atom by $D(w_l)$ now gives precisely its
contribution to the scaled probability. On $0\le e\le B$ the sum
over $l$ of the supremum norms plus the total variations of
$e\mapsto D(t+\ln y-e-l\Lambda)$ is $O_y(1)$. Indeed below
$(t+\ln y-B)/\Lambda$ these functions vanish, only a bounded
number can have a jump, and above $(t+\ln y)/\Lambda$ the norms
decrease geometrically. The interval bound (7), integrated against
these functions of bounded variation, thus costs $o(1)$ in total.
The same geometric bound restores the omitted large $l$ in the
limiting sum at cost $o(1)$, and negative $l$ vanish for large $k$.
This proves the term for $y$ in (1).

## Uniform control over long periods

We next bound the probability itself for arbitrarily long cycles.
In L13790 proof (3) choose $R=k^{1/8}$ and an error exponent
greater than four. Write $H'_m$ for the number of ones in $m$
independent fair bits and
$$
 V_m=b-m+\theta H'_m,\qquad
 \tau=\min\{m:V_m\le R\}.
$$
We have $R-1<V_\tau\le R$. Given the fair path, $Y$ is uniform
through $2^{V_\tau}$. Outside an event of probability $o(k^{-1/2})$,
$J_m(X)$ differs from
$H'_{m\wedge\tau}+J_{(m-\tau)_+}(Y)$ by at most
$C_0(1+V_{m\wedge\tau})^{1/4}$. From time
$\tau+C_0R^{1/8}$ onward the counts agree exactly and the states
are $T^{m-\tau}Y$.

On this event of agreement, if $J_k(X)=h$ and $\tau\ge k$, then
$V_k=-t/\ln2+O(k^{1/4})<0$, impossible. If
$0<k-\tau\le C_0R^{1/8}$, the count bound at the stop and the
number of steps left give
$V_\tau=-t/\ln2+O(R^{1/4}+R^{1/8})<0$ as well. Thus for
$i=k-\tau$ we have
$$
 i-\theta J_i(Y)=V_\tau+t/\ln2,\qquad T^i Y=T^k X.             \tag{8}
$$
Since $\log_2 Y\le V_\tau$, the correction $E_i(Y)/\ln2$ is
at least $t/\ln2$. The restart path has repeated and its cycle
is the same $C$ as for $X$. Removing complete laps leaves a
segment with distinct departures. Thus the correction in bits
is at most $O(1)+i\Lambda/(P\ln2)=O(1)+i\gamma a_C$. In particular
$i\gg\sqrt k/a_C$.

Fix an integer $Y$ and its cycle. After entry, in each residue
class of $i$ modulo $P$, the left side of (8) increases by
$\Lambda/\ln2$ per lap. The right side lies in a fixed interval
of length one. Hence there are at most
$O(P(1+1/\Lambda))=O(1/a_C)$ candidate dates for this $Y$.

For any candidate the necessary stop time $k-i$ is at least
$b-R\gg k$. Without conditioning on stopping, the fair height
there has mean $\gamma i+O(1)$ and a unit band contains at most
two atoms. Since $R=o(\sqrt k)$ and $i\gg\sqrt k$, the binomial
point bound gives
$$
 \Pr(R-1<V_{k-i}\le R)
       \ll k^{-1/2}\exp(-c_1 i^2/k)
$$
with $c_1>0$. Here and below the point bound follows from Stirling's
formula in the middle half of the binomial range and the exponential
tail estimate outside it, decreasing $c_1$ if necessary.
The conditional probability of this particular $Y$ given the
fair path is $O(2^{-R})$. Sum first over its candidate dates and
then over the at most $2^R$ restart integers. For some $c_2>0$ the
scaled probability from periods $P>P_0$ is bounded by
$$
 O\left(\sup_{C:\,P>P_0} a_C^{-1}e^{-c_2/a_C^2}\right)+o(1).
$$
Take the supremum as zero for an empty family. Since
$a_C\le B/(cP)$ the bound vanishes as $P_0\to\infty$ after
$k\to\infty$. There are finitely many cycles with $P\le P_0$,
as each lap word has at most one affine fixed point. Together
with (5) and the fixed-site calculation this proves (1).

## A diverging suffix

Stirling's formula gives $2^{-n}\binom nj\sim 2\phi(z)/\sqrt k$.
For $s>0$ the contribution from $|U_s-s/2|>z\sqrt k/4$ to the
numerator times $\sqrt k$ is
$O_z(\sqrt{k/s}\exp(-c_z k/s))=o(1)$ for some $c_z>0$.
Indeed one can bound the eligible binomial atoms by their maximum
and sum the probabilities for $J_k$ to at most one. For $s=0$
this contribution is empty. In the remaining range
$$
 \frac{k-2(j-U_s)}{\sqrt k}
     =z+\frac{2(U_s-s/2)}{\sqrt k}+O(k^{-1/2})
$$
stays in a compact subinterval of $(0,\infty)$ and tends to $z$
in probability since $s=o(k)$. The uniform bounds and continuity
in (5), together with (1), give
$$
 R_{k,s}(z)=
 \frac{\mathbb E F_z((k-b)\ln2-j\ln3+U_s\ln3)}{2\phi(z)}
       +o(1).                                                  \tag{9}
$$

For one cycle the step $\ln3/\Lambda$ is irrational by unique
factorization. Every nonconstant Fourier mode of index $m$ on
its circle acquires the factor
$$
       \left(\frac{1+\exp(2\pi i m\ln3/\Lambda)}2\right)^s
          \longrightarrow0 .
$$
Uniform trigonometric approximation gives convergence to the
mean for its continuous profile, uniformly in the initial phase.
The period mean of the sum of translates of $D$ is
$\Lambda^{-1}\int_{\mathbb R}D(w)\,dw=1/\Lambda$. The mean for
the cycle is therefore $2c\phi(z/a_C)P\delta_C/\Lambda$.
Summing by (5) and using (9) proves (2).

## A fixed suffix

Fix $s\ge0$. Put $G(t)=\mathbb E F_z(t+U_s\ln3)$. Its distributional
derivative has the form
$$
                   G'(t)=G(t)\,dt-\sigma .
$$
Indeed $D'=D\,dt-\delta_0$. For each site the resulting positive
measure in $\sigma$ is a weighted sum of translates of $\nu_y$ by
$l\Lambda-\ln y-U_s\ln3$. The projection of $\nu_y$ modulo
$\Lambda$ has null support, so these measures are singular. Each
unit interval meets at most $1+1/\Lambda$ translates for a given
mark and a given value of $U_s$. Bound (5) thus also controls their
total mass there up to an absolute factor. The derivative identity
follows by summation on compact intervals, and $\sigma$ is singular
since a countable union of null sets is null. The positive continuous
$G$ cannot be constant on an open interval, since that would force
$\sigma=G(t)\,dt$ there.

For even $k$, put $r=k/2-j=\lceil(z\sqrt k-s)/2\rceil$. Then
$$
            (k-b)\ln2-j\ln3=r\ln3+\{\gamma k\}\ln2 .
$$
Each large integer $r$ occurs on a block of consecutive even $k$
whose length tends to infinity, by squaring the endpoints of
$2r-2+s<z\sqrt k\le2r+s$. For any finite set of cycles the
multiples of $\ln3$ return arbitrarily close to zero simultaneously
modulo their periods $\Lambda$. This follows by partitioning the
product of their circles into small boxes and taking differences
of indices in a box visited infinitely often. By increasing the
finite set and decreasing the box sizes choose $r\to\infty$ with
this return property on each fixed cycle. Within the blocks the
fractions $\{\gamma k\}$ have irrational step $2\gamma$ modulo one.
An arbitrarily long block approximates every fraction, since a
finite initial segment of an irrational rotation is an arbitrarily
fine net once long enough, as is each translate. One can approach
zero or one from within $[0,1]$. By (5) and (9) this realizes all
values in (3). Continuity and nonconstancy give a nondegenerate
interval.

## Densities

For the ordinary cycle $a_C=1$. On any other cycle each odd
departure is at least three, so $2^P\le(10/3)^K$ and
$K/P\ge1/\log_2(10/3)>4/7$, using $(10/3)^4<2^7$.
Since $\theta>14/9$ by $3^9>2^{14}$, this gives
$a_C=(1-\theta K/P)/\gamma<1/2$. For $z\ge1$ the function
$a^{-1}\exp(-z^2(a^{-2}-1)/2)$ is increasing on $0<a\le1$.
At $z=2$ its value at $1/2$ is $2e^{-6}$. This proves the bounds
in the card and gives the limit at infinity by dominated convergence.
The integral follows by nonnegative summation and the substitution
$u=z/a_C$ in each normal integral. If the stated limsup is at least
one then $\delta=1$. The cumulative criterion of L13790 now gives
full convergence, since only the ordinary cycle contributes to
its negative cumulative law.

## Rational values

For a word of length $n$ with $i$ odd choices at positions
$0\le d_1<\cdots<d_i<n$ the affine formula is
$$
                2^nY=3^i A+\sum_{r=1}^i2^{d_r}3^{i-r}.
$$
Suppose $l$ of the choices are in the first $k$ positions.
Their additive contribution relative to $3^i A$ is at most
$$
 \sum_{r=1}^l\frac{2^{k-l+r-1}}{3^r A}
   =\frac{2^k}{A}(2^{-l}-3^{-l})\le\frac16 ,
$$
by placing them last in that prefix. The additive part from
the final $s$ steps in $Y$ is at most $(3/2)^s-1$ by taking
all odd branches from zero. This is $o(H)$ since
$\log_2 H=\theta k/2+o(k)$. Thus $i<j$ gives $Y< H$,
$i>j$ gives $Y\ge3H$, and $i=j$ gives $H\le Y<2H$ for
large $k$.

At count $j$ two distinct words have distinct numerators. At
their first differing position the difference of the additive
sums has exactly that binary valuation. The specified congruence
says the numerator using $u$ as start is divisible by $2^k$.
The first $k$ choices must then be the ordinary parity choices
of $u$. At the first wrong choice the new single-step numerator
is odd and all subsequent numerators with denominators cleared
from that step stay odd. Conversely an integral prefix of length
$k$ ensures the congruence for every suffix. Distinct eligible
$u$ have distinct prefixes since $3^j$ is odd and $2^b\le2^k$.
Consequently
$$
 Q=\sum_{1\le u\le2^b}\binom{s}{j-J_k(u)}
   =2^{b+s}\Pr(J_k(X)+U_s=j)
$$
with out-of-range binomial coefficients zero. This proves (4).
