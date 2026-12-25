---
name: theory/models_computation/tao_power_rate/L14552_synchronized_classes_in_growing_windows/_proof
desc: |
  Restart the family estimate to bound high moments of the
  number of classes. Separate selected tracks before removing
  their ternary progressions in pairs. Double the spacing of
  neighboring labels to charge signed changes to triples.
tags: []
sources: []
created: 2026-12-24T06:22:16Z
updated: 2026-12-24T06:22:16Z
---

# theory/models_computation/tao_power_rate/L14552_synchronized_classes_in_growing_windows/_proof

***

Use the [notation of L14552](_index.md). Sections 1 to 3 use
the fair low bits of the left endpoint through date $b$. The
two estimates we need are the uniform product bounds of L14181
and the two-start estimate of L14135. Section 4 uses L14125
and L14401 to continue selected pairs to actual first visits.
Section 5 needs only the first estimate of Section 1.

## 1. A specified family

For a variable $u$ with independent fair low bits, take $k$
sites $3^{a_i}u+c_i$ with initial counts $a_i\ge0$, all
parameters integral. At finite horizons take large positive
lifts. Adding $2^j v$ to $u$ preserves the first $j$ parities
and adds $3^{a_i+J_j}v$ to each current site, with $J_j$ its
own count of odd departures. Thus agreement of site and
adjusted count depends only on the bits read so far. Let
$\sigma$ be the first such agreement of any pair.

Put $D=1+\max_i(a_i+\log_2(2+|c_i|))$. Uniformly for $m\ge1$,
$$
               \Pr(\sigma>m)\ll_k (D/\sqrt m)^p .              \tag{3}
$$
In fact let $Y_i(j)=2(a_i+J_j)-j$, $U_j=\max_i|Y_i(j)|$ and
write $\Delta$ for the Vandermonde product. Put
$$
 A_j=\mathbb E|\Delta(Y(j))|,\qquad
 B_j=\mathbb E\left[1_{\{\sigma>j\}}
           (j^{p/2}+j^{-1/2}U_j^{p+1})\right].
$$
By [[theory/models_computation/tao_power_rate/L14181_the_first_pair_to_coalesce/_proof|L14181, product estimates]],
specifically `tracks_initial_range` and `tracks_product_stability`
in `paper/parts/p02_two_starts/several_tracks.tex`, for fixed
$C$, $0\le a_i\le C\sqrt j$, $|c_i|\le2^{C\sqrt j}$ and $j$
sufficiently large, with fixed $2^{-1/2}<\lambda<1$,
$$
 \begin{aligned}
 \sup_{j\le v\le2j}|A_v-A_j|&\ll j^{-1/20}B_j+j^{-1},\\
 B_{2j}&\le\lambda B_j+O(A_j+j^{-1}).
 \end{aligned}                                                  \tag{4}
$$
From any such $j_0$, take the maxima of $A,B$ over a finite
list of doublings. The second bound gives
$\max B\ll B_{j_0}+\max A+j_0^{-1}$. The first gives
$\max A\le A_{j_0}+O(j_0^{-1/20}\max B+j_0^{-1})$.
Absorb the small coefficient. Between doublings, $B_v\ll B_j$
for $j\le v\le2j$ by decreasing survival and conditional
moments of the fresh centered counts. Each track separately
has independent fair parities since every unread slope is odd.
Consequently, for $m\ge j_0$,
$$
 \begin{aligned}
 B_m&\ll A_{j_0}+B_{j_0}+j_0^{-1},\\
 |A_m-A_{j_0}|&\ll j_0^{-1/20}(A_{j_0}+B_{j_0})+j_0^{-1}.
 \end{aligned}                                                  \tag{5}
$$
Take $j_0=\lceil C_kD^2\rceil$ with $C_k$ large. Binomial
moments give $A_{j_0}+B_{j_0}\ll_k D^p$. Now
$m^{p/2}\Pr(\sigma>m)\le B_m$ proves (3) for $m\ge j_0$,
and the trivial bound suffices earlier.

## 2. The whole window

For $0\le h<2^L$ write
$$
          T^i(x+h)=3^{J_i(x+h)}2^{-i}x+w .
$$
Retain one representative per distinct state. Write $\Sigma_i$
for the sum of $\sqrt{|w|}$ over these representatives and
$R_i$ for the count range. The low $i$ bits of $x$ generate
the information $\mathcal F_i$. We may extend the fair bits
for the estimates below, using them on the octave only up to
date $b$.

We give the restart bounds of `short_intervals_family` in
`paper/parts/p02_two_starts/short_intervals.tex` explicitly.
At any date write $N,\Sigma,R$ for the quantities then, and
use primes after $j\ge1$ fresh bits. Conditional on the past,
$$
 \mathbb E\Sigma'\le\kappa^j\Sigma+C_0N,\qquad
 \mathbb E(N'-1)\le C_1(N+\Sigma+R)/\sqrt j,                   \tag{6}
$$
where $\kappa=(1+\sqrt3)/(2\sqrt2)<1$. Indeed a fair parity
$e$ takes the offset to $(3^e w+e)/2$. Iterate the bound
$\kappa\sqrt{|w|}+1$ on its expected square root in absolute
value, and discard repetitions. Order the representatives by
count. Adjacent sites $v,v'$ with count gap $d$ satisfy
$v'=3^d v+I$, with integral $I=w'-3^dw$. The fresh slope
of $v$ is odd, so
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
bounds their failure probability by
$O((1+d+\sqrt{|w|}+\sqrt{|w'|})/\sqrt j)$ since
$|I|/(1+3^d)\le |w|+|w'|$. Sum over consecutive pairs.
The number of distinct states is at most one plus the
number of unequal consecutive pairs.

Choose $c>0$ small, then $j_*$ fixed large, so that (6)
at $j_*$ gives
$\mathbb E(N'+c\Sigma')\le(N+c\Sigma)/2+O(1+R)$.
With $i_*=j_*\lceil\log_2(2+N+\Sigma)\rceil$ and
$A=1+R+i_*$, iteration uses that the range grows by at
most one per step. Writing subscripts for elapsed time
from this restart, we obtain
$$
 \begin{aligned}
 \mathbb E(N_{i_*}+\Sigma_{i_*})&\ll A,\\
 \mathbb E N_{i_*+j}&\le 1+O(A/\sqrt j),\qquad
 \mathbb E\Sigma_{i_*+j}\ll A\quad(j\ge1).
 \end{aligned}                                                  \tag{7}
$$
The second line uses (6) at the end of the delay. At the
original start $R=0$, $N=2^L$, $\Sigma\le2^{3L/2}$, so
the initial delay $i_0$ and $A$ are $O(L)$.

Put $s=L^2$. For fixed $q\ge2$,
$$
 \|N_s\|_q\ll_q1,\qquad
 \|R_s+\ln(2+\Sigma_s)\|_q\ll_q L .                            \tag{8}
$$
Take $L$ large. For each $i_0\le v\le s$, (7) implies
$\|\ln(2+N_v+\Sigma_v)\|_q\ll_q\ln(2+L)$ by integrating
the tail $\min(1,O(L)e^{-z})$. To bound $R_v$, start with
the first $i_0+1$ steps and use blocks from $i_0+j$ to
$\min(i_0+2j,v)$ for powers of two $j$ with $i_0+j<v$.
The range increases by at most twice the largest absolute
centered count increment among the representatives at the
start of a block. Its maximum has tail at $z\sqrt j$ at most
$\min(1,2\mathbb E N_{i_0+j}\exp(-2z^2))$ by the conditional
binomial bound. Integrating gives norm
$O_q(\sqrt{j\ln(2+L/\sqrt j)})$. The sum is $O_q(L)$ since
the costs at scales $j\asymp L^2 2^{-a}$ are
$O_q(L\sqrt{1+a}\,2^{-a/2})$. This proves the range estimate
also at the intermediate dates.

For $v\ge L^{3/2}$, $j\asymp v$, $v+j\le s$, restart at $v$.
On $i_*\le j/2$ use (7) with the range and log estimates just
proved. The complement has probability $O(L)e^{-c'j}$ for
some $c'>0$ by (7) from the original start. Even bounding
$N_{v+j}$ there by $2^L$ costs $o(1)$ in fixed norm. Thus
$$
 \|\mathbb E(N_{v+j}\mid\mathcal F_v)\|_q\ll_q 1+L/\sqrt j
$$
with constants allowed to depend on the comparability ratio.
Since $N_{v+j}^q\le N_v^{q-1}N_{v+j}$, Hölder gives, for
$U_v=\mathbb E N_v^q$, $\rho=1-1/q$,
$$
             U_{v+j}\ll_q U_v^\rho(1+L/\sqrt j).
$$
Choose $\theta>1$ with $3\ln\theta/|\ln\rho|<1/3$. Iterate
backwards on $v_i=\lfloor s\theta^{-i}\rfloor$ up to
$M=\lceil3\ln L/|\ln\rho|\rceil$. The dates exceed $L^{3/2}$
and successive gaps are comparable to the dates. For $\ln U_s$
the costs sum to $O_q(\sum_{i\ge0}(1+i)\rho^i)$ and the last
term is at most $\rho^M qL\ln2$. This proves (8).

When $s\le b/4$, restart at $s$ with a site of least count
as the new variable. It has odd slope in the remaining bits.
Subtract the least count from all counts. Each site now has
the form in Section 1 with $a_i\le R_s$ and integral intercept
$w_i-3^{a_i}w_{\min}$ of magnitude at most
$(1+3^{R_s})\Sigma_s^2$. Hence $D$ in (3) is bounded by
a common $D_*=O(1+R_s+\ln(2+\Sigma_s))$. Apply (3) to
all $k$-tuples for the remaining $t-s\asymp b$ steps.
By Cauchy-Schwarz and (8),
$$
 \Pr(N_t\ge k)\ll_k b^{-p/2}
       \|N_s\|_{2k}^k\|D_*\|_{2p}^p\ll_k b^{-p/2}L^p.
$$
Bounded $L$ also follows from (3) at time zero. If $s>b/4$
the trivial bound suffices. Every site through date $t$ is
at least $2^{b-t}$ since $Tu\ge u/2$. Thus for large $b$
the same upper bound holds for $H_R$ and $N_\infty$.

## 3. Selecting separated tracks

Put $r=\min(L,\lfloor\sqrt b/10\rfloor)$ and $m=\lfloor b/8\rfloor$.
Take $b,L$ sufficiently large in terms of $k$. After exposing
$r$ low bits select among the first $2^r$ starts one of each
count $\lfloor ir/(k-1)\rfloor$, $0\le i<k$. This depends only
on the exposed bits. All parity words occur since at each step
the two lifts have opposite next parities by the odd slope.
The distinct counts exclude any earlier synchronization.

With the unread quotient as variable, the initial exponents
in Section 1 are these counts. The intercepts are at most
$2^{2r+1}$ by applying $Tu\le2u$ to the residue plus the chosen
shift, extending by $T0=0$. At $j_0=r^2$ the gaps at the
restart exceed $r/(\ln r)^3$ and are $\gg_k r$. Thus the
sufficient separation estimate of L14181, proof under
“Positive mass”, gives $A_{j_0}\ge A_0-O_k(r^{p-1/10})$
and $A_{j_0}+B_{j_0}\ll_k r^p$. Since $A_0\gg_k r^p$ and
$r^2\le m$, (5) gives
$$
                   A_m\gg_k r^p,\qquad B_m\ll_k r^p.           \tag{9}
$$
These bounds are uniform in the exposed residue. The same
argument at $t-r$ in place of $m$ proves the deadline lower
bound, as follows.

In $A_m$, paths with a counted merger contribute zero. Removing
$U_m>C\sqrt m$ costs $O_k(B_m/C)$ by the extra moment in $B_m$.
On the rest, removing paths with any coordinate difference
below $\epsilon\sqrt m$ in absolute value costs
$O_{k,C}(\epsilon B_m)$. Take $C$ large then $\epsilon$ small.
The remaining product is at most $(2C\sqrt m)^p$. Thus with
probability $\gg_k(r/\sqrt b)^p$ the sorted vector divided
by $\sqrt m$ lies in a fixed compact subset of the strictly
ordered chamber. At $t-r$ this already proves the assertion
for $N_t$.

For the positive integer comparison we need larger gaps.
Fix any large $M$. Starting on this compact event at $m$,
with conditional probability bounded below in terms of $k,M$
alone, there is no count tie in the next $m$ steps and the
terminal count gaps lie in
$[M\sqrt b,C_{k,M}\sqrt b]$ for some fixed $C_{k,M}$.

Here are details of uniformity in the stopped comparison
`tracks_last_interval` of L14181. Work at scale $m$ with the
family chosen at the $r$-bit cut. It meets the initial range
conditions of (4). The large gap estimates in several_tracks.tex
up to time $2m$ fail with probability $O_{k,P}(m^{-P})$ for
any fixed $P$. Conditioning on the compact event costs a factor
$O_k(m^{p/2})$ at most. Choose $P>p/2+2$. Order the tracks at
$m$ and replace all increments after the first tie from then
on by independent fair signs. Each coordinate of $Y$ has
conditionally centered sign increments. Before the tie, each
off-diagonal conditional covariance is one for agreeing
parities and minus one otherwise. Agreement is known before
revealing the next bit since both slopes are odd.

On full blocks of $\lceil m^{3/20}\rceil$ steps starting with
count gap times $\log_2 3$ above $m^{1/5}$, the covariance
sum is $O(m^{-1/20})$ times the length by the large gap
estimate. The two partial blocks at the ends of any prefix
cost $O(m^{3/20})$. All remaining steps before the tie start
with gap at most $2m^{1/5}$ for large $m$. Their expected
number is $O(m^{7/10})$ by `tracks_near_wall`, valid given
any prefix at $m$. After the tie the cross terms vanish.
Thus the cumulative covariance matrices divided by $m$
converge uniformly in probability to elapsed rescaled time
times the identity.

Along any subsequence take a further limit in law of the
compact starting vector. The bounded-increment martingale
limit argument of `tracks_last_interval` now gives independent
Brownian increments independent of that vector, retaining it
in the filtration. Straight paths in increasing order from
each initial vector to fixed positions with gaps strictly
above $2\sqrt8 M$ have disjoint open tubes of positive Brownian
probability. A finite cover of the starting compact set gives
a uniform positive lower bound. These tubes avoid ties, so
the replaced increments are never used there. Since $Y$
differences are twice the count differences and $b/m\to8$,
this gives the desired assertion, taking $C_{k,M}$ large.

Put $l=r+2m$. For each pair at this cut, in order of increasing
count, write the sites as $v,3^d v+I$ with $d$ their count
gap. The same large gap estimates bound
$\sqrt{|I|/(1+3^d)}\le m^{P+4}$ at $2m$ except on a set of
negligible conditional probability. Retain this bound for
every pair. In total the retained prefixes have probability
$\gg_{k,M}(r/\sqrt b)^p$ and $\ln(2+|I|)=O_{k,M}(\sqrt b)$.

## 4. First landings and permanent classes

First consider the natural first landing law on $[1,R]$ under
uniform positive starts through $X$, with a single miss symbol.
By [[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
this law exists for every fixed $R$. The miss probability
is bounded by the limiting mass of tilted minimum sites above
$R$, hence tends to zero as $R\to\infty$.

We also need the largest site atom to tend to zero. A landing
from above has $R/2<y\le R$. For fixed $R$ we may restrict
to landings from $u$ by $5\log_2 u$, losing a set of natural
density zero. Indeed take $1/\gamma<c<5$ with
$\gamma=1-(\log_2 3)/2$. By
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
all but $o(X)$ visitors through $X$ land by $c\log_2 X$,
and $u<X^{c/5}$ costs $o(X)$ more. The discarded reciprocal
mass is $o(\ln X)$ by partial summation.

For a first landing at $y$ cut at the earliest minimum of
$2^{i/128}T^i u$ through landing. Its site $z$ is at least $y$.
The prefix is a strict arrival at $z$ in the sense of
[[theory/g2_divergence/L14006_first_entry_clocks/_proof|L14006, proof §§1 and 2]].
The suffix is the first visit from $z$ to $y$ within the
interval where the tilted value has stayed at least $z$.
Thus $z$ is kept for the singleton $\{y\}$ there. For fixed
total duration, $z$ fixes the suffix duration and hence the
prefix duration. By (4) there with both costs one, the
reciprocal sum of each such prefix row is $O(1/z)$. By (8)
there with singleton parameters $C=d=1$, the sum over kept
$z\ge y$ is $O(y^{-\eta})$ for an absolute $\eta>0$, uniformly
in $y$. Sum over at most $1+5\log_2 X$ durations and divide
by $\ln X$. By partial summation the limit of the full
normalized reciprocal sum is the natural atom. This proves
the required bound.

Now condition on any retained $l$-bit prefix. For a chosen
pair let $a$ be the smaller count and put $V=2^{b-l}3^a$.
The smaller-count site $v$ is uniform on one progression
of step $3^a$ in a translate of $[V,2V)$. The translation
is at most $2^{l+1}$ by applying $T$ to the low residue plus
the selected shift. Replacing the interval by $[V,2V)$ in
that class costs $O((2^{l+1}+3^a)/V)=o(1)$ in total variation.
Both forms $v,3^d v+I$ are positive there. We have
$$
 \frac{\log_2(3^a)}{\log_2 V}
 \le\frac{l\log_2 3}{b-l+l\log_2 3}
 \longrightarrow\frac{\log_2 3}{3+\log_2 3}<\frac23 .
$$
The slopes have $O_{k,M}(\sqrt b)$ bits. Use
[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_proof|L14125, proof §7]]
with $\beta=2/3$, $\xi=1/6$, and a date above its comparison
threshold by a fixed positive multiple of $\log_2 V$.
This removes the progression with $o(1)$ error jointly for
both late states, their counts and the first visits to
$[1,R]$. No such visit was possible before the cut since
$l<b/2$. Late states with counts restored by adding $a$
and $a+d$ determine eventual synchronization by continuing
both trajectories. Any earlier agreement persists.

For unrestricted $v$ in $[V,2V)$ use
[[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]]
with initial count offset $d$. Both this label comparison and
the preceding removal use the finite-place rational Subspace
Theorem. Subtract the estimates through $V$ and $2V$, changing
endpoints at negligible cost. The part with $3^d v+I\le0$
below $V$ has negligible relative length. The two error function
values differ by $o(1)$ uniformly since $u\,\mathrm{erf}'(u)$
is bounded. The fair constant in L14401 is at least $d$,
and $\log_2(2V)<2b$. Hence permanent disagreement has
probability at least
$\mathrm{erf}(M\sqrt{\gamma/2})-o(1)$. On disagreement the
two landing labels have product law up to $o(1)$ in total
variation, collapsing all miss labels to one symbol.
The errors are uniform for the retained prefixes at fixed
$k,M,R$ by the parameter ranges just verified.

Choose $M$ with $1-\mathrm{erf}(M\sqrt{\gamma/2})<1/(8p)$,
then $R$ with both the miss mass and the largest landing
atom below $1/(16p)$. For each pair the probability of
synchronizing, missing on either side or landing at the
same site is at most $1/(8p)+3/(16p)+o(1)<1/(2p)$.
A union bound leaves conditional probability at least one
half for success of all pairs. This proves (1) since
$(r/\sqrt b)^p\asymp_k\min(1,(L/\sqrt b)^p)$.

## 5. Signed transitions

Write $D(x,y)$ for unit mass at $(f(x),f(y))$ minus unit
mass at the reversed pair. For $I$ consisting of the integers
from $a$ to $c-1$, put
$$
              S_j=\sum_{a\le x\le c-2^j} D(x,x+2^j).
$$
For $h=2^j$ the matrix
$$
       D(x,x+h)+D(x+h,x+2h)-D(x,x+2h)
$$
vanishes unless all three labels differ, when it has norm
six. Sum over $a\le x\le c-2h$. The first two sums together
differ from $2S_j$ by norm at most $4h$, losing at most
$h$ terms at each end even if $c-a<2h$.

Three different labels require three distinct states at
the deadline. Bound the number of such triples by counting
distinct deadline states at these translates over all left
ends in the octave. Apply (3) with $k=3$, initial counts
zero and intercepts $0,h,2h$. Here $D$ in (3) is $O(j+2)$
and the octave supplies exact fair bits. Hence
$$
          \|2S_j-S_{j+1}\|_1\ll 2^j+2^b(j+2)^3 b^{-3/2}.
$$
Multiply by $2^{-j-1}$ and sum from $j=0$ to $b$.
Since $S_{b+1}=0$ and $\sum_{j\ge0}2^{-j}(j+2)^3<\infty$,
we have $\|S_0\|_1\ll b+2^b b^{-3/2}$ on every interval.
Partial summation against $1/x$ gives (2). Summing the
bounds over octaves gives the stated tail, including either
partial end octave.
