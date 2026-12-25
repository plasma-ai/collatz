---
name: theory/models_computation/tao_power_rate/L14521_cycle_densities_from_finite_sums/_proof
desc: |
  Sum the first visit recurrence over one point per cycle.
  A completed circuit shifts the remaining durations. The
  shifts agree at one and separate on any other cycle.
tags: []
sources: []
created: 2026-12-24T03:24:56Z
updated: 2026-12-24T03:24:56Z
---

# theory/models_computation/tao_power_rate/L14521_cycle_densities_from_finite_sums/_proof

***

For [[theory/models_computation/tao_power_rate/L14521_cycle_densities_from_finite_sums/_index|L14521]]
we use the first-visit estimates in
`paper/parts/p04_backward_tree/first_arrivals_uniform.tex`.
The key point is absolute summability over one target per cycle,
including when the collection of cycles is infinite. The argument
also gives the approximation in `gap_word_approx` of
`paper/parts/p05_non_reaching_orbits/sparse_values.tex`.

## Reading the exponents

Let $S$ be the first return to the odd positive integers, and
$H_n(x)$ the number of shortcut steps it takes to reach $S^nx$
from odd $x$. Put $e_0=h$. Starting with $v=a$, take
$g=e_{i-1}-e_i$ and replace $v$ by $(2^g v-1)/3$ for
$i=1,\ldots,n$ in order. Before the replacement,

$$
 2^{e_{i-1}}v\equiv\sum_{j=i}^n3^{j-i}2^{e_j}\pmod{3^{n-i+1}}.
$$

The numerator $2^gv-1$ is positive, odd and divisible by three.
After division the congruence holds for the next index. Since
$v$ was odd, the return to it takes exactly $g$ steps. The last
value is $x$. Conversely any odd $x$ with $H_n(x)=h$ and
$S^nx<2\cdot3^n$ gives exactly one string, with $e_i=H_{n-i}(x)$
and $a=S^nx$.

The inequality in the sum is equivalent to

$$
 Q_n(x)=\frac{2^h a}{3^nx}
 =\prod_{j=0}^{n-1}\left(1+\frac1{3S^jx}\right)>n+1.
$$

For distinct odd departures the $j$th smallest is at least $j$
in indexing from one. The product would be at most
$\prod_{j=1}^n(1+1/j)=n+1$. A repeated departure includes an
entire circuit, so $a$ is periodic. A circuit gives

$$
 \beta_C=\frac1{k_C}\sum_{v\ {\rm odd\ on}\ C}\log_2(3+1/v).
$$

Thus $\theta=\log_2 3<\beta_C\le2$, and $\beta_C=2$ only for
the cycle $1,2$.

## A summable difference

Choose an odd site $b_C$ on each cycle. Put $F_C(t,m)$ equal
to the sum of $1/x$ over all positive starts first visiting
$b_C$ at date $t$ with $m$ odd departures. Use zero for invalid
indices. Write

$$
 B_C(t,m)=F_C(t,m)-\tfrac12 F_C(t-1,m)-\tfrac12 F_C(t-1,m-1).
$$

We prove that $\sum_{C,t,m}|B_C(t,m)|<\infty$. By the partition
`first_visit_minima` and the proof of
`first_arrivals_uniform_recurrence`, for each $C$,

$$
 \sum_{t,m}|B_C(t,m)|\ll\sum_{z\in C\cup L_{b_C}}\frac1z.
$$

Here $C$ in the union means the cycle itself. For a start off
the cycle let $w$ be its last nonperiodic site. Cut at the first
minimum of $2^{j/16}T^jx$ up to and including $w$. The set of
possible sites at the cut is $L_{b_C}$. Any strict prefix into
a cut site $z$ may be used with its prescribed suffix. A cycle
start contributes at most $2/z$ to the sum of absolute differences.
At a cut the suffix only translates a strict row in $(t,m)$.
In the notation of `strict_bands_variation`, the strict weight
$3^m2^{-t}$ on a prefix is $(z-U)/x$. Converting the difference
of the rows into reciprocal weights therefore tests it against
$1/(z-U)$. On the support of each of the three rows,
$z-U\ge D_*z$ for an absolute
$D_*>0$, so extending by $1/\max(z-U,D_*z)$ gives bounded
variation norm $O(1/z)$. The cited estimate bounds the sum at
prefix length $l$ by $O((1+l)^{-2}/z)$. This proves the
inequality after summation.

The cuts for distinct cycles are disjoint. For some $0<\eta<1$,
`cor_periodic_points` in `sparse_values.tex` bounds the number of
all periodic sites through $X$ by $O(X^{1-\eta})$. This uses
only the elementary entropy bound. The last nonperiodic sites
satisfy the same bound since $Tw\le2w$ and each point has at
most two predecessors. For $2^j\le z<2^{j+1}$ put
$r=\lfloor\eta j/4\rfloor$. Last nonperiodic sites reached in
$i<r$ steps are below $2^{j+1+i}$. Counting at most $2^i$
predecessors each gives $O(2^{(1-\eta)j+(2-\eta)r})$ choices
for $z$ in total. For the remaining sites $2^{r/16}T^rz\ge z$.
The parity count of `first_visit_minima` gives $O(2^{j-e_s r})$
choices for some $e_s>0$. Multiplying by $2^{-j}$ makes both
bounds summable, as required.

## Approximation of the columns

For $m\ge0$ let $q_m(t)=2^{-t-1}\binom{t}{m}$ for $t\ge m$
and zero otherwise. For $m<0$ use the zero column. Write $U_C$
for $F_C$ with odd starts only. The target is odd, so
$U_C(t,m)=F_C(t,m)-F_C(t-1,m)/2$. Iterating the recurrence for
$F_C$ gives

$$
 U_C(t,m)=\sum_{a,i}L_C(a,i)q_{m-i}(t-a),\qquad
 L_C(a,i)=2B_C(a,i)-B_C(a-1,i).
$$

Indeed $2q_m(t)$ is the binomial probability of $m$ heads
in $t$ tosses. For fixed $m$, $q_m$ is the probability law
of the number of tosses before head $m+1$ and sums to one.
Each $b_C$ is prime to six since the odd return can never
give a multiple of three. Thus
[[theory/models_computation/tao_power_rate/L14169_first_visit_mass_at_fixed_odd_depth/_index|L14169]]
gives $\sum_t U_C(t,m)\to\kappa d_C$. Summing the convolution
and letting $m$ grow yields $\sum_{a,i}L_C(a,i)=\kappa d_C$.

The law $q_m$ has mean $2m+1$ and variance $2(m+1)$ by summing
$m+1$ independent geometric waiting times and subtracting one.
Uniformly in $t$,

$$
 \sqrt m\,q_m(t)=\frac{1}{\sqrt{4\pi}}
      \exp\left(-\frac{(t-2m)^2}{4m}\right)+o(1).
$$

Stirling's formula gives this on $|t-2m|\le A\sqrt m$.
The ratios $(t+1)/(2(t+1-m))$ of successive nonzero terms
give monotonicity on the two tails. Now let $A$ grow.
Consequently $\|q_m\|_\infty\ll(m+1)^{-1/2}$ and each fixed
shift $q_{m-i}(\cdot-a)-q_m$ has norm $o(m^{-1/2})$ in
$\ell^\infty$. It has norm $o(1)$ in $\ell^1$, by summing
on the central interval and using the variance on the tails.

For $R_C(t,m)=U_C(t,m)-\kappa d_C q_m(t)$ this proves

$$
 \sum_C\sum_{m=0}^n
 \left(\frac{\|R_C(\cdot,m)\|_1}{n}
       +\frac{\|R_C(\cdot,m)\|_\infty}{\sqrt n}\right)=o(1).
 \tag{1}
$$

Indeed each fixed shift contributes $o(1)$ before weighting.
A uniform majorant follows from mass one and
$\sum_{j=0}^n(j+1)^{-1/2}\le2\sqrt{n+1}$. Apply dominated
convergence with the weights $|L_C(a,i)|$.

## Return around a cycle

With norms on the duration index define

$$
 W_{n,y}(h)=\kappa\sum_C d_C
    \sum_{\substack{m+r=n,\ m,r\ge0\\S^r b_C=y}}
       q_m(h-H_r(b_C)).
$$

Then

$$
 \sum_y\left(\frac{\|V_{n,y}-W_{n,y}\|_1}n+
            \frac{\|V_{n,y}-W_{n,y}\|_\infty}{\sqrt n}\right)
    =o(1). \tag{2}
$$

To see this, replace $\kappa d_C q_m$ by $U_C(\cdot,m)$ at
cost $o(1)$ by (1). Each accepted path first visits $b_C$
at some odd depth $m\le n$ and then follows the cycle for
$r=n-m$ more odd returns. This counts every accepted path
exactly once. To exclude the others, impose $y<2\cdot3^n$
and $Q_n(x)>n+1$.

For each fixed $C$ the first condition is automatic for large
$n$, and

$$
 H_r(b_C)=\beta_C r+O_C(1),\qquad
 \log_2 Q_r(b_C)=(\beta_C-\theta)r+O_C(1)
$$

by summing over complete circuits. Since $Q_n(x)\ge Q_r(b_C)$,
the second condition can lose mass only for
$r=O_C(\log(n+1))$. These columns together cost $o(1)$ by
(1) and $\|q_m\|_1=1$. Outside any fixed finite collection of
cycles the total cost is at most a constant times the sum of
the omitted $d_C$, plus $o(1)$ by (1) and the bound on the
maximum of $q_m$. Since $\sum d_C\le1$ this proves (2).

At fixed $C$, under the shifted law $q_m$ in (2), the ratio
$h/n$ differs from $(2m+\beta_C r)/n$ by a quantity tending
to zero in probability, uniformly in $m+r=n$, by the variance
bound. Averaging over $m$ gives the claimed uniform law by a
Riemann sum. Restriction to $y$ on the cycle takes one residue
class of $r$ modulo $k_C$. Since $2m+\beta_C r\le2n$, the
normalized mass above $3n$ vanishes. The estimates on omitted
components in (2) justify summation.

For $C\ne\{1,2\}$ the limiting law has no atom at 2. For the
cycle through one, $H_r(1)=2r$ and $\sum_{t\le2m}q_m(t)=1/2$
by the probability of a majority of heads in $2m+1$ tosses.
This proves the limit with $h\le2n$.

## A single duration

In (2) we may omit $m<\epsilon n$ at a cost
$O(\sqrt\epsilon)$ in the normalized maximum as $n$ grows,
using $\|q_m\|_\infty\ll(m+1)^{-1/2}$. Fix $C$. If
$\beta_C<2$, the centers $2m+\beta_C(n-m)$ are separated
by $2-\beta_C>0$. For any $h$, at most $O_C(1+A\sqrt n)$
are within $A\sqrt n$ of $h$. For $m\ge\epsilon n$ their
total contribution before normalization is
$O_{C,\epsilon}(1+A)$. For the other columns the uniform
local estimate for $q_m$ gives normalized limsup tending to
zero as $A$ grows. The bounded shift $H_r(b_C)-\beta_C r$
has no effect on this conclusion.

On the cycle through one put $s=(h-2n)/\sqrt n$. After
normalization the sum over $\epsilon n\le m\le n$ is
$\kappa\rho$ times the Riemann sum for $K(s)$ on
$[\epsilon,1]$, up to $o(1)$. Convergence is uniform in $s$
by uniform continuity on compact sets and Gaussian decay off
them. Let $\epsilon$ decrease to zero and use (2) to control
all omitted cycles. This proves the local limit.

For the sum with $a=1$ alone, every path ends at one and
visits one first at some odd depth $m\le n$. No product
condition is necessary and (1) gives the same local limit.
Since $K(0)=1/\sqrt{\pi}$ this yields the limit for $R_n$.
The returns to one after the first visit each take two
shortcut steps. Thus $R_n-R_{n-1}$ is the sum of $1/x$ over
odd starts first reaching one at date $2n$ with $n$ odd
departures, and its limit after scaling is
[[theory/models_computation/tao_power_rate/L13784_balanced_first_visits/_index|L13784]].
The full and odd densities agree by subtracting even starts.

If some start misses one, its forward path contains a site
$y$ prime to three since an odd return is prime to three.
All visitors to $y$ miss one. Their density is positive by
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]].
This proves the equivalences.
