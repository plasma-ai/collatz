---
name: research/g2_divergence/observing_escape
title: Detecting escape from counts and short parity words
desc: |
  Forecast the odd count of one neighbor from the other.
  At the first common odd site of two groups of affine starts,
  the order of the counts distinguishes escape from a cyclic tail.
  After a count threshold a short word recovers the actual site.
tags: []
sources: []
created: 2026-12-24T21:21:56Z
updated: 2026-12-24T21:21:56Z
---

# Detecting escape from counts and short parity words

***

Use the positive shortcut $T(2u)=u$, $T(2u+1)=3u+2$. Write
$J_t(x)$ for the number of odd departures before date $t$,
$\theta=\log_2 3$ and $\gamma=1-\theta/2$. All logarithms
are binary. A path escapes if it never repeats a site. Such a
path eventually leaves every bounded set.

Group starts into components by meeting at arbitrary dates.
Their natural densities $d_C$ are positive and sum to one by
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]] (a,b). Indeed the tilted minimum is in the same component,
and every component contains a fertile head. Put
$$
 e=\sum_{C\text{ escaping}}d_C,\qquad
 Q=\sum_{C\text{ escaping}}d_C^2,\qquad Q_*=\sum_C d_C^2.
$$
Write $d_1$ for the density reaching one. Vanishing of either
$e$ or $Q$ excludes escape. It still allows other cycles.

Three observations use different samples. For neighbors a count at
one date forecasts a test of the other path that recovers $e$.
For several affine starts the sign of a count difference at a
meeting recovers $Q$ without waiting to check for later repetitions.
For independent starts a short parity word after a stopping time
recovers the current integer with high probability. Comparisons
of two such words distinguish $Q$ from $Q_*$. None of the
probability upper bounds needed to exclude escape is proved here.

The first two arguments use the finite-place rational Subspace
Theorem through the cited comparisons. The logarithmic threshold
in the first also uses the three integer vector bounds of [[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]].
The last argument uses the stopped coupling of [[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|L13790]] and elementary
parity lifting. These are deductions from the respective inputs
with their stated qualifications.

## A count forecast for consecutive starts

Choose $x$ uniformly among integers in $[2^n,2^{n+1})$. On the paths
from $x,x+1$ write $p_i(u)$ for the number of odd departures before date
$u$. Put
$$
 v_0=n/\log n,\quad m=\lfloor(n-v_0)/\gamma\rfloor,\quad
 r=\lfloor n^{.84}\rfloor,\quad s=m+2r.
$$
Keep the event $K$ of unequal counts at $s$. Call the higher and lower
count arms $U,L$ and put $g=p_U(s)-p_L(s)$. Let $t$ be the ceiling of
$s+(n-s+\theta p_U(s))/\gamma$ clipped to $[s,5n]$. Equivalently take
the first integer there with $4^{t-n}\ge3^{2p_U(s)+t-s}$, defaulting to
$5n$. Define
$$
 M(u)=2(p_L(u)-p_L(s))-(u-s),\qquad a_0=.906311.
$$
For some fixed $\delta>0$ and any prescribed $b_n=o(\log n)$, let $R$
require, at every integer $|h|\le n^\delta$,
$$
 M(t+h)-2g-(2/\theta-1)h>
 \frac{\log n}{\theta a_0}+b_n .
$$
Require also that these dates lie in $[s,5n]$. The coefficient is
$0.6961514905\ldots$. It is not asserted optimal. The same conclusions
hold testing just $h=0$.

Put $c=2L(0,1)\sqrt{\gamma/\pi}$ with the positive fair pair constant of
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]. Then
$$
 \sqrt n\,\Pr(K)\to c,\qquad
 \sqrt n\,\Pr(K\cap R)\to ce .
$$
Conditional on $K$, the three tests $R$, $R^c\cap\{M(t)>g\}$ and
$M(t)\le g$ identify escape, another cycle and reaching one on $L$ with
total error $o(1)$. Their probabilities tend respectively to
$e,1-e-d_1,d_1$. Thus a zero lower limit for $\sqrt n\,\Pr(K\cap R)$
excludes escape by positivity in L13778. No such upper estimate is
proved here.

### Proof

Apply `pair_law_cutoff` in `paper/parts/p02_two_starts/pair_law.tex`
with $b=w=n,d=0,I=1$. Since $v_0>n^{.90}$ eventually, this $m$ is
allowed. Every test above, including the fate of the lower path, is
readable from the counted states at $m+r$ and their future. Each
unconditional probability changes by $O(n^{-.68})$. The comparison runs
the fair pair to $m$, discards histories of mass $O(n^{-9})$ and
restarts the lower count arm at a fresh uniform integer $Y$ in
$[2^v,2^{v+1})$, where
$$
 v=n-m+\theta\min_i p_i(m)=v_0+O(n^{.54}).
$$
The other site is $3^G Y+I_m$ with $G=|p_1(m)-p_2(m)|$ and
$|I_m|\le(1+3^G)n^{20}$.

Fair survival means no agreement in both site and count by $m$. L14401
§1 and [[theory/models_computation/tao_power_rate/L14550_first_odd_mergers_of_neighbors/_index|L14550]] §1 give survival probability $\sim2L(0,1)/\sqrt{\pi m}$
and conditional limiting density $2u e^{-u^2}$ on $u>0$ for $G/\sqrt m$.
The latter proof uses `charge_pair_counts` at length $2m$ and applies to
this sequence of cuts. Hence $G/\sqrt{v_0}\to\infty$ in probability on
survival. Each restart separately has nearly fair next $2r$ parities by
the odd stride modulo $2^{2r}$ and the parity bijection, since $2r=o(v)$.
Thus the order persists to $s$ except on vanishing conditional mass, and
$$
 g=G+O_{\Pr}(n^{.42}),\qquad
 t=m+(v+\theta G)/\gamma+O_{\Pr}(n^{.42}).
$$
The whole window is inside $[s,5n]$ with probability tending to one for
$\delta<1/2$, since $1/\gamma<5$. Absorbed histories stay tied. This
proves the normalization and lets us work on fair survival, with the
lower arm designated at $m$. The unconditional transfer error divided by
$\Pr(K)$ is $O(n^{-.18})$.

By L13778 and [[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_index|L14316]] §§2 and 3, finitely many fixed odd targets $z$
prime to three cover arbitrarily nearly all lower restart mass by their
disjoint visitor sets. Choose one per selected component, taking $z=1$
on the ordinary cycle and a sufficiently late site on each escaping ray.
Indeed each ray eventually receives all visitors from any fixed finite
selection of heads in its component. On the hit mass let $H$ be the
first visit from $Y$ with $m$ added. Subtracting the two cumulative laws
of [[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]] for the octave gives
$$
 H=m+v/\gamma+O_{\Pr}(\sqrt{v_0}),\qquad
 j=t-H=\theta g/\gamma+O_{\Pr}(\sqrt{v_0}).
$$
Thus $j/g\to\theta/\gamma$ and $j>n^\delta$ with probability tending to
one there. These estimates use the unrestricted restart before any
further conditioning.

From the restart until the first visit, odd departures are distinct and
above one. [[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]] bounds their product correction. Since $Y$ is in the
octave at $v$, this gives $n-H+\theta p_L(H)=O_z(1)$. Off clipping,
$n-t+\theta p_U(s)+\theta(t-s)/2\in(-\gamma,0]$. On escape a second
application of L13889 therefore gives, uniformly in the window,
$$
 \log T^{j+h}z
 =\frac{\theta}{2}\big(M(t+h)-2g-(2/\theta-1)h\big)+O_z(1).
$$
On a cycle with odd frequency $\rho$, use $p_L(t)-p_L(H)=\rho j+O_z(1)$
instead. Then $M(t)/g\to 2-2(1-\theta\rho)/\gamma$ in probability. This
is zero for the ordinary cycle. On any other cycle it lies strictly
between one and two, since the lap product gives
$1/\log(10/3)\le\rho<1/\theta$ using odd sites at least three. This
proves both cyclic decisions since $R$ requires $M(t)>2g$ for large $n$.

For escape fix the fair history and then $Y$ modulo $2^{2r}$. This fixes
both counts at $s$ and the forecast date, without fixing the later
count. With $a$ lower odd departures in this block, the site at $s$ is
uniform on one class modulo $3^a$ in an integer interval of length
$X=2^{v-2r}3^a+O(1)$ by the affine word formula. Its endpoints are
comparable to $X$ since the additive translation is $O((3/2)^{2r})$. No
fixed target could have been reached by $s$ even by halving at every
step. Uniformly, $\log X\sim v_0$ and $\log(3^a)=o(v_0)$.

Apply [[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]] §7 to the identity form with $\beta=1/2,\xi=1/4$ and target
set $\{z\}$. The whole first visit date law including absence changes by
$o(1)$ in total variation on removing the class. Under unrestricted
sampling, each finite date costs $O_z(1/\sqrt{v_0})$ by [[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]],
dominating by uniform sampling up to the upper endpoint. Thus any set of
$k$ candidate values of $j$ fixed after freezing costs
$O_z(k/\sqrt{v_0})+o(1)$, with the error charged once for the union.

Failure at any offset requires $T^{j+h}z\le n^{1/(2a_0)+o(1)}$. L14098
§§5 and 6 give a fixed $\lambda<a_0$ with $O(B^\lambda)$ visits up to
height $B$ on every simple segment. This uses its three
computer-assisted bounds and the finite-place rational Subspace Theorem,
also used in L14125. Choose
$$
 0<\delta<\frac12-\frac{\lambda}{2a_0}.
$$
The union over offsets has at most
$n^{\delta+\lambda/(2a_0)+o(1)}=o(\sqrt{v_0})$ candidate values of $j$.
Average the resulting bound over the frozen choices and then let the
omitted target mass tend to zero. This proves the claims.

## The order of the counts at the first common odd site

[[theory/models_computation/tao_power_rate/L14548_signed_lags_for_affine_pairs/_index|L14548]] detects $Q$ by signed late lags. L14550 gives a merger
law for neighboring paths required to remain simple through
a deadline. Here the decision stops at the later arrival. It
also applies to a prescribed split of a finite list, even when
the two component labels coincide.

Take distinct maps $\alpha_i(x)=3^{a_i}x+b_i$ for fixed integers
$a_i\ge0,b_i$, at least two maps. Draw $x$ uniformly in the integer
octave $[2^n,2^{n+1})$. At date $t$ record the site and the count
$P_i(t)=a_i+J_t(\alpha_i(x))$. Require exactly two distinct records,
grouped according to a prescribed unordered split $c$, at
$$
 s=\lfloor(n-n^{.90})/\gamma\rfloor+2\lfloor n^{.84}\rfloor .
$$
Equal records persist. Starting at $s$, observe one path from
each group through date $5n$. Stop as soon as their two lists of
odd sites intersect, breaking ties by choosing the smaller site.
Require such an intersection and unequal first dates in the lists
for the selected site $y$. Call the event $B_c$. Write the dates
as $h,h+l$ with $l>0$, and call the earlier and later paths $A,B$.

With the split weight $w_c$ of [[theory/models_computation/tao_power_rate/L14561_the_last_two_groups_of_affine_starts/_index|L14561]],
$$
 \begin{aligned}
 \sqrt n\,\Pr(B_c)&\longrightarrow
               2\sqrt{\gamma/\pi}\,w_c Q_*,\\
 \sqrt n\,\Pr(B_c,\ P_A(h+l)>P_B(h+l))&\longrightarrow
               2\sqrt{\gamma/\pi}\,w_c Q .
 \end{aligned}
$$
In the second line one may require any fixed positive lead.
Except on probability $o(n^{-1/2})$ within the whole sample,
the earlier path on $B_c$ has a strictly smaller count at $h$.
Thus on the event in the second line the order reverses by
the later arrival, up to this error.

Alternatively wait for both visits to a specified odd $y$ prime
to three, whether or not it is the first shared site. If
$\lambda_y$ is the density of starts ever visiting $y$, replace
$Q_*,Q$ by $\lambda_y^2,\lambda_y^2{\bf1}_{\{y\text{ escapes}\}}$.
For a nonperiodic $y$ one can prescribe two distinct immediate
odd predecessors $u,v$ prime to three, one per group in a fixed
order independent of the time order. Then replace $\lambda_y^2$
by $\lambda_u\lambda_v$. For example, 13 and 53 both lead to
5 on the next odd return, and 5 leads to one. For an attainable
split their incoming mass is positive even though the second
limit is zero.

### Two paths on a fixed prefix

First use just two maps, with exponents $a,a+g$ in increasing
order. Write the second as $3^g$ times the first plus $I$.
The first input is uniform on one class modulo $3^a$ in an
octave of log height $w=n+a\theta$, up to $O(2^{-n})$ boundary
error. By L14401, proof §§1 to 3, the probability of distinct
records at $s$ is
$$
 (2\sqrt{\gamma/\pi}\,L(g,I)+o(1))/\sqrt n .
$$
Indeed with $b=\lfloor w\rfloor$, the comparison there is at
$m+r$, where $m=\lfloor(b-b^{.90})/\gamma\rfloor$ and
$r=\lfloor b^{.84}\rfloor$. Our $s$ is later by $r+O(1)$.
Finite coalescence strictly after $m+r$ costs $o(n^{-1/2})$.
Thus conditional on distinct records at $s$, labels given by first
entry into any fixed finite set, or by component in case of no
entry, tend to independent draws from the natural law.

In this conditional sample, first hits of any fixed finite set
that occur lie between $s$ and $5n$ outside vanishing mass.
Through $m+r$ use the grid estimate in L14401 §2, with
unconditional error $O(n^{-.52})$. The comparison there retains
both records at $m+r$ and their futures at cost $O(n^{-.68})$.
On the surviving histories of §3 the log heights at the restart
at $m$ are $b^{.90}+O(b^{.54})$, so even successive halvings
cannot hit the set by $s$. As in that section, replace the upper
intercept by a uniform residue before a hit is possible, at
vanishing conditional cost. The two marginal restarts are now
uniform on their octaves up to vanishing error. Subtracting the
cumulative laws in L14131 puts the first visits to each fixed
target at absolute date $n/\gamma+O_{\Pr}(n^{.54})$ on the
visiting mass. Here $1/\gamma<5$. This uses the marginal timing
law after transfer, without dividing an uncontrolled error by
the rare survival probability.

### First visits and the choice of site

At a first visit to a fixed odd $z$ prime to three use the correction
$$
 D_t(u)=\log\left(\frac{2^t T^t u}{3^{J_t(u)}u}\right).
$$
On the two visits the limiting joint measure of the corrections
is the product of two atomless measures of mass $\lambda_z$
each. Indeed the first entry into $[1,R]$ for $R\ge z$ determines
the rest of the path to $z$ or its absence. The distinct prefix
before entry has correction uniformly tending to zero as $R$
increases by L14316, proof §1 (4). Apply the independent label
law first at fixed $R$, then use L14158 for atomlessness with
the reciprocal convention. A fixed odd multiple of three has
negligible visiting mass since only successive doublings can
precede it.

For two first visits to this $z$ write $k=P_B(h+l)-P_A(h)$,
temporarily allowing $l=0$. Since $\alpha_i(x)/3^{a_i}=x+O(1)$,
$$
 \theta k-l=D_h(\alpha_A(x))-D_{h+l}(\alpha_B(x))+o(1).
$$
Each correction belongs to $[0,\log(29/20))$ by L13889, since
no departure at one precedes a first visit to an odd target.
Thus $k$ is the nearest integer to $l/\theta$, since
$\log(29/20)<\theta/2$. For bounded $l$ the displayed difference
approaches a finite set, of zero mass under the limiting product
measure. Both $l$ and $k$ therefore exceed any fixed bound outside
vanishing conditional mass on these visits. For the prescribed
predecessors use their two visitor labels. A visit to either
implies a first visit to the nonperiodic target on the next odd
return.

A common site requires a common component. Conversely, choose
finitely many components up to arbitrarily small lost mass and
in each choose one odd site $z$ prime to three visited by all
but arbitrarily small component mass. Take a cycle site or go
sufficiently far along an escaping path as in the forecast proof.
The two visits then suffice for an intersection.

The selected site stays in a finite set up to arbitrarily small
loss. To see this, include all cycle sites in the chosen components.
Any other selected site different from $z$ precedes the first
$z$ on both paths. On an escaping path a common site strictly
after $z$ could not have been selected first. If the distance to
$z$ exceeds every finite first time to $z$ from $[1,R]$, both
prefixes before the selected site avoid $[1,R]$. From there
to $z$ the suffixes coincide. Hence the two corrections at $z$
differ by $o_R(1)$ by the same uniform tail estimate. The independent
atomless limit makes this probability vanish as $R$ grows.
Only finitely many sites lie within a fixed number of steps
before $z$. This justifies using the first-visit argument on
the selected site. A first visit in a truncated list alone
would not justify rounding after a previous lap.

### Reading the sign

With the actual $k$ the exact difference at the second arrival is
$$
 P_A(h+l)-P_B(h+l)=J_l(y)-k .
$$
For a fixed escaping $y$, the product bound of L13889 gives
$\theta J_l(y)-l=\log(T^l y/y)+O(1)\to\infty$. On an eventual
cycle the limiting odd frequency is strictly below $1/\theta$
by the positive additive term on each lap. The difference
therefore tends to minus infinity in that case. At $h$ the
later path still has first time $l$ to $y$. Its site tends to
infinity since each bounded set gives only finitely many finite
first times. The corrections on both paths through $h$ are
bounded, so the earlier count minus the later one tends to
minus infinity there. This proves both signs for two maps.

### Passing to a prescribed split

Use the prefix argument in L14561. Its test for unequal labels
alone would miss the common-component event. On a fair residue
modulo $2^q$ the remaining maps of the unread quotient have
exponents $P_i(q)$ and integer intercepts. Identical remaining
maps give the same record. On each fixed prefix with exactly
the two groups of $c$ apply the pair proof, using dates $s-q$
and $5n-q$ and the quotient octave. All shifts in log height and
time are fixed. The average coefficient uses the conditional
distance of the two remaining maps from [[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|L14558]], multiplied by
the indicator of the split. Its expectation tends to $w_c$.

One group cannot contribute. With three or more, bound the event
by a union of distinct-record events at $s$ over all pairs.
At fixed $q$ the limiting scaled contribution is at most a constant
times the sum of their expected conditional distances restricted
to those prefixes. Each distance is $O(1+q)$ by L14401 §1,
and the prefix probability is $O(q^{-3/2})$ by [[theory/models_computation/tao_power_rate/L14181_the_first_pair_to_coalesce/_index|L14181]]. Send
$q$ to infinity after $n$. This proves the formulas without
any uniform-in-prefix assertion at growing $q$.

### Specifying the isolated index

[[theory/models_computation/tao_power_rate/L14562_independence_of_affine_sections/_index|L14562]] obtains a split isolating some index. In fact any
prescribed index of minimum exponent can be isolated. Call it
index 1 and put $a=a_1$. On odd-denominator rationals use
the same parity branches. For a large fixed $D$ take
$$
 u=-b_1/3^a-2^D/3^{a+1}.
$$
The first image is $-2^D/3$, which reaches zero after $D+1$
steps. Every higher-exponent image is a nonzero integer for
large $D$. Each other image of exponent $a$ is
$b_i-b_1-2^D/3$ with $b_i-b_1\ne0$. Its first odd departure
occurs at the fixed date $\nu_2(b_i-b_1)<D$ and gives a nonzero
integer for large $D$. No nonzero integer can reach zero.

Take the low $q$ bits of $u$ with $q$ tending to infinity.
The first adjusted count is eventually constant, and all
others exceed $q/2-O(1)$ by the signed-integer estimate in
L14562. Choose $j$ with least count among the others.
As in its split proof, the remaining distances satisfy
$d_{ij}^{(q)}=|P_i(q)-P_j(q)|+O(\sqrt q)$. Of the weight
$d_{1j}^{(q)}\ge q/2-O(1)$ separating 1 from $j$, the part
also separating $i$ from $j$ for $i\ne1,j$ is
$(d_{1j}^{(q)}+d_{ij}^{(q)}-d_{1i}^{(q)})/2=O(\sqrt q)$.
Subtracting these losses leaves positive weight isolating 1.
Appending a prefix giving this split proves $w_c>0$ by L14561.

## Short parity words after a count threshold

Draw two independent starts uniformly from
$1,\ldots,2^m$. On each row let $J_t$ count odd departures before
date $t$, continuing through repeats. For any integers $A\to\infty$
with $A=o(m)$ put
$$
 r=\lceil\sqrt A\rceil,\qquad k=\lceil A/2\rceil,\qquad
 H_t=m-t+\theta J_t,\qquad h=\min\{t:H_t\le r\}.
$$
Take $h=\infty$ if there is no such date. The threshold uses the integer
comparison $2^{t+r}\ge 2^m3^{J_t}$.
Save the $A$ departure bits starting at $h$. A test fails if a
required word is unavailable by date $5m$.

Write $E_i$ for no equal length-$k$ blocks at distinct positions
in row $i$, $P_i$ for equal length-$k$ blocks two positions apart,
and $B$ for a common length-$k$ block across rows at any positions.
Allow overlaps. Let $d_C$ denote the natural density of a component
under meeting at arbitrary dates, $d_1$ the density reaching 1 and
$e$ the density escaping. Then
$$
 \Pr(E_i)\to e,\qquad \Pr(P_i)\to d_1,\qquad
 \Pr(B)\to\sum_C d_C^2,\qquad
 \Pr(B\cap E_1\cap E_2)\to\sum_{C\text{ escaping}}d_C^2.
$$
Each decision agrees with the corresponding event on the original
starts with probability tending to one. In the last test the two
block dates may be required to differ in absolute value by more
than any prescribed $o(\sqrt m)$, measured from the original starts.
The count up to $h$ still takes order $m$ steps.

### Passage and recovery

For one start $X$ use L13790, proof §2 (3). With $H'_t$ the count
of independent fair bits let $V_t=m-t+\theta H'_t$ and let $\tau$
be its first passage to $V_t\le R$. For every $L>0$ the coupling
fails with probability $O_L(R^{-L})$ uniformly in $m>R$. On success
$$
 |H_t-V_t|\le C\theta(1+V_t)^{1/4}\quad(t\le\tau),\qquad
 T^tX=T^{t-\tau}Y\quad(t\ge\tau+CR^{1/8})
$$
for a positive integer $Y\le 2^R$, with $R-1<V_\tau\le R$.

In fact the first $r$ saved bits recover $T^hX$ except with
probability $O_L(r^{-L})$ for every $L$. Take $R=\lfloor r/2\rfloor$.
On success $H_\tau<r$ eventually, so $h\le\tau$. Also
$\Pr(\tau>5m-A)$ is exponentially small in $m$ by a binomial tail
since $5\gamma>1$. By [[theory/models_computation/tao_power_rate/L14556_parity_intervals_and_a_final_site/_index|L14556]], proof (1),
$$
 2^{-H_h}T^hX=2^{-m}X+
 \frac13\sum_{i<h,\ T^iX\text{ odd}}2^{-H_i}.
$$
Before $h$ we have $V_i>R$ and $H_i\ge V_i/2$ on success for large
$r$. The fair walk has bounded expected visits to each unit interval
by L13790, proof §2. Thus the expectation of
$\sum_{i\ge0,\ V_i>R}2^{-V_i/2}$ is $O(2^{-R/2})$ on the original
fair law. By Markov's inequality the sum exceeds $2^{-R/4}$ with
probability $O(2^{-R/4})$. The fraction with $2^{-m}X>1-2^{-R/4}$
is at most $2^{-R/4}+2^{-m}$. Outside these errors $T^hX\le 2^r$.
The $r$ parities specify its residue modulo $2^r$ by parity lifting
as in L14556, proof before (1). Take the positive representative.

### Which matches occur

Now use a fixed large $R$ on each row independently. First let
$m\to\infty$, then $R\to\infty$ to remove the coupling errors.
On success $h\le\tau$ eventually and
$V_h\le r+C\theta(1+V_h)^{1/4}\le 2r$ for large $r$.
Stop the fair walk at its first visit to $V_t\le2r$, at date
$\sigma\le h$. In $\lceil4r/\gamma\rceil$ further steps the
expected drop is at least $4r$ with variance $O(r)$. Hence
$\tau-h\le\lceil4r/\gamma\rceil$ outside a vanishing additional
error. This uses independence after $\sigma$ on the fair law,
without conditioning on success.

With high probability every candidate block starts at an integer
below $2^k$. Indeed $Tz+1\le(3/2)(z+1)$ and recovery gives
$$
 \log_2(1+T^{h+j}X)\le r+1+(\theta-1)(A-k)<k
 \qquad(0\le j\le A-k).
$$
Thus matching blocks force identical integers by parity lifting.
A self-match forces a cycle and a cross-match forces a common
component. A match two positions apart forces the cycle through 1,
since the only positive solutions of $T^2z=z$ are 1 and 2 by the
four possible parity pairs.

Conversely the restart integers $Y$ range over a finite set for
fixed $R$. Each cyclic restart completes a lap after the coupling
delay in bounded time depending on $R$. For each pair in a common
component choose meeting dates beyond the delay, also bounded in
terms of $R$. These witnesses start within $O(r)+O_R(1)=o(A)$
saved bits, leaving room for $k$ equal bits. On the ordinary cycle
one lap takes two steps. For the extra date restriction the chosen
meeting dates differ by $\tau_1-\tau_2+O_R(1)$. By L13790, proof
§3, the centered passage times divided by $\sqrt m$ have independent
nondegenerate normal limits. The excluded interval therefore costs
$o(1)$ without conditioning on the components.

The component densities sum to one by L13790, proof §3. Finite
exhaustion and independence give the four limits. Every nonempty
component has positive density by L13778 (a,b), so a subsequence
on which the last probability tends to zero would exclude escape.
No such upper estimate follows here.

### How many bits recover the site?

Conversely suppose an estimator knows only $m,r,h,J_h$ and the
first $b$ bits starting at $h$, with $0\le b\le r$.
If $r-b\to\infty$, its probability of recovering $T^hX$ tends
to zero. This concerns the integer at the threshold. It does
not bound the number of bits needed to predict its fate.

Here is a version of the coupling with a shorter delay near $r$.
Take
$$
 D=\min(\lfloor\sqrt r\rfloor,\lfloor 2^{(r-b)/4}\rfloor),
 \qquad R=r+D .
$$
In the one-step replacement of L13790, proof §1, at fair height
$v>R$ use $d=\lfloor(v-r)^{1/8}\rfloor$ in place of
$\lfloor v^{1/8}\rfloor$. The proof there has rounding cost
$O(2^{d-v})$, an exponentially small binomial tail in $d$,
and $O_K(d^{1-K})$ from [[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756]] (E2) on the last ternary
digit for every $K$. Take $K>8L+9$.
Thus summing over unit intervals above $R$ costs $O_L(D^{-L})$
for every $L$. In §2 a change at date $i<t$ affecting the count
at $t$ now requires
$$
 t-i\le (V_i-r)^{1/8}
       \le (V_{t\wedge\tau}-r+t-i)^{1/8}.
$$
Consequently the count error through $\tau$ is
$O((1+V_t-r)^{1/4})$ by summing the possible costs $t-i$,
and agreement of both state and count holds from
$\tau+O(D^{1/8})$ onwards. In particular $H_t>r$ through
$\tau$ on success, and the remaining margin at $\tau$ is
at least $D-O(D^{1/4})$. Neither the actual nor the restarted
path can cross before agreement, since the height drops at
most one per step.

Conditional on the stopped fair bits, the fresh $Y$ is uniform
through $2^{V_\tau}$ before imposing success. On success $h=\tau+u$
where $u$ is the first crossing of $r$ for the heights
$W_i=V_\tau-i+\theta J_i(Y)$. Outside probability $o(1)$ we
have $u\le\lceil 3D/\gamma\rceil$. Indeed that many parity bits
are fair up to exponentially small rounding since $D=o(r)$,
and the binomial tail for a drop less than $D$ tends to zero.

For each such $u$ there is at most one possible $J_u(Y)$ since
$r-1<W_u\le r$ and $\theta>1$. Thus $h,J_h$ are fixed given
$u$ and the fair prefix. Each of the at most $2^b$ guesses for
$T^uY$ confines $Y$ to an interval of length $O(D\,2^{V_\tau-r})$
by the affine sum above, since all preceding $W_i$ exceed $r$.
Counting integers and summing over $u$ costs
$O(D^2 2^{b-r})=o(1)$. This bound uses the original conditional
law of $Y$ and adds the coupling failures separately. It applies
also to randomized rules by fixing their independent randomness.
