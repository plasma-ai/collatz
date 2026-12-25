---
name: theory/models_computation/tao_power_rate/L14525_critical_component_allocation/_proof
desc: |
  Compare the weighted sum and the count on the same inverse
  tree. Control their signed difference at the scale of rare
  exits, then identify the larger component on each selected
  progression before summing powers.
tags: []
sources: []
created: 2026-12-24T03:49:14Z
updated: 2026-12-24T03:49:14Z
---

# theory/models_computation/tao_power_rate/L14525_critical_component_allocation/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L14525_critical_component_allocation/_index|L14525]].
The count in L14398 concerns odd starts. First we compare this
count with a weighted sum at a ternary target. Then we pass
the comparison to the shortcut graph. To allocate the excess
we also follow the paths after exit.

## 1. Comparing weights and counts

Fix a bounded Lipschitz test $f$ and write $c_f=I_f/(hK)$,
$S_i=\ln w_i$. At $v$ in the ternary integers sum over words
of lengths $0\le j\le n$ satisfying
$$
          Y_j\equiv v\bmod 3^j,\qquad r+S_i\ge0
                                   \quad(0\le i\le j).
$$
Use a star for this restriction, including the empty word when
allowed. For $r\ge0$ and nonnegative integers $n,b$ put
$$
 \begin{aligned}
 D_n(r)&=e^{-r}\sum{}^*1,\\
 W_{n,b}(r)&=\frac1L\sum{}^*w_j
                f\left(\frac{r+S_j}L,\frac{b+j}L\right),\\
 V_{n,b}(r)&=W_{n,b}(r)-c_fD_n(r).
 \end{aligned}
$$
All three functions vanish at $n<0$ or $r<0$. For every fixed
$r_0<\infty$, $\epsilon>0$, we will show uniformly for
$0\le r\le r_0$, $n\ge14L$,
$$
                 \nu(|V_{n,0}(r)|>\epsilon t)=o(t^{-2}).        \tag{5}
$$

A word of length $j$ is compatible on a set of measure $3^{-j}$,
and $3^{-j}w_j$ is its $P$ probability. On a retained word
$e^{-r}\le w_j$. Thus reducing $n$ to at most $\lceil100L\rceil$
changes the variables in (5) by $o(t^{-1})$ in $L^1(\nu)$,
since
$$
 \sum_{j>100L}P(S_j\ge-r)\le
 e^{r_0/2}\sum_{j>100L}\rho^j,\qquad
 \rho=E_P e^{S_1/2}=\frac{\sqrt3}{2^{3/2}-1}<\frac{19}{20}.
$$
Markov's inequality allows this reduction. Keep the cap in
the rest of the comparison argument.

**An interior starting point.** Along every sequence with
$r/L\to1$, $b/L\to1/\gamma$ and $5L\le n\le\lceil100L\rceil$,
$$
              D_n(r)\to KR,\qquad W_{n,b}(r)\to R I_f/h
                        \quad\text{in }L^1(\nu).                \tag{6}
$$
Indeed the infinite count with its factor $e^{-r}$ tends to
$KR$ by [[theory/models_computation/tao_power_rate/L14398_odd_exit_groups_and_merger_sizes/_index|L14398 (1)]]. Its omitted mean is bounded by
$\sum_{j>5L} P(S_j\ge-r)=o(1)$. Use a small fixed $u>0$ with
$5\ln E_P e^{uS_1}<-u$, possible since $E_P S_1=-h$ and $5h>1$.

For the second limit replace the length $j$ sum before division
by $L$ by
$$
              R_j\,\mathbf1_{\{hj<L\}}
                 f(1-hj/L,1/\gamma+j/L).
$$
The integrated absolute error is bounded by the $P$ expectation
of the absolute change in the test including its indicator.
By the strong law $\max_{i\le101L}|S_i+hi|/L\to0$ in probability.
For $hj\le(1-\delta)L$ the whole prefix then passes with
probability tending to one, and for $hj\ge(1+\delta)L$ the
last test fails with probability tending to one, uniformly
at every fixed $\delta>0$. The intervening rows cost
$O_f(\delta+1/L)$ after division by $L$. Send $\delta$ to
zero. Use $R_j\to R$ in $L^1$ from
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779 (a)]] and integrate in $j/L$. The substitution
$u=1-hj/L$ gives (6), hence $V_{n,b}(r)\to0$ in this regime.

**A common bound.** With $\sigma=1/128$, call a word a record
when $2^{\sigma H_i}w_i$ attains its maximum over the prefixes
at the end. Include the empty word. Let $Z(v)$ sum the $w_j$
of compatible records over all lengths. Put $u_g=3/2^g$ and
$$
 \mathcal L_g F(v)=
 \begin{cases}
 u_g F((2^g v-1)/3)&2^g v\equiv1\bmod3,\\
 0&\text{otherwise}.
 \end{cases}
$$
We use [[theory/models_computation/tao_power_rate/L14398_odd_exit_groups_and_merger_sizes/_proof|L14398, proof (7)]] in the form
$$
 D_n(r)\ll Z,\qquad \nu(Z>s)\ll s^{-2},\qquad
 \int\sum_{g\ne l}(\mathcal L_g Z)(\mathcal L_l Z)\,d\nu<\infty. \tag{7}
$$
Also $R_j\ll Z$ uniformly by
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_proof|L13779, proof (2),(3)]]. Its bound for the suffix
after a record applies at this tilt since
$6\cdot3^{\sigma/4}(3/4)^{10}<1$. Each weighted row is bounded
in absolute value by $\|f\|_\infty R_j$ before division by $L$.
Hence $|V_{n,b}(r)|\ll_f Z$ for all capped $n$, uniformly in
$r,b$.

## 2. A signed tail estimate

For $r,n\ge0$ splitting off the first gap gives
$$
 V_{n,b}(r)=L^{-1}f(r/L,b/L)-c_f e^{-r}+\sum_{g\ge1} X_g,\qquad
 X_g=\mathcal L_g V_{n-1,b+1}(r+\ln u_g).
$$
Indeed the new target is $(2^g v-1)/3$ and the factor $u_g$
applies to the weighted sum and to the normalized count alike.
Set
$$
 \begin{aligned}
 F_{n,b}(r,x)&=e^{2x}\nu(|V_{n,b}(r)|>e^x),\\
 d_{n,b}(r,x)&=F_{n,b}(r,x)-e^{2x}\sum_g\nu(|X_g|>e^x).
 \end{aligned}
$$
Conditionally on the first trit required by $g$, the new target
has law $\nu$. Since $u_g^2/3=3/4^g$ this gives
$$
 F_{n,b}(r,x)=d_{n,b}(r,x)
       +E_2 F_{n-1,b+1}(r+S_1,x-S_1),                           \tag{8}
$$
where $E_2$ denotes expectation under $P_2$. Convolve in $x$
with a continuous nonnegative kernel of integral one supported
in $[-1,1]$, writing bars for the results. The parameter $L$
stays fixed in (8) and in the convolution.

On compact $x$ intervals $\bar d_{n,b}(r,x)\to0$ when
$r/L\to1$, $b/L\to1/\gamma$ and $n\ge6L$ under the cap.
Indeed (6) gives $L^1$ convergence to zero for the parent
and for each fixed child. To sum over the children use
$\int\mathcal L_g Z\,d\nu=2^{-g}\int Z\,d\nu$ and (7).

For the iteration we need a summable bound over unit intervals
of $x$, uniform in all the parameters. We verify it for the
signed sum. At one target choose fixed majorants
$A_g=C_f\mathcal L_g Z\ge |X_g|$ as above and put
$$
          U=\sum_g A_g,\qquad M=\max_g A_g,\qquad
          m=\max_g |X_g|.
$$
These sums are finite almost everywhere by (7) and the
integrals just computed. If $C'$ bounds the root term then
$$
             \big||V_{n,b}(r)|-m\big|\le C'+U-M.
$$
Removing the largest absolute child leaves at most the sum
obtained by removing an index maximizing $A_g$.

On a unit log interval ending at $\ln T$, integration of
the absolute indicator difference between $|V_{n,b}(r)|$
and $m$ against $e^{2x}\,dx=s\,ds$, $s=e^x$, costs at most
$T(C'+U-M)$. It costs zero for $T>\exp(1)(C'+U)$.
Sum over integer log endpoints
to get $O((C'+U)(C'+U-M))$. For the nonleading children
bound the ordered absolute values from the second on by
the corresponding ordered $A_g$. The integral of the resulting
tail count over all intervals is at most $M(U-M)/2$.
These majorants are integrable since
$U(U-M)\le\sum_{g\ne l} A_g A_l$. This bounds the interval
integrals of $|d_{n,b}|$ by a common summable sequence.
Convolution uses only adjacent intervals, so the same holds
for the suprema of $|\bar d_{n,b}|$.

Iterate (8) after smoothing, starting with $b=0$ and
$0\le r\le r_0$. The walk stops if $r+S_j<0$ or $j>n$,
with zero remainder. At $x=L+O(1)$ the terms with
$|x-S_j|$ large cost uniformly little by the summable bound.
Indeed after first entry into any unit interval the chance
of a visit there $i$ steps later is at most
$\exp(1/2)\rho^i$, since $E_2 e^{-S_1/2}=\rho$.
This bounds the expected visits uniformly in the interval.

For bounded $|x-S_j|$ the expected number of visits with
$|j-L/\gamma|>L^{3/4}$ tends to zero. In fact $E_2 S_1=\gamma$
and $\ln E_2 e^{u(S_1-\gamma)}=O(u^2)$ near zero. Taking
$u$ of either sign with magnitude a sufficiently small constant
times $L^{-1/4}$ gives $O(\exp(-c\sqrt L))$ per such date
among at most $101L$ dates. Otherwise $(r+S_j)/L\to1$,
$j/L\to1/\gamma$ and $n-j\ge6L$ since $n\ge14L$ and
$1/\gamma<6$. Thus $\bar d_{n-j,j}(r+S_j,x-S_j)$ tends
uniformly to zero on these visits. The occupation bound gives
$\bar F_{n,0}(r,L+O(1))\to0$. Monotonicity of the unscaled
tail gives $F_{n,0}(r,x)\le\exp(4)\bar F_{n,0}(r,x-1)$.
Take $x=L+\ln\epsilon$ and undo the cap to prove (5).

## 3. The two cuts and the finite depth

Recall $N=\lfloor(2B-1)/3\rfloor$. An odd $x\le N$ has
$Tx\le B$. If its next odd site exceeds $N$ the gap must be
one, since a further halving gives at most $B/2\le N$ for
large $B$. Every odd $y\in(N,B]$ exits on its next step.
It has no even parent inside since $2y>B$, and at most one
odd parent. Thus nonsingleton exits correspond exactly to
the odd exit groups of L14398 through $N$. Each consists of
an odd group with last odd site $z\le N$, all the available
initial doublings of its members through $B$, and $y=Tz$.
An unmatched $y$ gives a singleton. For internal cycles the
odd groups and their initial doublings give the whole component,
including for the omitted component of one. This description
uses the fact that paths along a retained edge have the same
last site or cycle, and paths to that site or cycle are connected.

Write $l=\log_2 N$. Choose $e<e'<\eta/(1+\eta)$ so fixed
multiples of $t$ are at most $N^{e'}$ eventually. Use
[[theory/models_computation/tao_power_rate/L14398_odd_exit_groups_and_merger_sizes/_proof|L14398, proof §§4 to 6]]
with this $e'$. Explicitly take $e'/(1-e')<d<\eta$,
$\beta=\sigma(99/100)^i$ for a sufficiently large fixed
integer $i$ and $\kappa<1/\theta$ sufficiently close to
$1/\theta$ that
$$
 \kappa>0.62,\qquad \eta\theta\kappa>e',\qquad
       1-H_2(\min((1-\beta)/\theta,\kappa))>d .
$$
Put $k=\lfloor\kappa l\rfloor$. Since $\eta/(1+\eta)<0.06$
as in L14398 §6, we have $k\ge14L$ eventually. Also
$3^k=o(N)$.

The possible $z$ are precisely $z\equiv3\bmod4$ with
$(2N-1)/3<z\le N$. First keep only odd starts reaching $z$
in at most $k$ odd returns before the step to $y$. Write
$a=z/N$. At depth $j$ the starts are
$$
              x_j=(z-Y_j)/w_j .
$$
Reading the gaps backwards gives this identity and integrality
throughout exactly when $z\equiv Y_j\bmod3^j$. Each integral
inverse is positive and odd. The path stays inside the odd cut
if $w_i\ge(z-Y_i)/N$ at every prefix. It cannot repeat or
hit one before reaching this exit. Consequently we count each
start once. We have $0\le Y_i\le(3/2)^k-1=o(N)$ through $k$.
Thus the actual word set lies between the two fixed-barrier
sets at $a$ and $a-(3/2)^k/N$. Also
$$
      N/x_j=(1+o(1))w_j/a,\qquad
      \ln(N/x_j)=S_j-\ln a+o(1)
$$
uniformly on the retained words.

Let $m^{(k)}(z)$ be their count. For every fixed $\epsilon>0$,
outside $o(N/t^2)$ such $z$,
$$
 \left|\frac1L\sum_{\text{retained}}\frac N{x_j}
        f\left(\frac{\ln(N/x_j)}L,\frac jL\right)
          -c_f m^{(k)}(z)\right|\le\epsilon t .                 \tag{9}
$$
We give the transfer in detail because the error required
here is relative to a vanishing selection probability.

For fixed $a_0\in[1/2,1]$ the count $C^{(k)}_{a_0}$ with
barrier $a_0$ through depth $k$ has, for fixed $u>0$,
$$
 t^2\nu(C^{(k)}_{a_0}\ge ut)\longrightarrow
             \frac{K^2 A_0 s(a_0)}{a_0^2 u^2}.                 \tag{10}
$$
Use L14398 (1) and its proof (12). The omitted mean is
$O(2^{-\eta\theta k})=o(1/t)$, so one can squeeze at
$(u\pm\delta)t$ and send $\delta$ to zero. This also handles
strict inequalities. For this barrier the weighted sum
$W_{k,0}(-\ln a_0)$ differs from $c_f a_0 C^{(k)}_{a_0}$
by at most $\delta t$ outside Haar measure $o(t^{-2})$
by (5).

Each of these events depends only on the first $k$ trits.
On any fixed interval $u_1<z/N\le u_2$ in $(2/3,1]$,
each trit class with $z\equiv3\bmod4$ has size
$(u_2-u_1)N/(4\cdot3^k)+O(1)$. Hence on **any** union
of classes the relative rounding error is $O_{u_1,u_2}(3^k/N)$.
An endpoint outside the partition costs at most one site.

Partition $[2/3,1]$ into such intervals. On each take the
barriers $u_2$ and $u_1-\delta$ with a small fixed padding
$\delta>0$. The two counts bound $m^{(k)}(z)$ from below
and above for large $N$. Restrict the larger count to at most
$Mt$ at cost $O(M^{-2}N/t^2)$ by (10), summed over the
partition in the limit. If the counts still differ by more than
$\epsilon t$, some positive threshold on a fixed grid of spacing
less than $\epsilon t/2$ through $Mt$ lies between them.
At each threshold the cost is the difference of nested tail
counts. After scaling by $t^2/N$ and taking the limit in (10),
the error is a fixed multiple of the difference of the padded
upper and lower sums for the decreasing function $s(a_0)/a_0^2$.
With mesh $\Delta$, a point $v$ of its variation contributes
only on intervals with $u_1-\delta\le v\le u_2$. These disjoint
intervals lie in $[v-\Delta,v+\delta+\Delta]$. Thus the difference
is bounded by $(2\Delta+\delta)$ times the total variation,
including jumps. Send the padding to zero and then refine.

For $f\ge0$ apply these same word inclusions to the weighted
sums. Replacing $-\ln a$ in the test by either endpoint value
costs $O_f(1/L)$ times the upper weighted sum for $f=1$,
which is $O(Mt)$ off the exceptions just described. The
uniform errors in $N/x_j$ and its logarithm cost $o(Mt)$.
The two comparison terms after dividing by $a$ carry factors
$a_0/a$ differing from one by at most a constant times the
mesh plus the padding. Taking all intermediate tolerances
arbitrarily small at fixed $M$ and finally $M\to\infty$
proves (9). Split a signed test into its positive and negative
parts.

## 4. Removing the depth restriction

Among odd starts through $N$ outside the group of one, call
a start omitted when it takes more than $k$ odd returns to
reach $z$ or belongs to an internal cycle group.
For each fixed $\epsilon>0$,
$$
       \sum_{x\in G\text{ omitted}} N/x\le\epsilon tL
             \quad\text{outside }o(N/t^2)\text{ groups}.        \tag{11}
$$
The unweighted error from L14398 §6 alone would not imply (11).

For each start $x$ minimize $2^{\beta i}T^i x$ through $z$
or over the whole future for an internal cycle. Use the first
minimum and denote its site by $v$. This odd site fixes the
group. A strict arrival at $v$ in $s$ shortcut steps has
$T^j x>2^{\beta(s-j)}v$ for $0\le j<s$. By L14398 §4 there
are $O_\beta(V/v)$ odd strict arrivals through any $V\ge v$.
Partial summation gives charge $O_\beta((N/v)\ln(2N/v))$
at each $v$.

**Exceptional sites.** If the suffix from $v$ to $z$ uses
at least $\lfloor\log_2 v\rfloor$ shortcuts or more than $k$
odd departures, count $v$ as exceptional. Include the cycle
case here. By L14398 §6 there are $O(V^{1-d})$ such sites
in an octave $[V,2V)$. Count one label per site through $N/t$.
Above $N/t$ use $\ln(2N/v)\ll L$, sum the charges over
octaves and divide by $\epsilon tL$. Together the two costs
are
$$
          O_\epsilon((N/t)^{1-d})=o(N/t^2)
$$
by $e'(1+d)<d$.

**Records.** For every other $v$ the reverse word from $z$
to $v$ is a record at tilt $\sigma$, with $j\le k$ and
$w_j\asymp N/v$, by L14398 §6. Write $Z^{(k)}$ for $Z$
truncated to lengths through $k$. It has period $3^k$,
so (7) bounds the number of labels with $Z^{(k)}(z)>t^2$
by $O(N/t^4)$. This transfer uses only the truncated sum.
On all remaining labels each record therefore costs $O(Lw_j)$
in charge. L14398 §6 shows that the sum of record weights
through $k$ with
$$
                w_j>N^{0.06}\quad\text{or}\quad j>0.4l
$$
exceeds any fixed multiple of $t$ at only $o(N/t^2)$ labels.
Hence those records satisfy the desired estimate.

For the remaining records, $v\gg N^{0.94}$ and an omitted
start requires at least $0.22l-O(1)$ odd departures before
$v$. Uniformly for $v\le V\le N$,
$$
       \log_2(V/v)\le0.065\log_2 V+O(1),\qquad
              0.065<0.21(2-\theta).
$$
Thus L14398 §4 with size $\lfloor V\rfloor$ gives $o(V/v)$
such arrivals, since they need at least $0.21\log_2 V$
odd departures. Partial summation now gives
$o((N/v)\ln(2N/v))=o(Lw_j)$ uniformly per record.
Sum over records at $z$ to get $o(L)Z^{(k)}(z)$ and use
(7) with the period count once more. This proves (11).

**Initial halvings.** By L14398 §6 the omitted count is at most
$\epsilon t$ outside $o(N/t^2)$ groups. Also by L14398 (2)
the number with $m_G>Mt$ is $O(M^{-2}N/t^2)$ in the limit.
For an exit, the vertices $2^i x$ through $B$ over each odd
$x\le N$ in its group contribute $2/x+O(1/B)$ together.
Their first test coordinate differs from $\ln(N/x)/L$
by $O((1+i)/L)$. The second changes from $j/L$ to
$(j+1)/L$ since the path continues from $z$ to $y$.
The departure from $y$ is excluded. The vertex $y$ itself
contributes $O(1/B)$ to the mass.

Using $\sum_{i\ge0}(1+i)2^{-i}<\infty$, the total change
from the test arguments after multiplying the sum by $B/L$
is $O_f(1/L)$ times the corresponding normalized sum for
$f=1$. That sum is $O(Mt)$ by (9),(11) on the retained labels.
The missing tails of the doublings cost $O_f(m_G/L)$.
Since $2B/N\to3$, we obtain, for every fixed $\epsilon>0$,
outside $o(B/t^2)$ exit groups,
$$
 \left|\frac B L\sum_{x\in G}\frac1x
      f\left(\frac{\ln(B/x)}L,\frac{j_G(x)}L\right)
            -D m_G I_f\right|\le\epsilon t.                    \tag{12}
$$
Here again take the limit first at fixed $M$ and then let
$M$ grow. A singleton exit cannot qualify in (1). Internal
cycle groups qualifying in (1) number $o(B/t^2)$ by (11)
with small enough tolerance and the factor at most two from
initial halvings.

Apply (12) for $f=1$ and squeeze the odd count at
$(1\pm\epsilon)t/D$ using L14398 (2). This proves (1) since
$A N D^2/t^2\sim H B/t^2$. On a selected exit, $Bw_G/L\ge t$,
so outside the exceptions $Dm_G\ge(1-\epsilon)t$.
Divide (12) by the corresponding mass and use the estimate
for $f=1$ again. This proves (2), with weak convergence in
probability by a countable family of bounded Lipschitz tests
determining weak convergence.

## 5. The label of a selected exit

First suppose $Y\ge B^4$, including $Y=\infty$. We show
that the law of $c_Y(G)$ on the uniform sample in (2)
tends to $(d_z)_{z\ge1}$ in total
variation, uniformly in $Y$. We use L13794 for the full range
of $e$. A second argument works for all sufficiently small $e$.

By (12) for $f=1$ and continuity of the limiting count at
$t/D$ on the scale of $t$, we can select instead by
$m_G\ge t/D$ up to a symmetric difference of $o(B/t^2)$
exits. Indeed a fixed relative strip about the threshold
costs its relative width times $O(B/t^2)$ in the limit.
The omitted count estimate of L14398 §6 gives the same
replacement by $m^{(k)}(z)\ge t/D$. On a fixed partition
as in §3, the two barrier tests at threshold $t/D$ now give
inner and outer selections by trit classes in each interval.
By (10) their difference divided by $B/t^2$ has arbitrarily
small upper limit as the padding and mesh shrink. It suffices
to establish the label law uniformly on each individual class
for a fixed partition. The errors are then weighted by the
sizes of just the selected classes.

Write $z=4u+3$, so $Tz=6u+5$ and $T^2z=9u+8$. Each class
becomes one progression modulo $3^{k+2}$ in an interval of
length $X\asymp B$ below $2B$. Take the interval obtained by
applying the affine formula at both endpoints. Since
$\kappa\theta<1$ we have $3^{k+2}\le X^\zeta$ for some
fixed $\zeta<1$ eventually. From these images compare the
endpoint after $a=\lceil5\log_2 B\rceil$ more steps with
the endpoint from the unrestricted interval.
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_index|L13794 (1)]] gives $o(1)$ total variation uniformly
in the class. Indeed $5(1-\theta/2)>1$, so the required
margin above $\log_2(3^{k+2})/(1-\theta/2)$ is available.
All paths through those dates fit in $[1,B^4]$ for large $B$
since
$$
             T^i x+1\le(3/2)^i(x+1),\qquad
                         1+5\log_2(3/2)<4 .
$$
In particular the label of the endpoint in any of the
larger graphs is the label of its start, including that of
the original exit in the progression sample.

For unrestricted starts in the image interval let $P(x)$
denote the site of the first minimum of $2^{j/128}T^j x$,
$j\ge0$, and $\tau(x)$ its date. The law of $P(x)$ tends to $\pi$ in
total variation by [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a)]], subtracting at
the two ends of the interval. By
[[theory/models_computation/tao_power_rate/L14115_discovery_in_two_blocks_and_polynomial_peaks/_proof|L14115, proof (2)]], for some $c>0$,
$$
 \#\{x\le2B:\exists j\in[\lfloor\log_2 B\rfloor,\tau(x)],
                      \ T^j x>2B\,2^{-j/8}\}\ll B^{1-c}.
$$
Earlier dates fit in $[1,B^4]$ deterministically. Thus the
start and its minimizing site have the same larger label
outside a vanishing fraction of the unrestricted interval.
For any fixed finite list of sites their labels equal their
full component minima at all sufficiently large cutoffs,
by finite connecting paths. Exhaust $\pi$ by such lists.
By L13778 (b) its image under full component minima is
$(d_z)_{z\ge1}$, a probability. This proves the label law.

**The smaller range.** For small enough $e$ use
$k'=\lceil100L\rceil\le k$ in the barrier selections.
Indeed by the estimate before (6), for either fixed barrier
the count difference through $k$ and $k'$ exceeds any fixed
multiple of $t$ on Haar measure $o(t^{-2})$. Transfer this
event at depth $k$ and use a relative strip as above. Take
$100e\ln 2$ strictly below both $0.6$ and the digit constant
in [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]].
For each fixed fertile head $v$ (that is, $P(v)=v$,
$3\nmid v$), odd starts with $P(z)=v$ are exactly the strict
arrivals there at tilt $1/128$. L13814 (1) with one further
binary digit beyond oddness and $k'$ trits, differenced at the
ends of a root interval, gives conditional frequency
$2b_v/v+o(1)=\pi(v)+o(1)$ in each class of $z$. Indeed the
class count has main term its interval length divided by
$4\cdot3^{k'}$, while the strict arrivals have main term
that length times $b_v/(2\cdot3^{k'}v)$. These limits exhaust
one by L13778 (a). Taking also $2e<c$ makes the preceding
peak exception $o(B/t^2)$ over **all** roots together.
Finite connections as before give the same label law without
L13794.

## 6. Splitting the sum at the critical scale

Fix $p,q,\lambda$ as on the card and set $v=\lambda B^{-q}$.
For fixed $s>0$ put $t=s\lambda B^{1-q}/(1-q)$. Then
$t\ln t\sim s v B\ln B$ and $1-q<\eta/(1+\eta)$, so (1)
applies with $e$ strictly between those exponents. Since
$pq=2q-1$, squeezing the threshold at fixed relative margins gives
$$
    v^p\#\{G:u_G\ge sv\}
         \longrightarrow H(1-q)^2\lambda^{p-2}s^{-2}.           \tag{13}
$$
For the scalar result use (13) alone. For the vector, insert
$c_Y(G)=z$ on the left and multiply the limit by $d_z$.
This version holds in absolute sum uniformly in $Y\ge B^4$ by §5
and negligibility of the internal cycles at this threshold.
As $p\uparrow1$ one can take $e$ arbitrarily small, so the
second argument of §5 suffices near one.

On $v\le u_G<Mv$ with fixed $M>1$, difference (13) at the
endpoints of subintervals and weight by $(u_G/v)^p$.
Step function approximation on $[1,M]$ is uniform since
the total scaled count is bounded. The limiting contribution
to the sum of powers is
$$
      2H(1-q)^2\lambda^{p-2}\int_1^M s^{p-3}\,ds
                 =a_p(\lambda)(1-M^{p-2}),
$$
times $(d_z)_{z\ge1}$ for the vector.

For $u_G\ge Mv$ first restrict to $\min G\le J$ for fixed
$J$. By [[theory/models_computation/tao_power_rate/L14187_mass_of_stopped_components/_proof|L14187, proof (8) and the argument following it]],
these pieces eventually correspond exactly to full components
with minima $1<z\le J$, and their normalized masses tend to
$d_z$. Indeed all the members through $J$ of a given component
are eventually connected. Equation (8) there bounds the total
normalized mass above a fixed minimum cutoff $K'$ by
$O_p(1/\ln B+(K')^{a-1})$ for some $a<p$. Letting $K'$
grow after $B$ recovers the full density by partial summation.
Each such piece has label $z$ for all larger cuts and ultimately
passes the threshold since $d_z>0$ by L13778.

For the remaining terms
[[theory/models_computation/tao_power_rate/L14187_mass_of_stopped_components/_proof|L14187, proof (9)]] gives, for that $a<p$,
$$
       \sum_{\substack{\min G>J\\ u_G\ge Mv}}u_G^p
          \ll_p J^{a-p}+B^{-1}(Mv)^{p-2}
          =J^{a-p}+(M\lambda)^{p-2}
$$
with the same implied constant on the last expression.
Here $2/B\le Mv\le1$ eventually. This also bounds their
absolute sum after any relabeling. Since $\sum_{z>1}d_z^p$
is finite by L14187 (2), sending $J,M$ to infinity proves
(4) and convergence in absolute sum to $(T_z)_{z\ge1}$
for $Y\ge B^4$. Only the large pieces with fixed minima omit
the full component of one. Pieces at the critical scale can
join it in the larger graph.

## 7. Pairs of exits at a second cut

Take finite $Y\ge B$ with $Y/B\to b\in[1,\infty]$.
Let $z$ again denote the odd root of §3 and $a=z/N$.
The first site above $B$ is
$$
              w=T^2z=(9z+5)/4,\qquad w/B=3a/2+O(1/B).
$$
Give each selected exit weight $u_G^p$. Their total tends to
$C$ by (13) and integration as in §6, since (11) makes the
cycle groups negligible in this band. Their normalized distribution
of $a$ tends to the probability with density proportional to
$s(a)/a^2$ on $[2/3,1]$. Indeed at every fixed threshold
$u_G\ge v B^{-q}$ use (12) with
$t=vB^{1-q}/(1-q)$ to select by $m_G\ge t/D$ as in §5.
[[theory/models_computation/tao_power_rate/L14398_odd_exit_groups_and_merger_sizes/_index|L14398 (2),(3)]] gives this distribution on every
fixed subinterval. Differencing and integrating in
$\lambda\le v<\Lambda$ gives the assertion.

We will use uniform estimates on the individual progressions
of §5. To justify this use, partition the range of $B^q u_G$
into finitely many intervals and replace $(B^q u_G)^p$ by a
constant on each. The error in absolute sum after multiplication
by $B^{-pq}$ is bounded by the maximum oscillation times $O(1)$
by (13). At each threshold the substitutions in §5 cost
arbitrarily little in this norm since $B/t^2\asymp B^{pq}$.
On each fixed subinterval of $a$, use the same inner barrier
for all thresholds, so the approximating selections are nested.
The resulting nonnegative weights are constant on each class
of $z\bmod 3^k$ with $z\equiv3\bmod4$. Here $k$ is as in §3
with $1-q<e<\eta/(1+\eta)$. For every desired error, the bins
and partition can be fixed before taking the limit in $B$.
Thus an $o(1)$ error uniform per class costs $o(1)$ on the
approximating measure. Send the approximation error to zero
afterwards.

**First steps.** For a fixed prefix length $l$ in this section,
on each such class $w$ runs uniformly over
a progression of step $M=3^{k+2}$ in an interval of length
comparable to $B$. Fix $\zeta$ with $\kappa\theta<\zeta<1$,
so $M\le B^\zeta$ eventually. Write $d=\log_2 B$ and let
$m$ be the ceiling of the binary logarithm of the number of
members. Then
$$
             m=d-\log_2 M+O(1)\ge(1-\zeta)d-O(1).
$$
The first $m$ parities have probabilities at most twice fair,
since the class members are distinct modulo $2^m$ and parity
words are in bijection with these residues. Each fixed prefix
of length $l$ has probability $2^{-l}+o(1)$ by counting full
periods of the progression index. This holds on every fixed
proportional subinterval, so the limiting prefix is independent
of $a$ under the selected weights.

Write $\mathcal R_i=3^{I_i}2^{-i}$ also for actual parity words
from $w$. Iteration gives $0\le T^i w-w\mathcal R_i\le(3/2)^i-1$.
At fixed $l$ the weight passing $T^i w\le Y$ for $0\le i\le l$
tends to $C F_l(b)$, where $F_l$ uses only the first $l$ steps in
$\mathcal R$. Indeed the limiting test for each prefix is
$(3a/2)\max_{0\le i\le l}\mathcal R_i\le b$, and the finitely many
boundary points in $a$ have limiting measure zero. One can
partition at these points before selecting the classes.
For $b=\infty$ every fixed prefix fits eventually.
For $b=1$ only a limiting boundary of measure zero can pass.

On a whole progression, a crossing at $l<i\le m$ requires
$\mathcal R_i\ge1/2$ for large $B$ since $(3/2)^m=o(B)$.
The fair expectation of $\sqrt{\mathcal R_i}$ equals $\xi^i$ with
$\xi=(1+\sqrt3)/(2\sqrt2)<1$. Summation and the twice fair
bound give probability $O(\xi^l)$ of any such crossing.
This estimate is made before conditioning on survival.

**Heights and the common endpoint.** Put $\alpha=1-\theta/2$,
choose $0<\delta<\min(1-\zeta,1/300)$ and take
$r=\lfloor(1-\delta)d/\alpha\rfloor$. Uniformly over the
progressions, simultaneously for $m\le i\le r$,
$$
              \log_2(1+T^i w)=d-\alpha i+o_{\Pr}(d).           \tag{16}
$$
Use [[theory/models_computation/tao_power_rate/L13841_entropy_of_future_parities/_index|L13841 (2)]] with bias $1/2$, input length
$m$, base the first member $w_0'$ and step $M$. The relative
entropy from fair is at most one bit, $\log_2 M=O(m)$ and
$w_0'/(M2^m)=O(1)$. The height parameter there is
$\theta m/2+\log_2 M=d-\alpha m+O(1)$, exceeding
$\alpha(r-m)$ for large $B$. This proves (16). Because
$m$ is at least a fixed positive fraction of $d$, this
part of the path stays below $B$ with probability tending to
one. Also $y=T^r w\le B^{2\delta}$ with that probability.

Condition just on one length $l$ prefix in a given interval
and class. Then $T^l w$ runs over an entire progression
of step $M'=3^{I_l}M$, since the prefix fixes one residue
of $w$ modulo $2^l$. The image interval has length
$X\asymp_l B$ and endpoints comparable to $B$ for a fixed
partition. For the endpoint $y$, compare with $r-l$ steps
from a uniform integer $x$ on that full interval.
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_index|L13794 (1)]] gives total variation error $o(1)$.
Indeed $\log_2 M'\le\zeta d+O_l(1)$, so $M'\le X^{\zeta'}$
eventually for $\zeta<\zeta'<1$, and
$r-l-(\log_2 M')/\alpha$ exceeds a fixed positive multiple
of $\log_2 X$ because $1-\delta>\zeta$.

On the unrestricted interval $P(x)$ of §5 has limiting law
$\pi$ by L13778 (a). With probability tending to one all
sites through $r-l$ exceed $B^{\delta/2}$. Indeed apply (16)
with step one and $m'=d+O_l(1)$ in place of $m$ from $m'$
onwards. Up to $m'$ the twice fair bound and binomial tails
give $\max_{i\le m'}|I_i-i/2|=o_{\Pr}(d)$. Use
$T^i x\ge x\mathcal R_i$ there. Tightness of $P(x)$ puts its first
minimizing date after $r-l$ with probability tending to one.
Then $P(T^{r-l}x)=P(x)$ by cancelling the common tilt.
The endpoint comparison therefore gives $\pi+o(1)$ in total
variation for $P(y)$ conditional on the prefix alone.
All estimates hold along every sequence of the indicated
classes, hence uniformly at fixed partition and $l$.

The path from $y$ through $P(y)$ has length at most
$128\log_2 y$ by comparison at date zero. Its height is at
most $y^{129}$ since $Tx\le2x$. This fits below $B$ on
$y\le B^{2\delta}$ since $258\delta<1$.

**Which later components carry the weight.** Index by the
minimum at $Y$ and let $W^{(l)}$ count only the exits passing
the first $l$ steps from $w$, including the test on $w$ itself.
We claim
$$
 \limsup_{B\to\infty}
      \|W^{(l)}-C F_l(b)(d_z)_{z\ge1}\|_1\ll \xi^l .           \tag{17}
$$
First assign these passing paths to the full minimum of
$P(y)$. The prefix comparison gives the indicated vector up
to $o(1)$ by the limiting law of $a$ and L13778 (b). Here
the first tests use only the fixed prefix and the subinterval
of $a$, outside an error of vanishing weight. To return to
labels at $Y$, retain a finite list of heads of $\pi$-mass
at least $1-\epsilon$. Their connections to their full minima
fit inside $Y$ eventually. The path to the retained head fits
as well except on weight $O(\xi^l)+o(1)$ by the crossing bounds
on the whole progressions and the height bound at $y$.
The implicit constant is independent of $l$ since the
crossing bound was summed before imposing any prefix.
Omitting heads outside the list costs $O(\epsilon)+o(1)$.
Send $\epsilon$ to zero to prove (17).

Every path failing the first tests has a first site above
$Y$ by date $l$ from $w$. All such paths in a given later
component share that site. It has at most
$\sum_{i=0}^l 2^i$ preimages through those dates, and $w$
determines the old exit. Each old weight is at most
$\Lambda^p B^{-pq}$. Consequently
$$
 \|W-W^{(l)}\|_2^2\le
       \|W-W^{(l)}\|_\infty\|W-W^{(l)}\|_1
                    \ll 2^l B^{-pq}.
$$
Take $B$ to infinity first, then $l$ to infinity in (17).
Since $F_l(b)\downarrow F(b)$ this proves (14). For positivity,
$\Pr(\mathcal R=1)\ge1/4$ by taking a first zero bit and
using the nonnegative martingale maximal inequality at two
for the remaining products. The survival probability $s(1)$
is positive by L14398. For $b>1$ the interval
$2/3<a<\min(1,2b/3)$ has positive length, giving $F(b)>0$.
For finite $b$, a fixed initial run of ones long enough
that its product exceeds $b$ gives $F(b)<1$. The fair
product has negative logarithmic drift, so $\mathcal R$
is finite almost surely. For each finite value of $\mathcal R$
the factor $3a/2$ under the integral in $F$ has a density.
Dominated convergence gives continuity on $[1,\infty]$, with
$F(1)=0$ and $F(\infty)=1$.

For a fixed full minimum, its component at $Y$ exits for every
$Y$ containing the minimum if the full component has no cycle.
Otherwise it contains that cycle for all sufficiently large
$Y$. Since $\sum_z d_z^2\le1$, restrict (14) to the exiting
labels and use dominated convergence on the limiting vector
to obtain (15). Removing the diagonal costs at most
$\Lambda^p B^{-pq}\sum_J W_J=o(1)$.

**An alternative near one.** Choose $e>1-q$ so small that the
smaller range in §5 applies, with $100e\ln 2$ also less than
$1/(3\theta)$. For every threshold used in the band take
the common depth $k'=\lceil100e\ln B\rceil$ in the barrier
tests. The truncation estimate of §5 still applies because
$k'\ge100\ln t$ eventually. Now $\log_2 M\le d/3+O(1)$
with $M=3^{k'+2}$, so $m\ge d/2$ eventually.

Prescribing the length $l$ word of $w$ fixes $z$ modulo
$2^{l+2}$ since $w=9u+8$ for $z=4u+3$. By L13814 (1) as
in §5, with $l+1$ digits beyond oddness and $k'$ trits,
the law of $P(z)$ on each such progression tends in total
variation to $\pi$. Use this head directly in (17).
The same fair bound controls crossings after the prefix
through $\lfloor d/2\rfloor$ steps from $w$. By L14115
proof (2), among all roots $z\le B$ at most $O(B^{1-c'})$
for some absolute $c'>0$ have any site above $B$ from
$\lfloor d/2\rfloor$ steps from $z$ through their first
tilted minimum. Their selected weight is
$O(B^{1-c'-pq})=o(1)$ on requiring also $2e<c'$.
Thus all paths through this head fit in $Y$ up to the same
errors in (17). These choices of $e$ work for $p$ sufficiently
close to one. This proves (14),(15) there without L13794
or L13841.

## 8. The absolute error at every second cut

Take any sequence of finite $Y\ge B$ with $Y/B\to b$
in $[1,\infty]$. For each positive integer $z$,
$$
 S_z(B,Y,\lambda)\longrightarrow
       \mathbf1_{\{z\ne1\}}d_z^p+a_p(\lambda)F(b)d_z .          \tag{18}
$$
Indeed in the band $\lambda\le B^q u_G<\Lambda$ the exits
contribute $(a_p(\lambda)-a_p(\Lambda))F(b)d_z+o(1)$
by (14). The internal cycle groups there contribute $o(1)$
even in total by (11) and the weight bound $\Lambda^p B^{-pq}$.
Above the band use §6 with $M=\Lambda/\lambda$. For fixed $K$
the pieces with minima at most $K$ eventually have their full
labels at every $Y\ge B$ and give the terms $d_z^p$ for
full minima $1<z\le K$. The rest cost
$O_p(K^{a-p}+\Lambda^{p-2})$ for some $a<p$. Send $K$ and
$\Lambda$ to infinity. This proves (18), including at indices
that are not full minima.

The right side of (18) is at most $T_z$. By (4),
$\sum_z S_z(B,Y,\lambda)\to\sum_z T_z<\infty$.
Write the absolute difference of the two nonnegative entries
as their sum minus twice their minimum. Apply dominated
convergence to these minima, bounded by $T_z$, and use
$\sum_z d_z=1$ to get
$$
 \sum_z |S_z(B,Y,\lambda)-T_z|\longrightarrow
                     2a_p(\lambda)(1-F(b)).
$$
For the full graph the same conclusion at $b=\infty$
follows from §6. Every sequence of ratios has a subsequence
converging in $[1,\infty]$. Continuity of $F$ gives the
uniform $o(1)$ in (3) by applying the limit on such
subsequences. As $F(b)<1$ at every finite $b$ and
$a_p(\lambda)>0$, convergence in absolute sum to the full
allocation is equivalent to $Y/B\to\infty$.
