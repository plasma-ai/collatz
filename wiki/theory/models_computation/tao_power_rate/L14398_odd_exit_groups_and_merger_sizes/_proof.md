---
name: theory/models_computation/tao_power_rate/L14398_odd_exit_groups_and_merger_sizes/_proof
desc: |
  Compare the stopped inverse count to a ternary density by
  renewal, controlling the different branches by record
  moments. Cut at a tilted minimum for odd exits. At a
  merger the competing early exits give two large branches
  in one tree and hence a negligible term.
tags: []
sources: []
created: 2026-12-23T02:49:26Z
updated: 2026-12-23T03:03:42Z
---

# theory/models_computation/tao_power_rate/L14398_odd_exit_groups_and_merger_sizes/_proof

***

We use the notation of [[theory/models_computation/tao_power_rate/L14398_odd_exit_groups_and_merger_sizes/_index|L14398]].
Sections 1 to 3 prove (1) using the digit comparison of L13756,
the record bounds and limiting density of L13779 and the strict
arrival and renewal estimates of L13814. Sections 4 to 6 give
(2) and (3). Sections 7 to 9 use (1) and two estimates from
L14115 for (4) and (5).

For the inverse gaps from a positive odd site $y$ put $x_0=y$.
Then
$$
 x_i=(2^{g_i}x_{i-1}-1)/3=(y-Y_i)/w_i .
$$
Integrality through $j$ is equivalent to $y\equiv Y_j\bmod 3^j$
since reducing gives every shorter congruence. Each integral
inverse is odd and positive. The condition $x_i\le N$ reads
$w_i\ge(y-Y_i)/N$. The model in (1) replaces these thresholds
by one number. It tests every prefix, including the empty one.

## 1. The limit far from the boundary

Write $S_j=\ln w_j$, $h_0=\ln(4/3)$ and
$D(r)=e^{-r}C_{\exp(-r)}$ for $r\ge0$, with $D(r)=0$ for $r<0$.
The means of $S_1$ under $P,P_2$ are $-h_0,\gamma$ respectively.
A word with $j$ gaps is compatible on a cylinder of measure
$3^{-j}$, and $3^{-j}w_j$ is its $P$ probability. Thus $D(r)$
is a sum of densities of $Y_j\bmod 3^j$ under $P$, with uniform
higher digits and word weights
$$
       e^{-r-S_j}1_{\{r+S_i\ge0,\ 0\le i\le j\}} .              \tag{6}
$$
Under $P$, the sum of the laws of $-S_j$ over $j\ge0$ has
bounded mass on every unit interval and its translates at
positive infinity converge locally to Lebesgue measure divided
by $h_0$. This is
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_proof|L13814, proof (9)]]
after multiplying the positions by $\ln2$. In particular (6)
summed in expectation is bounded uniformly, by retaining just
the endpoint and summing a geometric series over unit intervals.

Put $\lambda=E_P e^{S_1/2}<1$ by strict concavity and
$E_P e^{S_1}=1$. Test only the endpoint and the last $k$ steps
back from it, retaining all tests on shorter words. At $j\ge k$
the weight becomes
$$
 e^{-z}1_{\{z\ge M_k\}},\qquad z=r+S_j,\qquad
 M_k=\max_{0\le i\le k}(S_j-S_{j-i}) .
$$
This changes the summed densities by $O(\lambda^k)$ in $L^1$.
Indeed a missed violation $i>k$ steps back requires
$0\le z<S_j-S_{j-i}$. For fixed last $i$ gaps the sum over
preceding lengths, with weight $e^{-z}$ on $z\ge0$, is bounded
by the unit interval estimate at a translated argument. The
suffix sum must be positive, of probability at most $\lambda^i$.

Fix $k$ and let $r\to\infty$. We may restrict to $cr\le j\le Ar$
for sufficiently small $c>0$ and large $A$ in this paragraph.
Indeed on short rows the weight is at most $e^{-r/2}$ except
on $-S_j>r/2$, of exponentially small probability by the
geometric gap moment. On long rows use
$P(S_j\ge-r)\le e^{r/2}\lambda^j$. Both sums tend to zero.

Set $d=\lfloor\sqrt r\rfloor$, $n=j-k$. Retain $H_n$ and the
last $k$ gaps. Replace the trits of $Y_n$ above $d$ through
$j$ by independent uniform ones in this joint law.
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756 (a1), E2]]
with $n$ gaps, $k$ extra digits and exponent five gives cost
$O_k(d^{-5})$ in $L^1$ per row. The last gaps add a translation
by a multiple of $3^n$ determined by those gaps and $H_n$.
It permutes the lifts of each low class. The retained weight
is bounded by one and determined by the retained totals and
gaps. Hence the entire replacement costs $O_k(rd^{-5})=o(1)$.

The low digits are now given by $Y_d$. Restore all rows
$j\ge d+k$ at cost $o(1)$ by the same row bounds. Only now
condition on the first $d$ gaps and the last $k$ gaps. Sum
over the intermediate lengths, integrating independent gaps
with their original law. This gives the renewal integral of
$e^{-z}1_{\{z\ge M_k\}}$ at argument $r+S_d+S'_k$, with
$S'_k$ the last $k$ log increments summed. For fixed terminal
gaps the integral tends in mean to $e^{-M_k}/h_0$. Indeed the
argument tends to infinity in probability. The translated limit
has no atom at the jump and the unit interval bound controls
the tail and gives uniform boundedness. Average over the last
gaps by domination. The mean absolute error bounds the $L^1$
error in the low digit densities, since distributing a mass
uniformly on its cylinder preserves its total mass.

Thus, up to $o(1)$ for fixed $k$ and the earlier
$O(\lambda^k)$, the density is $R_d E_P[e^{-M_k}]/h_0$.
By L13779, $R_d\to R$ in $L^1$. Reversing the last $k$ gaps
gives $M_k$ the law of $\max_{i\le k}S_i$. Let $k\to\infty$
to conclude $D(r)\to KR$ in $L^1$. The maximum is finite
almost surely under $P$ by negative drift, so $K>0$.

## 2. A common bound for all boundaries

Fix $\sigma=1/128$. A record is a word ending at the maximum
of $w_i2^{\sigma H_i}$ over its prefixes. The maximum is unique
by unique factorization after raising to power 128. Include the
empty record. Write $Z(v)$ for the sum of $w_j$ over compatible
records of all lengths. We use
$$
 \begin{aligned}
 D(r)&\ll Z\quad(r\ge0),\qquad KR\ll Z\quad\text{a.e.},\\
 \nu(Z>t)&\ll t^{-2},\qquad
 \int\sum_{g\ne l}(\mathcal L_g Z)(\mathcal L_l Z)\,d\nu<\infty .                 \tag{7}
 \end{aligned}
$$

For the first bound keep only $w_j\ge a=e^{-r}$ and cut at
the maximizing record. For each such prefix of weight $w$ the
remaining gaps have a common ternary target $(v-Y_i)/w$ if
the prefix has length $i$. In fresh notation every positive
prefix of the suffix has $w'_l 2^{\sigma H'_l}<1$, and its
terminal weight is at least $a/w$. Thus $w\ge a$ and suffix
duration is at most $128\log_2(w/a)$. Lift the target to an
arbitrarily large positive odd $z$ with those trits through
the largest possible suffix length. There are finitely many
candidate suffixes. For all of them simultaneously, for large
enough $z$ the strict inequalities imply
$(z-Y'_l)/w'_l>2^{\sigma H'_l}z$ at every positive inverse
date. All intermediate even sites satisfy the corresponding
inequality since halving decreases tilted height. The starts
are at most $zw/a$. Different words give different starts
since a prior visit to $z$ violates strictness. Thus there
are $O(w/a)$ suffixes by
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1),(2)]].
We use throughout the uniform $O(X/z)$ bound for such strict
starts through $X\ge z$. It follows also by differencing the
reciprocal bound on octaves and summing. Multiplying the
suffix count by $a$ proves $D(r)\ll Z$. The $L^1$ limit gives
the same bound for $KR$ by taking a subsequence.

Here are the details permitting this particular tilt in
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_proof|L13779, proof (4), (5), (7) and (8)]].
For dyadic $U>0$, $V\ge1$ let $Z_{U,V}$ restrict the sum to
$U\le w_j<2U$, $V\le1+Y_j/w_j<2V$. The bounds we need are
$$
 \int Z_{U,V}\,d\nu\ll U^{-1}V^{-4},\qquad
 \int Z_{U,V}^3\,d\nu\ll U V^{-2}(1+\ln V)^2.                  \tag{8}
$$
In L13779 (4) take the fourth moment at $P_2$. The contraction
factor is
$$
    \lambda\,3^{(4-1/2)/127}
      =\frac{\sqrt3}{2^{3/2}-1}\,3^{7/254}<1 .
$$
For example $\sqrt3/(2^{3/2}-1)<19/20$ by squaring and
$(20/19)^{254}>3^7$ by the binomial expansion. This is the
only smallness condition in that moment estimate. Indeed
$w_{j-i}/w_j\le3^{i/127}$ at a record and the inverse square
root moment of the last $i$ factors is $\lambda^i$ under $P_2$.
For each such suffix the expected number of visits of the
preceding product to the required factor-two interval is
bounded by summing the same geometric estimate after first
entry. Summing the fourth norms over $i$ bounds the fourth
moment of $1+Y_j/w_j$ on records in the $U$ band, summed over
lengths. Since $3^{-j}w_j^2=P_2(g_1,\ldots,g_j)$ this gives
the first bound of (8). L13779 (5) bounds the conditional
expected sum at lengths $j\ge i$ given the first $i$ trits by
$O(UV(1+\ln V))$. Ordering three lengths and conditioning at
the middle one and then the first proves the second bound.
In particular any fixed subset of the records in a band has third moment
at most a constant times its own first moment times
$U^2V^2(1+\ln V)^2$.

The cube roots in (8) sum over dyadic $V$. Hence summing the
third norms through $U\le t$ costs $O(t^{1/3})$ and summing the
means above $t$ costs $O(1/t)$. Markov gives the tail in (7).
Put $\mathcal L=\sum_g \mathcal L_g$. Removing the first gap from
a record leaves a record. On prepending $g$ the only possible
failure is the test against the empty prefix, in which case
the total multiplier is at most one. Therefore
$$
 \mathcal L Z=Z-1+E,\qquad
 0\le E\le\sum_g \mathcal L_g Z_{\le1/u_g},\qquad
 \|E\|_3\ll\sum_g u_g^{2/3}<\infty ,
$$
where the subscript cuts off the individual multiplier.
For $3/2\le p<2$ we have $\int Z^p\ll(2-p)^{-1}$ and
$\int\sum_g(\mathcal L_g Z)^p=a_p\int Z^p$ with
$a_p=3^{p-1}/(2^p-1)$. Since $a_2=1$, the integral of
$(\mathcal L Z)^p-\sum_g(\mathcal L_g Z)^p$ is bounded by a constant times
$1+\int (1+Z+E)(1+E)$, finite by Hölder. Fatou as $p\uparrow2$
gives the cross sum in (7).

## 3. Stopping the comparison walk

Set $D(\infty)=KR$. For $r\ge0$, including infinity, put
$X_g(r)=\mathcal L_g D(r+\ln u_g)$. Then
$$
 D(r)=e^{-r}+\sum_g X_g(r)
$$
with zero root at infinity. This follows by splitting off the
first gap, and at infinity by $R=\mathcal L R$ in L13779. Define
$$
 \begin{aligned}
 F(r,x)&=e^{2x}\nu(D(r)>e^x),\\
 d(r,x)&=F(r,x)-e^{2x}\sum_g\nu(X_g(r)>e^x).
 \end{aligned}
$$
The function $F$ is bounded by (7) and is zero for $r<0$.
The change of variable on each cylinder has factor $1/3$.
Since $u_g^2/3=3/4^g$,
$$
 F(r,x)=E_2 F(r+S_1,x-S_1)+d(r,x)\qquad(0\le r\le\infty).     \tag{9}
$$

Convolve in $x$ with a continuous nonnegative kernel of
integral one supported in $[-\delta,\delta]$, using bars for
the results. First, $\bar d(r,\cdot)\to\bar d(\infty,\cdot)$
locally uniformly. In fact the $L^1$ convergence from Section 1
also holds for the list $X_g$ with summation over $g$, by
$\int \mathcal L_g f=(u_g/3)\int f$ and $\sum u_g/3=1$. On a bounded
log interval the integral of an absolute tail difference
weighted by $e^{2x}$ is bounded by a constant times the $L^1$
difference of the variables. This follows by putting $t=e^x$
and integrating between the two values. Convolution now gives
the assertion.

Second, the suprema of $|\bar d(r,x)|$ on successive unit
intervals, taken also over all $0\le r\le\infty$, are summable.
To see the uniformity, work at one ternary target. Let $S,M$
be the sum and largest entry of $X_g(r)$, using zero for an
empty list. The absolute indicator discrepancy at threshold
$t$ is bounded by the sum of
$1_{\{M\le t<S+e^{-r}\}}$ and the number of nonleading entries
above $t$, omitting one maximum. By (7) the entries are bounded
by $A_g=c_0 \mathcal L_g Z$ for a common constant $c_0$. Write
$U=\sum A_g$, $V=\max A_g$. Then $S-M\le U-V$, since removing
a largest $X_g$ leaves at most the sum obtained by removing an
index maximizing $A_g$. On a log interval ending at $\ln T$
the first term costs at most $T(1+U-V)$ against $t\,dt$.
It vanishes if $T>e(1+U)$. Summing geometrically costs
$O((1+U)(1+U-V))$. For the other term use the decreasing
rearrangement of $A_g$ from its second entry onwards, which
dominates the corresponding rearranged entries of $X_g(r)$.
Its integrated cost over all intervals is at most $V(U-V)/2$.
These bounds are independent of $r$ and integrable, since
$U(U-V)\le\sum_{g\ne l} A_g A_l$. Thus even the sum of uniform
bounds for the interval integrals of $|d|$ is finite. Convolution
uses only boundedly many adjacent intervals and proves the claim.

For finite $r\ge0$ stop the $P_2$ walk at
$\xi=\inf\{j:r+S_j<0\}$. Subtract the smoothed equation at
infinity from (9) after smoothing and iterate to get
$$
 \begin{aligned}
 \bar F(r,x)-\bar F(\infty,x)
   &=-E_2[1_{\{\xi<\infty\}}\bar F(\infty,x-S_\xi)]\\
   &\quad+E_2\sum_{j<\xi}
       (\bar d(r+S_j,x-S_j)-\bar d(\infty,x-S_j)).
 \end{aligned}                                                  \tag{10}
$$
Indeed at failure the finite-boundary term is zero. On survival
the remainder tends to zero by positive drift, boundedness and
$F(r,x)\le e^{2x}$. The expected visits of $S_j$ to any unit
interval are bounded, since after first entry the probability
of being there $i$ steps later is at most $e^{1/2}\lambda^i$.
Thus the sum is absolutely integrable. As $x\to\infty$ it is
$o(1)$ uniformly in $r$. Outside $|x-S_j|\le M_0$ use the
summable envelope, and inside use $r+S_j\ge x-M_0$ and local
uniform convergence, then let $M_0$ grow.

L13779 (6) gives $\bar F(\infty,x)\to B$. At failure
$x-S_\xi>x$, so the first term of (10) is
$-B P_2(\xi<\infty)+o(1)$ uniformly. This leaves $B s(e^{-r})$
for the smoothed limit. Monotonicity gives
$$
 e^{-4\delta}\bar F(r,x+\delta)\le F(r,x)
                    \le e^{4\delta}\bar F(r,x-\delta).
$$
Letting $\delta\downarrow0$ proves (1). We have $s(1)>0$
since under $P_2$ a sufficiently long initial string of unit
gaps creates a buffer larger than the subsequent downward
excursion with positive probability, by positive drift.
Together with $0<C<\infty$ in L13779 this gives $0<B,A<\infty$.

For a prefix $b$ of length $d$ and weight $w=w_d(b)$, its part
of $a C_a$ vanishes unless $\min_{i\le d}w_i(b)\ge a$. On its
cylinder, of mass $3^{-d}$, it then equals $wD(\ln(w/a))$ at
the remaining Haar target. Its tail times $t^2$ at threshold
$t$ tends to
$$
          B 1_{\{\min_{i\le d}w_i(b)\ge a\}} P_2(b)s(a/w).       \tag{11}
$$
Two distinct prefixes have integrable product of contributions
by (7), changing variables on their common prefix and using
the different children at the first split. For fixed $a,d$
only finitely many words reach depth $d$, since
$H_d\le\theta d-\log_2 a$. Thus the chance of two parts each
exceeding $\eta t$ is $o(t^{-2})$ for fixed $\eta>0$, by the
vanishing integral of the product on this event. There are only
boundedly many earlier nodes. Given $a C_a>t$ the sum outside
a largest part is consequently $o(t)$ in probability. Squeeze
each part at thresholds $(1-\eta)t$ and $t$, then let $\eta$
decrease to zero. Dividing (11) by $B s(a)$ proves the prefix
law, since $3^{-d}w^2=P_2(b)$ and the remaining survival
probability is $s(a/w)$.

## 4. Strict arrivals with a long duration

Let $L=\log_2 N$. A strict arrival at odd $z$ with tilt $\beta$
means an odd start $x\le N$ reaching $z$ at shortcut date $r$
with $T^i x>2^{\beta(r-i)}z$ for $i<r$. We need the following
bounds for each fixed $\beta=\sigma(99/100)^i$, $i\ge0$.
Uniformly in $z\le N$ there are $O_\beta(N/z)$ such starts.
If $\log_2(N/z)\le bL+O(1)$ and $0<b<(2-\theta)c$, the number
using at least $cL$ odd departures is $o(N/z)$ for fixed $b,c$.

At $\beta=\sigma$ the first bound was used in Section 2. For
the second, at length $j$ in odd departures give each arrival
weight $z/x$ at position $\log_2(x/z)$. The measures have bounded
mass uniformly in $j,z$ and from $j$ to $j+1$ differ from
convolution by the law of $g-\theta$ under $P$ by $O(j^{-7})$
against tests bounded by one with Lipschitz constant at most
one. These are (7) and the mass estimate following (8) in
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_proof|L13814]]
with no digit restrictions and the measures on **all** starts
before truncating at $N$. Take $\delta>0$ with
$(1-\delta)(2-\theta)c>b$. Iterate from $\lfloor\delta j\rfloor$
to $j$, with total error $O_\delta(j^{-6})$ since convolution
preserves the test bounds. Use an upper cutoff equal to one
through $\log_2(N/z)$ and decreasing linearly to zero in the
next unit interval. The initial positions are nonnegative.
For $j\ge cL$ the independent sum reaches this cutoff with at
most exponentially small probability by the lower tail of the
geometric sum. Summing gives $o(1)$ in weight, enough since each
retained start has weight at least $z/N$.

Suppose both bounds hold at $\alpha\le\sigma$ and put
$\beta=99\alpha/100$. For a strict $\beta$ arrival split at
the first minimum of $2^{\alpha t}T^t x$ through $z$. Its site
$v$ is odd since halving decreases tilted height. The prefix
is a strict $\alpha$ arrival. The suffix is strict at tilt
$\beta$ with $v\le 2^{\alpha H_j}z$, where $j$ is its odd
length and the gaps are read backwards from $z$. We show
that the sum of $z/v$ over possible suffixes is bounded and
its tail in $j$ exponentially small, uniformly in $z$.

Indeed, with $x_i$ now the inverse sites from $z$, strictness
gives $x_i>2^{\beta H_i}z$, $w_i<2^{-\beta H_i}$ for $i>0$ and
$$
 z/v=w_j\prod_{i=1}^j(1+1/(3x_i))\ll_\beta w_j .
$$
The product is bounded by geometric summation. Hence
$H_j\le a_\alpha j+O_\beta(1)$, $H_i>a_\beta i$ for $i>0$,
where $a_t=\theta/(1-t)$. Put $k=\lfloor\beta j/8\rfloor$,
$p=j-k$. For large $j$,
$$
 H_j-H_p\le a_\alpha k+(a_\alpha-a_\beta)p+O_\beta(1)<1.8k
$$
since $a_\alpha<1.6$ and
$8(a_\alpha-a_\beta)/\beta\le8\theta/(99(1-\sigma)^2)<0.14$.

For a nonnegative $F$ of period $3^k$ with $k\le\beta p/4$,
the sum of $w_p F(x_p)$ over strict $\beta$ prefixes of
length $p\ge1$ is $O_\beta(p\,\operatorname{av} F)$ using
the full period average. In fact at fixed $H_p=u\le10p$
the integers $2^u Y_p$ are distinct. Subtract the last term
$3^{p-1}$, use the binary valuation to read the last gap,
divide by its power of two and repeat, with the total fixing
the first gap. These integers are $O_\beta(2^u)$ since
$Y_p$ is bounded. Each residue of $x_p$ fixes them modulo
$3^{p+k}$. Thus the cost at this total is
$O_\beta(1+3^k w_p)$ times the mean, bounded by strictness.
For $u>10p$ use $\max F\le3^k\operatorname{av} F$ and sum all
word weights. The factor $3^{p+k}P(H_p>10p)$ is exponentially
small by $E_P(4/3)^g=2$.

Apply this bound to the sum of compatible extension weights
of $k$ gaps with total below $1.8k$, ignoring further strict
tests. Its mean is $P(H_k<1.8k)$ by the cylinder identity.
This decays exponentially in $k$, which is proportional to $j$
at fixed tilt. Bounded lengths cost a bounded sum since the
weights at length $j$ sum to $3^j$. This proves the two
suffix estimates, including the empty suffix.

For each $v$ the preceding bound for starts is $O_\alpha(N/v)$.
Sum using $z/v$ to obtain the first assertion at $\beta$.
Suffix lengths at least $\delta L$ cost $o(N/z)$ for any
fixed $\delta>0$. On shorter suffixes the prefix must have
length at least $(c-\delta)L$ to contribute to the second
assertion, and $\log_2(N/v)\le\log_2(N/z)$. Take $\delta$
small enough that $b<(2-\theta)(c-\delta)$. Apply the second
bound at $\alpha$ and sum by the same estimate. This completes
the induction.

## 5. Odd exits through a ternary period

Fix $e$ in (2). Choose $d$ with $e/(1-e)<d<d_*$. Take a
fixed tilt $\beta<\sigma$ from Section 4 small enough, and
$\kappa<1/\theta$ close enough to $1/\theta$, that
$$
 \kappa>0.62,\quad d_*\theta\kappa>e,\quad
 1-H_2(\min((1-\beta)/\theta,\kappa))>d .
$$
Set $k=\lfloor\kappa L\rfloor$. An exit source $y$ satisfies
$y\equiv3\bmod4$ and $(2N-1)/3<y\le N$, conditions also
sufficient. Other odd gaps would not exit. Count first only
the starts reaching it in at most $k$ odd returns before
the exit step. The inverse inequalities at the start of
the proof and $0\le Y_i\le(3/2)^k-1$ show that this count
lies between the versions of $C_a(y)$ through depth $k$ at
$a=y/N$ and $a=y/N-(3/2)^k/N$, respectively. This holds on
each prescribed prefix as well. A valid path cannot have hit
one or repeated before exiting, and different words give
different starts by determinism.

Under Haar measure the mean cost of truncating $C_a$ at $k$
is bounded for $a\ge1/2$ by
$$
 \sum_{j>k}3^{-j}\binom{\lfloor\theta j+1\rfloor}{j}
                      \ll 2^{-d_*\theta k}.                     \tag{12}
$$
Indeed the increasing partial sums of the gaps form a subset
through $\lfloor\theta j+1\rfloor$. Use the binary entropy
bound for the binomial coefficient, with bounded change in
the exponent from rounding. Thus for each fixed $\eta>0$ a
change larger than $\eta m$ costs $o(m^{-2})$ in probability
by Markov, since $m\le N^e$.

On a fixed interval $u<y/N\le v$ within $(2/3,1]$, use the
fixed thresholds $v$ and $u-\eta$ for small $\eta>0$ and
large $N$. The resulting events at depth $k$ depend only on
$y\bmod 3^k$. Each complete block of $4\cdot3^k$ integers
samples each residue once with $y\equiv3\bmod4$. The incomplete
block costs at most one per successful residue, so its relative
cost is $O_{u,v}(3^k/N)=o(1)$ even for rare events. A possible
endpoint at $2/3$ costs at most one label. At fixed threshold
$a$ the tail constant for $C_a$ is $B s(a)/a^2$ by (1), also
for the depth cut by (12) and squeezing at $(1\pm\eta)m$.
For a specified part it is (11) divided by $a^2$. These
functions are bounded and nonincreasing on $[1/2,1]$ for
each fixed prefix. Let $\eta$ tend to zero and refine a fixed
partition. Upper and lower sums converge to the corresponding
integrals with factor $1/4$, also if the functions have jumps.

The same transfer with threshold $1/2$ bounds the number of
labels with two distinct parts each of size at least $\eta m$
by $o(N/m^2)$ using the product estimate of Section 3.
There are only boundedly many prefixes and earlier nodes
at fixed depth. Thus the count, prefix law and concentration
in (2),(3) hold for these truncated groups by the squeeze of
Section 3. All tail arguments allow fixed positive multiples
of $m$, and strict and weak inequalities have the same limits.

## 6. Removing the date restriction

We prove that only $o(N/m^2)$ labels receive $\eta m$ or more
omitted starts, for every fixed $\eta>0$, counting all cycle
starts as omitted. For each path take its first minimum of
$2^{\beta t} T^t x$ through its exit source or over its whole
future for a cycle. In the latter case the minimum exists since
the tilted value tends to infinity. The minimizing site $z$ is
odd, has the same label, and receives $O_\beta(N/z)$ strict
starts by Section 4. Let $s,j$ be the shortcut and odd durations
from $z$ to the source, both infinite on cycles.

Write $h=\lfloor\log_2 z\rfloor$. In each octave at most
$O(2^{(1-d)h})$ possible $z$ have $s\ge h$ or $j>k$.
Indeed if $s\ge h$ all sites through $h$ steps are at least
$2^{(1-\beta)h}$. The forward product formula then requires
at least $(1-\beta)h/\theta-O(1)$ odd departures through $h$,
since the relative correction is
$\exp(O(h2^{-(1-\beta)h}))$. If $s<h$ and $j>k$, the odd
count through $h$ is at least $\kappa h-O(1)$ by continuing
the map. The parity strings of length $h$ occur once each
over this octave. Indeed changing input bit $i$ preserves the
first $i$ bits and changes the next site by an odd number.
Apply the binomial entropy bound with the choice of $d$.
Count one label per such $z$ through $N/m$ and divide the
number of starts above $N/m$ by $\eta m$. The sum over octaves
is $O_\eta((N/m)^{1-d})=o(N/m^2)$ since $e(1+d)<d$.

Otherwise $s<h$ and $j\le k$. Here $h$ tends uniformly to
infinity since $y>N/2$ and $T(v)\le2v$. On every initial
segment of $i\le s$ shortcuts from $z$ the forward multiplier
is at least $2^{-\beta i}\exp(-O(i2^{-(1-\beta)h}))$, strictly
above $2^{-\sigma i}$ for $i>0$ and large $N$. For the inverse
word from $y$ to $z$ these are precisely the comparisons making
it a record at tilt $\sigma$, since the last $i$ factors in
reverse order correspond to this forward segment. Its weight
$w_j\asymp N/z$ by the same product estimate. Thus it receives
$O_\beta(w_j)$ starts.

We can discard records with $w_j>2^{0.06L}$ or $j>0.4L$.
More precisely the sum of these record weights through $k$
exceeds $\eta m$ at only $o(N/m^2)$ labels. To see this,
the first moment above $2^{0.06L}$ under Haar measure is
$O(2^{-0.06L})=o(1/m)$ by (8), since $d_* /(1+d_*)<0.06$.
For the latter numerical inequality use $\theta>19/12$,
$H_2(1/\theta)>H_2(12/19)>18/19$ since
$19^{19}>2^{18}12^{12}7^7$. For the remaining records with $j>0.4L$,
under $P_2$ the mean of $\log_2 w_j$ is
$(\theta-4/3)j>j/4$. The bound $\log_2 w_j\le0.06L$ costs
exponentially little in $j$ by the geometric exponential moment.
Consequently the mean of their weight in each $U$ band is
$o(1/U)$ uniformly, by $3^{-j}w_j=P_2(g_1,\ldots,g_j)/w_j$
and summing over $j>0.4L$. At fixed $V$ the restricted third
moment is $o(U)$ by the last assertion of (8). The cube roots
normalized by $U^{1/3}$ are dominated by a summable series in
dyadic $V$ by (8). Thus the third norm through $U\le m$ is
$o(m^{1/3})$ by geometric summation. Above $m$ the first
moments sum to $o(1/m)$. Markov gives $o(m^{-2})$ in Haar
probability, and the record sum through $k$ has period $3^k$
so complete periods give the claimed bound on labels.

On the remaining records the omitted strict starts have at
least $0.22L-O(1)$ odd departures to $z$ and
$\log_2(N/z)\le0.06L+O(1)$. Since $0.22(2-\theta)>0.06$,
Section 4 gives $o(N/z)=o(w_j)$ such starts per record
uniformly. Their total at a label is at most a factor tending
to zero times its record sum through $k$. Apply (7) and the
same period count. This proves the omitted-label estimate.

Squeezing at $(1\pm\eta)m$ proves the first part of (2) and
(3) for the full groups, including the largest share since
outside the exceptional labels the total added to all parts
is at most $\eta m$. For integer $m$ sum the first part of
(2) at $1\le i\le m$ with weights $2i-1$. The asymptotic is
uniform as $i\to\infty$ in that range by the sequential
statement, and bounded $i$ cost $O(N)$. This proves the
second part of (2) since $\sum_{i\le m}1/i\sim\ln m$.
Rounding gives the real version.

## 7. Components across a range of cutoffs

For $Y\ge1$ write $G_Y(x)$ for the weak component of $x\le Y$
in the shortcut graph cut at $Y$. Each component has a common
terminal cycle or a common exit root, the last vertex before
leaving. This holds along every edge, and paths to the same
root or cycle are connected.

First compare the two counts. Let $O$ be the odd sites of a
component, $U$ those prime to three. Set
$l_z=1+\lfloor\log_2(Y/z)\rfloor$ for $z\in O$. The component
size is $\sum_O l_z$ since initial halvings stay inside.
For $z\in U$ the odd parents with an internal first step are
$(2^g z-1)/3$ for $1\le g\le l_z$ and $2^g z\equiv1\bmod3$.
Indeed their first images are $2^{g-1}z\le Y$ and larger than
the parents. There are at least $\lfloor l_z/2\rfloor$ such
parents, all disjoint as $z$ varies. Hence
$\sum_U l_z\le2|O|+|U|$.

For $y\in O\setminus U$ with internal first step and parent
gap $g$ into $z$, if $g+2\le l_z$ the corresponding parent at
$g+2$ is $4y+1\in U$. This pairing is injective and
$l_y\le l_{4y+1}+3$. Otherwise $y\ge2^g z/4$ gives
$l_y\le l_z-g+2\le3$. An odd exit root has $l_y=1$, since
$T(y)>Y$ implies $y>Y/2$. Thus
$$
 \sum_O l_z\le2\sum_U l_z+3|O\setminus U|\le7|O| .
$$
Taking minima on both sides proves $\ell_n\le L_n\le7\ell_n$.

Let $h(x)$ be the first minimum date of $2^{\sigma i}T^i x$,
$P(x)=T^{h(x)}x$ and $Z(x)=\max_{0\le i\le h(x)}T^i x$ in
this section. A head is a site $z=P(z)$. The minimum exists,
is odd, and is a head by restriction to the suffix. From
[[theory/models_computation/tao_power_rate/L14115_discovery_in_two_blocks_and_polynomial_peaks/_proof|L14115, proof (1),(2)]]
there are constants $\alpha,c>0$ with
$$
 \sum_{z=P(z),\ z>D}1/z\ll D^{-\alpha},\qquad
 \#\{x\le V:\exists i\in[k,h(x)],\ T^i x>V2^{-i/8}\}
                             \ll V e^{-ck}.                     \tag{13}
$$
There are $O(V/z)$ starts through $V$ with head $z$ by
Section 2, summing the strict odd bound at $V/2^i$ over
initial halvings. For heads prime to three there are
$\gg V/z$ odd starts uniformly as $V/z\to\infty$ by L13814 (1).
Strict arrivals are exactly the odd starts with that head,
since the head test supplies the weak inequalities after arrival.

We use the following consequence on one octave. Fix
$0<\eta<1/2$. Except for $O_\eta(X^{1-\delta})$ starts
$x\le2X$ for some $\delta>0$, the size bounds hold
simultaneously for all integer $Y\in[X,2X]$ with $x\le Y$.
$$
 \begin{aligned}
 Y\ge Z(x)&\ \Longrightarrow\ |G_Y(x)|\ge Y^{1-\eta},\\
 Y< Z(x)&\ \Longrightarrow\ |G_Y(x)|\le Y^\eta .
 \end{aligned}                                                  \tag{14}
$$

To prove the first line choose $0<a<\eta/2$, put $V=X^{1-a}$
and $k=\lfloor a\log_2 X\rfloor$. Every start through $V$
stays through $X$ for $k$ steps since $T(v)\le2v$. Beyond
$k$, (13) costs $O(V X^{-b})$ exceptions through the head
for some $b>0$. Take $0<q<\min(b,\eta-a)$. For **every**
head $z\le X^q$ prime to three, at least a constant times
$V/z$ starts through $V$ therefore reach $z$ without exceeding
$X$. This is larger than $(2X)^{1-\eta}$ for large $X$.
The head of $x$ lies in its component when $Y\ge Z(x)$.
By (13) only $O(X^{1-\alpha q})$ inputs through $2X$ have
head above $X^q$. Those with smaller heads divisible by three
cost $O(X^q\log X)$, since only initial halvings can lead to
a multiple of three. This proves the first line.

For the second take $k=\lfloor(\eta/2)\log_2 X\rfloor$,
$l=\lfloor k/1000\rfloor$. If $Y<Z(x)$ the first exit occurs
by $h(x)$, and by $l$ outside $O(X e^{-cl})$ inputs using
(13) at $V=2X$, since $2X2^{-l/8}<X$ eventually. Its root
$v$ exceeds $X/2$. If the component exceeds $Y^\eta$, it
contains a vertex $u$ at depth $k$ from $v$, since indegree
is at most two and all shorter levels have total below $2^k$.
Every site on this path exceeds $X/2^{k+1}>16$ for large $X$.
If $i$ departures are odd, multiplication gives
$$
       (49/16)^i\ge2^k v/u>2^{k-2}.
$$
Thus $i\ge3k/5$ eventually, since $(49/16)^3<2^5$.
The parity bijection on full blocks of $2^k$ bounds the
number of possible $u\le2X$ by $O(X e^{-k/50})$. Here the
fair binomial tail follows from
$E\exp(t(J_k-k/2))=\cosh(t/2)^k\le\exp(kt^2/8)$ at $t=2/5$.
Each $u$ fixes $v$, and at most $2^l$ starts reach a fixed
$v$ in fewer than $l$ steps, over all cuts together. The
result still saves a power. This proves (14).

For later use, we prove convergence in (5) for some $p<1$
at each fixed threshold exponent $t>0$ without using (1).
Give each head $z$ mass $1/z$, all other sites zero. For
$p<1$ sufficiently close to one the sum of the $p$ powers
is finite by (13) and Hölder, since the octave $[U,2U)$
costs $O(U^{1-p-\alpha p})$.

At cutoff $Y$ all starts in one component that leave it
before reaching their head number at most
$2^k+O(Y e^{-ck})$ with $k=\lfloor(\log_2 Y)/2\rfloor$.
The early exits have one common root, the later ones satisfy
the exceptional condition of (13) at $V=Y$. The other starts
have their heads inside, with at most $O(Y/z)$ starts per
head. Thus for some small fixed $0<\eta<\min(t,1/2)$ every
component of size at least $Y^{1-\eta}$ has mass at least a
constant times its size divided by $Y$ for large $Y$.

Partition all positive integers into the current components
and all future singletons. The sum of the $p$ powers of the
masses decreases weakly as the cutoff grows. When two old
masses $u\le v$ are joined, the loss is at least
$u^p+v^p-(u+v)^p\ge(2-2^p)u^p$ by concavity, even after
including the inserted singleton. When $L_n\ge(n-1)^{1-\eta}$
both masses are $\gg L_n/n$ and telescoping suffices.

For $X<n\le2X$ with $n^t\le L_n<(n-1)^{1-\eta}$ the vertices
of a smaller old side all belong to the exceptional set of
(14) at $Y=n-1$. For dyadic integer $X$, these cuts are in
$[X,2X]$. Charge each such vertex once. Each charge at least
doubles its component size, so there are at most $\log_2(2X)$
charges per vertex through $2X$. Since $L_n^p\le L_n$, the
octave costs $O(X^{1-\delta-p}\log X)$, summable over dyadic
$X$ for $p$ close enough to one. This proves the assertion
for $L_n$, hence also for $\ell_n$.

## 8. Two old sides at one insertion

It suffices to work on any fixed interval
$uX<n\le vX$, $1\le u<v\le2$. An odd insertion has no smaller
successor. Every insertion has at most one smaller predecessor.
Thus two old neighbors require $n=6r+2$, with
$$
        x=n/2=3r+1,\qquad y=(2n-1)/3=4r+1 .
$$
We can ignore $n=2$. Since $T(y)=n$, the component of $y$ is
its inverse tree in the old cut. Let $k=\lfloor(\log_2 X)/10\rfloor$.
Except at $O(X e^{-k/50})$ insertions this tree has depth
less than $k$. Indeed the depth argument in Section 7 applies
with $v$ there replaced by $y>X/2$. Each depth $k$ vertex
fixes $y$ and hence $n$.

**The tree at $y$.** Count its odd vertices by $C_1(y)$
truncated to $H_j<k$. To justify this, a reverse gap ending
at odd $z$ fits exactly if $(3z+1)/2<n$, equivalently $z<y$.
This tests the largest intermediate site, including the
target of the gap. For every nonempty prefix with $H_i<k$
the multiplier cannot equal one. If $w_i>1$ then
$(y-Y_i)/w_i<y$. If $w_i<1$, then
$$
   y(1-w_i)\ge y2^{-k}>(3/2)^k>Y_i
$$
for large $X$. The site exceeds $y$ in this case. This proves
the exact test outside the depth exception.

Under Haar measure the truncation changes the count with
probability $O(e^{-c'k})$ for some $c'>0$. A discarded word
has $j\ge k/\theta$ and $H_j\le\theta j$. Its cylinder mass
$3^{-j}$ is at most its $P$ probability on this event. Sum
the geometric lower tail since $E_P g=2>\theta$. The truncated
event depends only on $y\bmod 3^k$.

**The tree or cycle at $x$.** Test $T^i x<2x$ for $1\le i\le k$.
This is exactly $3^{J_i}2^{-i}<2$ on its parity string for
large $X$. Indeed the affine addition is between zero and
$(3/2)^i-1$ by induction, while the homogeneous separation
from $2x$ is at least $x2^{-k}$. The fair probability $\rho_k$
of passing tends to $\rho$. This limit is positive by negative
log drift and a sufficiently long initial string of zeros,
as in the proof of $s(1)>0$. In particular the supremum of
the fair multipliers is attained almost surely.

Except for $O(X^{1-\delta})$ insertions for some $\delta>0$,
passing implies $Z(x)\le n-1$ in the notation of Section 7.
Apply (13) with $V=2X$ and the present $k$ for later dates
through the minimum. Use (14) with $\eta=1/4$ to obtain at
least $(n-1)^{3/4}$ old vertices in the component of $x$,
outside another power saving. If $n-1<X$ use (14) at scale
$X/2$ as well. These costs apply since $x$ determines $n$.
The odd count is at least a seventh of this and exceeds the
entire tree at $y$, of size below $2^k$ outside its depth
exception. Thus the components differ and $\ell_n$ equals the
truncated count whenever the binary test passes, up to the
indicated exceptions.

The pair of residues $x\bmod2^k$, $y\bmod3^k$ runs through
all possibilities once per $6^k$ consecutive values of $r$.
This follows from the two affine formulas and coprimality.
Hence the number with $\ell_n\ge m$ passing the binary test is
$$
       \frac{(v-u)X}{6}\rho_k\,\nu(C_1\ge m)
           +O(6^k+X^{1-\delta'})
$$
for some $\delta'>0$, absorbing the Haar truncation. Choose
$\tau>0$ so small that all these errors and $Xe^{-k/50}$
are $o(X/m^2)$ when $m\le X^\tau$. By (1) the main term is
asymptotic to $(v-u)K_0 X/m^2$.

**Failures of the binary test.** Fix a large integer $l$.
If the first exit from $x$ occurs at date $j\le l$, put
$z=T^{j-1}x$. It is odd and $z\ge y$. Equality precludes
a merger, since $x$ then reaches $y$ in the old cut. For
$z>y$ the two old trees have depth below $k$ outside
$O_l(X e^{-k/50})$ insertions by the same argument, since each
possible $z$ determines at most $2^{j-1}$ possible $x$.

In the enlarged cut both trees exit at $z$, via
$y\to n\to x$ on the $y$ side. All odd sites before $z$ on
these paths have successor at most $n$, hence are at most
$y<z$. The argument using $y(1-w_i)$ above now applies with
$z$ and $b=k+l+1$ in place of $y$ and $k$. It places every old
odd vertex in $C_1(z)$ truncated to $H_i\le b$. Distinct
vertices give different words. The path from $y$ to $z$
gives a nonempty inverse prefix $p$ fixed by $j$ and the
length $j$ parity word at $x$. Every odd vertex on the $y$
side extends $p$, including $y$ itself. No vertex on the $x$
side does, since that would put $y$ on its old path.

Under Haar measure the event that both the part extending
$p$ and its complement in $C_1$ reach size $m$ has probability
$o(m^{-2})$. Indeed the complement consists of boundedly many
shorter nodes and finitely many other parts at depth $|p|$.
Apply the integrable product estimate after (11). The same
bound holds for the truncated event by inclusion. For a fixed
length $j$ parity word at $x$, the indices $r$ lie in one
class modulo $2^j$. A step of $2^j$ in $r$ increases $z$ by
$2\cdot3^{i+1}$ where $i=J_{j-1}(x)$. Thus each complete
block of $3^b$ such indices samples the event with frequency
at most $3^{i+1}$ times Haar, and the incomplete block costs
$O(3^b)$. Summing over fixed $l$ gives
$o_l(X/m^2)+O_l(3^k+Xe^{-k/50})$.

For $l<j\le k$ retain only the necessary size at $y$ and
the binary event. By the full period argument the contribution
is at most
$$
      O((\rho_l-\rho)X/m^2)+o(X/m^2)
$$
with absolute implied constant in the first term. First let
$X$ tend to infinity and then $l$ tend to infinity. This
proves the odd equivalent in (4) with factor $v-u$ on the
chosen interval. The comparison in Section 7 gives the other
estimate in (4).

## 9. The power threshold

Fix $0<t<\tau$ and use Section 7 to choose $p_0<1$ giving
convergence for threshold $n^t$. Take $\epsilon<t$ so small
that $p_*=(1-2\epsilon)/(1-\epsilon)>p_0$. Then for $p\ge p_*$
the part above $n^t$ is summable. For $p_*\le p<1$ split the
remaining sizes on $X<n\le2X$ into doubling intervals starting
at $X^\epsilon$. By (4) the cost is at most
$$
   O\big(X^{1-p+(p-2)\epsilon}\big)
          \sum_{i\ge0}2^{(p-2)i}.
$$
The upper tail estimate is uniform in these bins by the
sequential form of (4), since $(2X)^t<X^\tau$ eventually.
The exponent of $X$ is negative for $p>p_*$. Sum over dyadic
octaves, extending to $p\ge1$ by monotonicity. Conversely
(4) at $m=(2X)^\epsilon$ gives a lower bound of order
$X^{1-p+(p-2)\epsilon}$ for the entire octave for any $p>0$.
This proves divergence below the threshold and logarithmic
order at equality for either choice.

For odd counts at $p=p_*$ give each pair
$(u,v)=(n/X,\ell_n/X^\epsilon)$ mass $X^{2\epsilon-1}$.
On bounded rectangles in $1<u\le2,\ v\ge1$ the subinterval
estimate of Section 8 gives convergence to
$2K_0\,du\,dv/v^3$ by differencing tails. Since
$1-2\epsilon+p(\epsilon-1)=0$, the desired octave contribution
integrates $(v/u)^p$ over $v\ge u^\epsilon$ against these
measures. The boundary has zero limiting area, so approximation
by rectangles works on bounded ranges. The part with $v>M$
below $\ell_n=n^t$ costs $O(M^{p-2})$ by the same geometric
sum. The part above this threshold tends to zero by convergence
at $p_0$. Thus the octave limit equals
$$
    2K_0\int_1^2 u^{-p}\int_{u^\epsilon}^\infty v^{p-3}\,dv\,du
                        =\frac{2K_0\ln 2}{2-p}.
$$
Summing complete octaves and bounding the last partial one
by a full octave proves the equivalent in (5).
