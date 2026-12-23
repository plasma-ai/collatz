---
name: theory/models_computation/tao_power_rate/L14207_balanced_counts_summed_over_terminal_sites/_proof
desc: |
  Split at the first visit to a fixed terminal site to
  evaluate its contribution. Append laps to strict arrivals
  at parents outside each cycle for a uniform lower bound.
  For the upper bound sum over the first tilted minima.
tags: []
sources: []
created: 2026-12-22T23:07:29Z
updated: 2026-12-22T23:08:00Z
---

# theory/models_computation/tao_power_rate/L14207_balanced_counts_summed_over_terminal_sites/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14207_balanced_counts_summed_over_terminal_sites/_index|L14207]].
The product bound forces periodic terminals. We use the
first-visit estimates at each fixed site for the limit and
strict arrivals for both uniform bounds. All named paper
estimates below are from
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`.
Write $\theta=\log_2 3$ and suppress the subscript $C$ in
$P,K,Y,\eta$ when discussing one cycle.

## 1. Which terminals occur

For a path from $x$ to $y=T^t x$ with $j=J_t(x)$ put
$$
 D(x,t)=\frac{3^j x}{2^t y}
   =\prod_{\substack{0\le i<t\\T^i x\ \mathrm{odd}}}
         \left(1+\frac1{3T^i x}\right)^{-1}.
$$
The equality follows by multiplying step ratios. At a first
visit to $y$ all sites up to and including $y$ are distinct.
A repetition would give an earlier visit. By
[[theory/g0_cycles/L13889_distinct_odd_product/_index|the product estimate of L13889]],
$20/29<D(x,t)\le1$ when all odd departures are distinct
and above one. At a first visit the only way to have departed
from one is $x=1$, $t=1$, $y=2$, since the only predecessor
of $1$ is $2$. There $D=3/4$. Thus every first visit has
$$
                         1/2<D(x,t)\le1.                       \tag{3}
$$

A repeated site forces all later sites to be periodic.
If $y=T^{2N}x$ were nonperiodic for a start in either sum,
then (3) would give $x/(Ry)>1/2$, whereas $x/R\le e^{-a}$.
At $b=1/2$ avoiding $C_0$ would also give
$$
 1\le y\le x\frac{(10/3)^N}{4^N}
     \le \big(\sqrt{4/3}\cdot5/6\big)^N<1
$$
since each odd departure is at least three. So only $C_0$
occurs at this scale.

Every cycle has an odd site, since successive halvings decrease
the input. All cycle sites are prime to three, as the image
of any odd site is prime to three and halving preserves that
property. Every site on the cycle is at most $2Y$, by looking
back to the latest odd departure. By
[[theory/g0_cycles/L3_cycle_product_identity/_index|L3, product identity (i)]],
$$
 \eta=\sum_{\substack{u\in C\\u\ \mathrm{odd}}}
             \ln\left(1+\frac1{3u}\right)>0 .
$$
On an extra cycle $\eta<\ln(29/20)$ by L13889 applied to
one least lap, excluding its endpoint. The same upper bound
holds on $C_0$, where $\eta=\ln(4/3)$. The set of visitors
to any $y\in C$ is precisely the full basin of $C$, whose
density $d_C$ therefore exists by
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]].

## 2. One fixed cycle

Fix $y\in C$. Take $b=1$, or $b=1/2$ when $C=C_0$.
Let $t_y(x)$ be the first visit time, including time zero,
and infinity on a miss. For $T^{2N}x=y$ there are exactly
$\ell$ complete laps after the first visit for some integer
$\ell\ge0$. The balanced count then requires
$$
 t=t_y(x)=2N-\ell P,\qquad j=J_t(x)=N-\ell K,\qquad
 x=RyD(x,t)e^{-\ell\eta}.                                      \tag{4}
$$
Conversely each first visit with these indices gives the
required terminal and count after $\ell$ further laps.

Put $B=(1-b)\ln R+\ln y$. By (3) and (4) the entire row
of starts with this $t,j$ lies in $I_b$ if
$$
                 B+a\le\ell\eta\le B+2a-\ln2 .                 \tag{5}
$$
The strict lower inequality in (3) handles the open left
endpoint of $I_b$. A row can intersect $I_b$ only when
$B+a-\ln2<\ell\eta<B+2a$. Thus there are $a/\eta+O_C(1)$
whole rows from (5) and at most $O_C(1)$ further boundary
rows. All these indices are valid for sufficiently large $N$.
Indeed $\ell=O_C(a)$ at $b=1$, while $\ell=N/2+O(a)$ at
$b=1/2$ with $(P,K)=(2,1)$. In both cases
$$
        t\sim2bN,\qquad 2j-t=\ell(P-2K)=o(\sqrt N).
$$

Write $F_y(t,j)$ for the reciprocal sum over the whole
first-visit row, before imposing $I_b$. By
`first_arrivals_uniform_row` with the constant test one,
for fixed $y$ and any fixed $\delta>0$, uniformly for
$0\le j\le t$ with $t-\theta j\ge\delta t$ as $t\to\infty$,
$$
 \sqrt t\,F_y(t,j)=
     2c\,\varphi\left(\frac{2j-t}{\sqrt t}\right)d_C+o_y(1).
$$
Here $\varphi$ is the standard normal density. The measure
in that estimate has mass $d_C$ by `first_visit_series`,
the correction law in
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]].
Our rows have $(t-\theta j)/t\to1-\theta/2>0$. Consequently
$$
                \sqrt{\pi bN}\,F_y(t,j)=c d_C+o_y(1)
$$
uniformly over them. The boundary rows cost $O_C(1/a)$ in
$A_b$ by positivity. Summing the whole rows, then the $P$
possible terminal sites, gives a contribution tending to
$cP d_C/\eta$ from this cycle. Each start has only one
terminal site and one first visit to it.

In particular $2c/\ln(4/3)=1$, so $C_0$ contributes $d_{C_0}$
in the limit at each scale. This proves the asserted limit for
$A_{1/2}$ and the equality in (2) for a finite cycle list.

## 3. Counting starts for all cycles up to the cutoff

On an extra cycle the product identity gives
$$
 \frac{K}{4Y}\le\eta\le\frac13
       \sum_{\substack{u\in C\\u\ \mathrm{odd}}}\frac1u,
 \qquad P<2K,\qquad P/\eta\le8Y.                               \tag{6}
$$
Indeed $\ln(1+1/(3u))\ge1/(3u+1)$, and each $3+1/u<4$.

We give the parent construction also used in
[[theory/models_computation/tao_power_rate/L13791_critical_gap_intervals/_proof|L13791, Section 4]].
For each odd $u\in C$ choose an odd $v_u$ outside $C$, prime
to three, with
$$
      v_u=(2^g u-1)/3,\qquad 1\le g\le6 .
$$
Of the six exponents, three give integers. Exactly one of
those integers is divisible by three since four has order
three modulo nine. All are positive and odd with next odd
site $u$. At most one is on $C$, the previous odd site
there. The sets of starts visiting the chosen $v_u$ are
disjoint, since the next odd site after each is on $C$.
In particular, by (6) and L14132,
$$
 \sum_u\frac1{v_u}\ge\frac3{64}\sum_u\frac1u
      \ge\frac9{64}\eta,\qquad
 d_C\ge c_{32}\sum_u\frac1{v_u}
      \ge\frac{9c_{32}}{64}\eta .                              \tag{7}
$$
Both sums range over the odd sites. This proves the inequality
in (2) term by term.

Now take all extra cycles with $Y\le a$. Fix any site $y\in C$
and odd $u\in C$. Let $d<P$ be the distance from $u$ to $y$
around $C$ and $k=J_d(u)$. Follow a prefix ending at $v_u$
by its $g$ steps to $u$, the $d$ steps to $y$, then $\ell$
laps. Choose
$$
              a+\ln y<\ell\eta\le2a+\ln y-\ln2 .
$$
The number of integers $\ell$ is $\gg a/\eta$ uniformly
since $\eta<\ln(29/20)$. By $y\le2Y\le2a$ and (6),
$$
                       \ell P\le24aY\le24\sqrt N
$$
for all large $N$. The required prefix length and odd count are
$$
                  H=2N-g-d-\ell P,\qquad j=N-1-k-\ell K .
$$
Here $d<P<2K\le2a$, $j\sim N$ uniformly and
$|H-2j|\le4+d+\ell P\le100\sqrt j$ eventually.

By [[theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_index|L14147]]
there are $\gg2^H/(3^j\sqrt N)$ distinct starts for a strict
arrival at $v_u$, meaning $T^H x=v_u$ and
$T^i x>2^{(H-i)/16}v_u$ for $i<H$, with $J_H(x)=j$.
Each $x\le2^H v_u/3^j$ by the product formula. Their
reciprocal sum is therefore $\gg1/(v_u\sqrt N)$.

The prefix first visits $v_u$ and cannot already have entered
a cycle. In the appended segment before the $\ell$ laps,
the odd departures are $v_u$ and those in a proper arc of
$C$. All odd departures through time $H+g+d-1$ are thus
distinct and above one. An even site of $C$ may have occurred
on the way to $u$, even $y$ itself. L13889 still gives
$D(x,H+g+d)>1/2$. The identity
$$
             x=Ry D(x,H+g+d)e^{-\ell\eta}
$$
places $x$ in $I_1$ by the same inequalities as (5), without
requiring this occurrence of $y$ to be its first.

There is no duplication. From $x$ the terminal site determines
$y$ and $C$. The last odd departure outside $C$ identifies
$v_u$ and its next odd site $u$. Its date is $H$, which
determines $\ell$. Summing the lower bounds over $\ell,u,y$
for one cycle gives reciprocal mass
$$
          \gg \frac{Pa}{\eta\sqrt N}\sum_u\frac1{v_u}
          \gg \frac{Pa}{\sqrt N}
$$
by (7). Summing over the cycles and normalizing proves the
first bound in (1).

If there are infinitely many cycles, the sum of periods up
to $Y\le a$ tends to infinity. Hence $A_1\to+\infty$, while
$A_{1/2}\to d_{C_0}$ by Section 2. The right side of (2)
also diverges by (7). This proves the extended limit without
summing the fixed-site errors over infinitely many cycles.
The subsequence criterion follows.

## 4. A uniform upper bound for strict arrivals

For each positive $z$ let $D_t(j;z)$ denote $3^j2^{-t}$
times the number of strict arrivals at $z$ of length $t$
and odd count $j$, using the same strict inequalities as
in Section 3. Include the empty path and use zero outside
$0\le j\le t$. The reciprocal weight of this row is at most
$2D_t(j;z)/z$ by (3).

Write $p_l(i)=2^{-l}\binom li$ on $0\le i\le l$ and zero
elsewhere. With convolution in the count variable put
$E_l=D_l-p_1*D_{l-1}$, taking $D_{-1}=0$ and suppressing $z$.
The constant test one in `strict_bands_variation`, with
tilt $1/16$, gives uniformly in $z$, for every $B>0$,
$$
                 \sum_i|E_l(i)|\ll_B(l+1)^{-B}.
$$
Iteration gives $D_t=\sum_{l=0}^t p_{t-l}*E_l$. Consequently
for some absolute $\lambda>0$ and every $A>0$,
$$
 D_t(j;z)\ll_A
   \frac1{\sqrt{t+1}}\exp\left(-\lambda\frac{(2j-t)^2}{t+1}\right)
      +(t+1)^{-A}.                                            \tag{8}
$$
Indeed $l>\sqrt t$ costs $O_A((t+1)^{-A})$ by taking
$B>2A+1$. For $l\le\sqrt t$ use the binomial bound
$p_m(r)\ll(m+1)^{-1/2}\exp(-c'(2r-m)^2/(m+1))$ from
Stirling's formula with some $c'>0$. Each shift changes
$2j-t$ by $l-2i$ of magnitude at most $\sqrt t$ and
$t-l+1\asymp t+1$. Reducing the Gaussian constant absorbs
the shift. The remaining absolute masses are summable.

## 5. Summing over tilted minima

Cut each path in $A_1$ at the earliest global minimum of
$2^{i/16}T^i x$ for $i\ge0$. This exists since the expression
tends to infinity. Write $t$ for its date and call $z=T^t x$
the head. The prefix is strict and
$$
 z\in\mathcal Z=\{v\ge1\mid 2^{i/16}T^i v\ge v
                           \text{ for all }i\ge0\}.
$$
For some $\delta>0$,
$$
                 \sum_{\substack{z\in\mathcal Z\\z>U}}1/z
                         \ll U^{-\delta}\qquad(U\ge1).         \tag{9}
$$
To see this, take $2^m\le z<2^{m+1}$, $l=\lfloor m/2\rfloor$.
All sites through $l$ are at least $2^{m-l}$, so the product
of corrections through $l$ is $1+o(1)$ uniformly as $m$ grows.
The condition $T^l z\ge2^{-l/16}z$ forces $J_l(z)\ge29l/50$
eventually since $(29/50)\theta<15/16$. Each parity word of
length $l$ occurs once per complete residue system modulo
$2^l$. Indeed the two lifts modulo $2^{i+1}$ of a class
modulo $2^i$ have the same first $i$ bits and differ at time
$i$ by the odd number $3^{J_i}$ for representatives $2^i$
apart. Thus the binomial upper tail bounds the fraction of
the octave in $\mathcal Z$ by $O(e^{-c''m})$ for some $c''>0$.
Summing the reciprocal weights proves (9).

For each counted path use the terminal $y$ and lap count
$\ell$ from (4). We have $\ell\eta>a-\ln2$, so for large
$N$ there is a second visit to $y$ by time $2N$. At and after
that visit each site occurred $P$ steps earlier at smaller
tilted value. Thus $t$ precedes the second visit and
$$
            h=2N-t>(\ell-1)P\gg aL_C,\qquad L_C=P/\eta .
$$
This uses the uniform upper bound on $\eta$. For given $z,t$
the only possible count in the strict row is $j=N-J_h(z)$.
By (8) and (9), the heads $z>e^a$ cost $O(Ne^{-\delta a})$
in the unscaled reciprocal sum, using at most $2N+1$ dates.

Divide $I_1$ into $O(a)$ intervals of log width at most one.
Restrict $x$ to one interval and fix the head $z$. This
fixes the eventual cycle $C=C(z)$. For each of its $P$ choices of $y$,
(3) and (4) put $\ell\eta$ in an interval of length at most
$1+\ln2$. Each $\ell$ allows at most two suffix lengths,
$$
       h=t_y(z)+\ell P\quad\text{or}\quad
       h=t_y(z)+(\ell-1)P ,
$$
according as the first visit to $y$ was at or after the cut
or strictly before it. In the latter case the first visit
from $z$ is the second from $x$. Hence there are at most
$O(P(1+1/\eta))=O(L_C)$ possible dates $t$ per interval.

For $z\le e^a$ the strict prefix satisfies
$$
 t-\theta j=\log_2(x/z)+O(1)=(2-\theta)N+O(a).
$$
Thus $t\gg N$ and
$$
               2j-t=-\frac{2-\theta}{\theta}h+O(a).
$$
In (8) the Gaussian is therefore
$O(\exp(-c_1 h^2/N))=O(\exp(-c_2(L_C/a)^2))$
for absolute $c_1,c_2>0$, since $a^2/N\le1$ and $a^4=N$.
The error in (8) with $A=3$ costs $O(N^{-2})$ in each
interval by (9) and the bound $2N+1$ on dates. For the
Gaussian term use the sharper $O(L_C)$ count. After summing
the intervals and using $\sqrt N=a^2$ we obtain
$$
 \frac{A_1(N)}a\ll o(1)+
 \sum_{\substack{z\in\mathcal Z\\z\ \mathrm{eventually\ cyclic}}}
    \frac1z\frac{L_{C(z)}}a
         \exp\left(-c_2\left(\frac{L_{C(z)}}a\right)^2\right).
$$
Each term tends to zero for fixed $z$, and $u e^{-c_2u^2}$
is bounded for $u\ge0$. The majorant is summable by (9).
Dominated convergence proves $A_1=o(a)$, completing (1).
