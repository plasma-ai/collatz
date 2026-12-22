---
name: theory/models_computation/tao_power_rate/L14127_lower_bounds_on_thin_intervals_at_reflected_cuts/_proof
desc: |
  Test a predicted cut at a specified date. Bound the
  probability of prediction errors on the selected intervals
  before comparing with actual cuts.
tags: []
sources: []
created: 2026-12-19T19:22:58Z
updated: 2026-12-19T19:22:58Z
---

# theory/models_computation/tao_power_rate/L14127_lower_bounds_on_thin_intervals_at_reflected_cuts/_proof

[[theory/models_computation/tao_power_rate/L14127_lower_bounds_on_thin_intervals_at_reflected_cuts/_index|..]]

***

## 1. What to predict

Use the notation of the statement. All logs are binary.
Put $\theta=\log 3$, $\gamma=1-\theta/2$. Write $J_i(x)$
for the number of odd departures in $i$ shortcuts from $x$.
For a word of bits, $J_i$ counts ones in its first $i$ places.

Fix a date $t$ in the stated band. Choose an interval $I_z$ of
length at most $w$ separately for each trit value $z$, allowing
the empty interval. It suffices to prove
$$
 \sum_z M_{A,t,z}(I_z)
 \ge \frac{1-p}{2\sqrt{\pi t}}\sum_z\lambda_m(z)\int_{I_z}\psi
             -o(w/\sqrt d).                                    \tag{1a}
$$
Indeed take near maximizers of each positive deficit, using empty
intervals for zero deficits. We prove (1a) along any sequence
of allowed parameters and choices. All estimates involving $B$
allow the constants to depend on this fixed exponent.

The ordinary mean needed here concerns intervals of relative
width as small as a fixed inverse power of the log height.
Sections 2 to 4 prove that input. Section 5 uses the progression
in [[theory/models_computation/tao_power_rate/L14124_visitor_fractions_after_a_reflected_cut/_proof|L14124, proof §2]] at just the date under test.
It predicts the cut and a miss from finitely many rounded
counts, one full interval of departures and a bin of the input.
Sections 6 to 8 control failures on predictions, so the errors
carry the small factor $w/\sqrt d$. Sections 9 and 10 compute
the prediction mass. We need no upper bound on actual cuts
that fail to appear in the prediction.

## 2. Transport on short intervals

Let $F(x)$ indicate failure to hit one from $x$. We use $F(Tx)=F(x)$
and its ordinary mean $1-p$ from
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]].
Write $M_z(v)$ for the mean of $F$ on the integers in $[2^v,2^{v+z})$.
For each fixed $D_0>0$ we will show
$$
        M_z(b)=1-p+o(1),\qquad b^{-D_0}\le z\le1                 \tag{2a}
$$
uniformly as real $b\to\infty$. Sections 3 and 4 supply the comparison
at the end of this section.

### One step and the stopping height

Put $U=\sqrt b$, fix $D>2D_0+3$ and set $\beta=D\log U$. At a height
$v>\beta-1$ write $s=v+\log z$. The interval has length $\asymp 2^s$.
We claim that for every fixed $L>0$,
$$
 M_z(v)=\tfrac12\big(M_z(v-1)+M_z(v-1+\theta)\big)+O_L(s^{-L}).
$$
The first parity costs $O(2^{-s})$ to make fair. Even inputs give the
full interval at $v-1$. Odd inputs give class two modulo three on
$I=[2^{v-1+\theta},2^{v-1+\theta+z})$ up to the half-unit shift of
both endpoints, costing $O(2^{-s})$.

There are $N\asymp 2^s$ integers in $I$. Use
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]] on those consecutive starts with
step one, modulus three and time $\lceil\log N\rceil$. The
modulus is below $N^\delta$ for any fixed $\delta>0$ eventually.
Invariance makes $F$ a function of the endpoint, so prescribing
the class changes its mean by $O_L((\log N)^{-L})=O_L(s^{-L})$.
This proves the claim.

### A common stop

For fixed
$0<\rho<1$, use $0\le j<\lfloor\rho U\rfloor$,
$c_j=\lceil\theta j\rceil$ and $y_j=\{-\theta j\}$.
Compare $M_z(b)$ and $M_z(b-y_j)$ by iterating the recursion
for $h=\lfloor b/4\rfloor$ and $h-c_j$ steps respectively.
All log lengths are $\gg b$. The terminal heights are
$b-h+\theta B_h$ and $b-h+\theta(B_{h-c_j}+j)$ for fair
binomial counts. Indeed $b-y_j=b-c_j+\theta j$. Couple the
omitted $c_j$ trials independently. The first norm of one
translate of the shorter binomial minus itself is twice its
peak. The means therefore differ by $O((j+1)/\sqrt b)+o(1)$,
uniformly in $z$. Average over $j$ at cost $O(\rho)+o(1)$.

Iterate all the shifted means with the same walk
$v_n=b-n+\theta B_n$,
stopping when the **unshifted** height first falls to $\beta$
or below. Write $V$ for that final height. The stop is independent
of the uniform index $j$. Before stopping all log lengths are
at least $(D-2D_0)\log U-O(1)$. Summing the one-step errors
for $L=2$ costs $o(1)$ by the bounded expected visits per unit
strip. Indeed restart at its first visit and sum
$\Pr(-i+\theta B_i\ge -1)$, exponentially small for large $i$.
The drift is negative, so the stop is finite almost surely.
Telescope to a bounded stopping time first and then pass to
the limit by boundedness.

Given $\beta-1<V\le\beta$, draw $t\in[0,z]$ with density
proportional to $2^t$ independently of $V,j$. Each mean at
$V-y_j$ is obtained up to $O(2^{-\beta}/z)$ by rounding down
$a U^D 2^{-y_j}$ with $a=2^{V-\beta+t}\in[1/2,2]$.
At fixed $\rho$, §4 with constant weights gives $1-p+o(1)$
for the mean over $j$ uniformly in $a$. Let $b$ grow and then
$\rho$ decrease to zero. This proves (2a).

## 3. Exponential phases on a rotation

Fix $D>2$ as in §2. Put $e(x)=\exp(2\pi i x)$ and take the rotation
$y_j=\{\beta-\theta j\}$ with arbitrary real $\beta$. Use consecutive
indices in an interval of length $O(U)$ with divisor $U$ even on
subintervals. Uniformly for $I\subset[0,1)$ an interval and some
$\eta=\eta(D)>0$,
$$
 \frac1U\left|\sum_j [y_j\in I]e(F2^{-y_j})\right|\ll U^{-\eta}
 \qquad (U^{.01}\le |F|\le U^{D+1}).                          \tag{3a}
$$
For $|F|\le U^{.01}$ and $H$ of modulus at most one constant on
each of $M$ intervals partitioning $[0,1)$ we have
$$
 \frac1U\sum_j H(y_j)e(F2^{-y_j})
 =\frac{\#\{j\}}U\int_0^1 H(y)e(F2^{-y})\,dy
   +O\big(U^{-.04}(M+1+|F|)+U^{-.42}\big).                    \tag{3b}
$$
Both estimates allow further bounded weights $g(y_j)$ and $h_j$
of bounded variation in $y$ and in the ordered index respectively.
Indeed use partial summation twice, restricting to subintervals of
each variable. In (3b) include $g$ in the integral and replace the
index count by $\sum_j h_j$. The integral for $F\ne0$ is $O(M/|F|)$
by integration by parts on each piece.

By pigeonhole choose $1\le h\le U^{.04}$ with
$P=1/\|h\theta\|\gg U^{.04}$, using distance to the nearest integer.
Then $P\ll U^{.532}$ by [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]].
Split by residues modulo $h$ and cut each progression at wraps of
the phase. There are $O(U/P+h)$ runs at spacing $1/P$. Incomplete
ends cost $O(hP/U)=O(U^{-.428})$. Each complete run gives the
integral times its length up to $O(M+1+|F|)$ before normalization,
by total variation and rounding. This proves (3b).

For (3a) use any subinterval of one run, with divisor $P$. Index the
run from zero with phase $f(k)=F_0 2^{\pm k/P}$, $|F_0|\asymp|F|$. Take
$$
 r=\lceil100(D+2)\rceil,\qquad
 L=\lfloor P(U^{.005}/|F|)^{1/r}\rfloor .
$$
Then $L\gg U^{.029}$ and $L/P\ll U^{-.005/r}$. For $|z_k|\le1$
supported on an interval of length at most $P+2$ we have
$$
 \left|P^{-1}\sum_k z_k\right|^2\ll L^{-1}+
 L^{-1}\sum_{l=1}^L\left|P^{-1}\sum_k z_{k+l}\overline{z_k}\right|.
$$
Apply Cauchy-Schwarz to the average of $L$ translates on a support
of length at most $P+2+L$, expand and group by displacement.
For $z_k=e(f(k))$ on the subinterval, zero outside, each product
again has interval support, with coefficient multiplied by
$2^{\pm l/P}-1$. At each of $r$ steps discard $l<LU^{-.001/r}$
at cost $O(U^{-.001/r})$ in that average. Each retained factor
has modulus comparable to $l/P$. The final coefficient therefore
has modulus between $c_r U^{.004}$ and $C_r U^{.005}$.

The final phase differences are monotone with absolute values in
$[c'_r U^{.004}/P,C'_r U^{.005}/P]$ below $1/2$. Divide successive
differences of exponentials by $e(f(k+1)-f(k))-1$, now using $f$
for the final phase. The reciprocal has supremum and variation
$O_r(P/U^{.004})$ by the inverse square derivative bound. Summing
by parts gives $O_r(U^{-.004})$ after division by $P$. Taking the
fixed number of square roots preserves a power saving. Summing over
runs gives (3a) since $hP=o(U)$.

## 4. Projecting the rotation sample

Let $g\ge0$ be fixed of bounded variation and positive integral.
Take $h_j\ge0$ as in §3 with $U^{-1}\sum_j h_j$ bounded below by
a positive constant. Put $Z=\lfloor aU^D2^{-y}\rfloor$, $1/2\le a\le2$.
Compare $y=y_j$ with weights proportional to $h_j g(y_j)$ and
continuous $y$ of density proportional to $g$. We show that the
mean of the miss indicator differs by $o(1)$ uniformly in $a$,
$\beta$ and the index weights with fixed bounds. We adapt
[[theory/models_computation/tao_power_rate/L13861_forgetting_a_polynomial_sample/_proof|L13861, proof §§1 to 7]],
replacing the polynomial estimates for both samples.

### Sparse observations

Here $K=\log U$, $R=\lceil K^{2/3}\rceil$. Fix
$0<\delta<\min(.001,\eta/10)$ and a small $\sigma>0$. Choose even
dates $t_*,t_0$ with
$$
 \gamma t_*=(D-\delta)K+O(1),\qquad t_0=t_*-\epsilon K+O(1),
 \qquad 0<\omega=\gamma\epsilon<\delta .
$$
Use $M=\lceil U^{\delta+\omega/4}\rceil$ equal bins of $y$. At
$F=0$, (3b) compares the normalizations and gives $o(1)$ in total
variation between the bin laws by testing all choices of signs.

At even $s\ge\sigma K$ write $x(s,j)=\lfloor3^{s/2+j}2^{-s}Z\rfloor$.
A cell $[s,s+l)$ with even endpoints reads
$W_{s,l}=x(s,-R)\bmod2^l$. Join touching cells into runs, taking
any fixed number of disjoint cells with lengths and positive gaps
proportional to $K$. For run starts $s_i$ and lengths $l_i$ require
$\sum_i l_i\le cK$ with $c>0$ small. With the bin retained all
runs end by $t_0$. Without it they need only start by $t_*$ and
the allowance $c=c_0$ can be fixed before $\epsilon$.

We verify the law in L13861 §1. The run words and fractions lost
in $x(s_i,-R)$ compare to independent uniform words and uniform
fractions, independent also of the bin when kept. The error is
$o(1)$ in total variation after partitioning each fraction into
$2^{o(K)}$ intervals, possibly depending on that run word.

For nonzero integer vectors use
$$
 C_i=3^{s_i/2-R}2^{-s_i-l_i},\qquad
 \alpha=\sum_i n_i C_i,\qquad |n_i|\le 2^{l_i+\lambda K}.
$$
Take $\lambda>0$ below $c$ with $2\lambda K$ below every positive
gap and $\sum_i(l_i+\lambda K)\le2cK$. Write $\Omega=\omega$
with the bin and $\Omega=\delta$ without it. Then
$\gamma s_i\le A K+O(1)$ with $A=D-\delta-\omega$ and $D-\delta$
respectively. As in [[theory/models_computation/tao_power_rate/L13861_forgetting_a_polynomial_sample/_proof|L13861, proof §2]],
$$
                U^{-A-\Omega/5}<|\alpha|<U^{-\gamma\sigma/2}.
$$
Indeed take $3c<\Omega/5$ and $2c<\gamma\sigma$. The upper bound
is termwise. A largest term has modulus at least $U^{-A-c-o(1)}$.
On failure of the lower bound omit zero terms and fix the support
and a largest index on a subsequence. Clear a common power of two
to form an integer vector of height $U^{O(1)}$. Use coordinate forms
at two and three and replace the largest coordinate by the sum at
infinity. The product is at most
$$
 \frac{|\alpha|}{\max_i |n_i C_i|}\prod_{n_i\ne0}|n_i|
                 \le U^{-\Omega/5+3c+o(1)} .
$$
This contradicts the product formula in dimension one. Otherwise
the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
gives a fixed rational relation on a further subsequence. After
clearing its coefficients the last participating term has uniquely
least valuation at two, since $v_2(n_i)\le l_i+\lambda K$ and the
gaps exceed $2\lambda K$. The argument uses no integrality of $D$.

Replacing $e(\alpha Z)$ by $e(F2^{-y})$, $F=aU^D\alpha$, costs
$O(|\alpha|)$. With bins $|F|\ge U^{\delta+3\omega/4}$ eventually.
For $|F|\ge U^{.01}$ sum (3a) over bins. Below this use (3b) and
$M/|F|\ll U^{-\omega/2}$. Without bins $|F|\ge U^{\delta/2}$
suffices by the same estimates with one interval. For continuous
$y$ use integration by parts. Thus for either sample the absolute
Fourier errors summed over bins are $O(U^{-\xi})$ by testing all
bin phases. Here $\xi>0$ is independent of the fixed subdivision
and of sufficiently small $c$, also of $\epsilon$ without bins.

Take $2c<\xi$. As in L13861 §3 smooth each $C_i Z\bmod1$ by an
independent Fejér kernel of order $\lfloor2^{l_i+\lambda K}\rfloor$.
The $O(U^{2c})$ modes give total error $o(1)$. A shift exceeds
$2^{-l_i-\lambda K/2}$ with probability $o(1)$ by the kernel tail.
Neighborhoods of that radius around $2^{l_i+o(K)}$ boundaries cost
$o(1)$ under uniform measure and hence under the smoothed law.
This removes smoothing even at atoms. To read the individual cells
refine the fractional partitions as in L13861 §1. After $u'$ steps
the multiplier $3^{u'/2}2^{-u'}$ gives at most one further cut for
fixed run word. Given the fraction and preceding bits the odd
slope permutes the next bits, giving independent fair cell words.

For $r\le c_1K$ the low $r$ bits of $Z$ are also fair up to $o(1)$
in total variation. Use the first $r$ bits of $aU^D2^{-y-r}\bmod1$.
For modes through $2^{r+c_1K}$ the nonzero absolute frequencies
lie between $U^{D-c_1}/2$ and $2U^{D+c_1}$. Apply (3a) without bins
or integrate for continuous $y$, then smooth as above with
$2c_1<\eta$, $c_1<1/2$.

### Interval maps and the terminal label

Attach to $(s,j)$ the miss indicator of $x(s,j)$. For $s\le t_*$
and $j=O(\sqrt K)$ its input has log size at least $\delta K-o(K)$.
At $s=\sigma K+O(1)$ rounded up to even, use exponent zero. By
[[theory/models_computation/tao_power_rate/L13861_forgetting_a_polynomial_sample/_proof|L13861, proof §4]]
the cost of comparing this label to the original one is
$O((1+\sqrt s)/\sqrt{r_0})+o(1)$ for $s+r_0\le c_1K$. Indeed
agreement after the delay $r_0$ with adjusted counts is tested
on those low bits alone. On fair bits the count difference has
mean absolute value at most $\sqrt s/2$, and the normalized
intercept is bounded by one plus the affine offset with bounded
half moment. Use [[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_proof|L13744, proof (b1), Steps 2 and 3]]
as there. For tolerance $\zeta>0$ fix $r_0/K$ small and positive,
then $\sigma$ small enough for cost at most $\zeta+o(1)$.

Now fix $c_0$. Use even lengths $l$ and delay $r$ proportional to
$K$ below $c_0K/4$, ending the step by $t_*$. Use the map
$$
             j\longmapsto j+J_l(3^{j+R}W_{s,l})-l/2
$$
on $|j|\le R$, extended by the identity, using positive word lifts.
Round to $j'=O(\sqrt K)$ within $a_0$ on a covered range, or keep
$j'=j$ with full coverage and put $a_0=\sqrt l$. For deterministic
$j=O(\sqrt K)$ the joint probability of coverage and different
labels at $(s,j),(s+l,j')$ is $O((1+a_0)/\sqrt r)+o(1)$ by
[[theory/models_computation/tao_power_rate/L13861_forgetting_a_polynomial_sample/_proof|L13861, proof §5 (5) to (7)]].
The comparison uses one run of length $l+r$ without bins. The
initial displacement below $3^{2R}$ and the second floor require
only $2^{o(K)}$ fractional pieces. The delay bits are fresh under
the fair law, where the half moment is taken. Transfer only the
failure event. Delays may overlap since agreement implies the
same invariant label.

Divide $[s,t_0)$ into a fixed number of nearly equal such steps
uniformly for small $\epsilon$. At each use a finite grid of
integers $\lfloor q\sqrt K\rfloor$ as in L13861 §7. Given the
preceding grid, enlarge the range then decrease the mesh to make
the total clipping and comparison cost over all deterministic
inputs at most $2\zeta$ divided by the number of steps, up to $o(1)$.
Use the centered binomial increments on fair words and the delay
bound. Clip to the extreme points outside the range. Then choose
$\epsilon$ so small that keeping the last exponent to $t_*$ costs
at most $\zeta+o(1)$ summed over that grid, by the same bound.

For each fixed grid history its indicator is a product of tests of
the single maps at deterministic inputs. Against any bounded bin
test its expectation factors into the fair means and the bin mean
up to $o(1)$ by [[theory/models_computation/tao_power_rate/L13861_forgetting_a_polynomial_sample/_proof|L13861, proof §6 (8)]].
Indeed the composition and resampling estimates there use the
same positive dates, base exponent $-R$ and fair words. With $N$
subcells per step the projection onto at most $N^{3/4}$ words costs
$O(N^{-1/8})+o_N(1)$ in second norm using one whole step without
bins. Choose $N$ large after $\epsilon$. Even squared products
use only $O(KN^{-1/4})$ bits per expanded term, fitting the binned
allowance. This bounds preceding products in second norm and
factors the expansion. Take $K$ to infinity first, then $N$.

For each final $j$ the unrounded argument
$3^{t_*/2+j}2^{-t_*}aU^D2^{-y}$ and its absolute derivative have
size $U^{\delta+o(1)}$. The inner floor costs $U^{-D+\delta+o(1)}$.
Thus rounding matters only within $U^{-D+o(1)}$ of a crossing or
endpoint. Discard bins touching integer crossings or endpoints and
their neighbors. These cost $O(U^{-\omega/4+o(1)})$ under the continuous
law, hence $o(1)$ under both. Elsewhere the terminal floor gives
the same bin test for both samples. Sum over the finite histories
and send $\zeta$ to zero.

The continuous mean tends uniformly to $1-p$ by
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (b)]].
Approximate $g$ by steps in first norm and use partial summation
with weight $1/x$ on each proportional interval after substitution
$x=aU^D2^{-y}$. This gives the comparison needed in §2.

## 5. Prediction at one date

Return to the reflected process. In the rest of the proof
$\xi>0$ is sufficiently small, with $\xi<u/4$. Take $K$ even,
$K/d\to\xi$. Choose a fixed large $B_0$ and set
$$
 c=\lfloor K/2-B_0\sqrt K\rfloor,\qquad
 q=3^{d-c},\qquad X=q2^K .
$$
Let $M$ be uniform on the integers in $[2^K,2^{K+1})$. Start
the actual process with the first $K$ parities of $Y=-M/3^c$
using odd denominator inversion. The word is fair by the parity
bijection. Write $x=A+qM$. Replace the pair at $K$ by
$(d+J_K(x)-c,T^K x)$. The comparison to the actual pair
will be made in §8. As in
[[theory/models_computation/tao_power_rate/L14124_visitor_fractions_after_a_reflected_cut/_proof|L14124, proof §2]], give the replacement fresh
driver bits $b_1,\ldots,b_{p'}$, $p'=t-K$. Let $B_i$ count ones in
the first $i$ of these bits. Let $V_i$ be the image of zero under
the affine branches of the first $i$ bits of a specified word.
For the driver word put
$$
 r_{p'}=2^{p'}3^{-B_{p'}} V_{p'}(b),\qquad
 n_t=A+q(M+2^K r_{p'}).
$$
This is integral since $B_{p'}\le p'<d-c$. At $t$ the new
intercept is $T^t n_t$ and the level is
$d+J_t(n_t)-c-B_{p'}$. Thus a cut requires $b_{p'}=1$ and
$J_t(n_t)=c+B_{p'}$. A miss of $T^t n_t$ is equivalent to
a miss of $n_t$.

### The grid

Use the comparison of [[theory/models_computation/tao_power_rate/L14124_visitor_fractions_after_a_reflected_cut/_proof|L14124, proof §§3 and 4]]
with this one fixed progression for each $b$. Put
$N=\log X$, $\delta=1/2$. Choose even dates $t_*,t_0$ with
$N-\gamma t_*=\delta K+O(1)$, $t_0=t_*-\epsilon K+O(1)$
for small fixed $0<\epsilon<\delta/128$. The leading bin of
$M$ has width $2^{(1-\delta-\gamma\epsilon/4)K}$. Let $l$
be a multiple of four with $l/K$ tending to a fixed positive
constant less than $10^{-5}$. Take $s$ even within two of
$t-3l/4$, so $K<s<t=s+i<s+l<d/2$ and $i>l/2$. The active
step covers $[s,s+l]$. The ordinary steps partition $[0,s]$
and $[s+l,t_0]$ into nearly equal even lengths on each side
below $\delta K/512$ and bounded below by a fixed multiple
of $K$. Use a fixed number on each side independent of
$\epsilon$ and a comparison delay $r_0$ proportional to $K$,
shorter than $l/4$ and each ordinary step. Put
$\ell=\lfloor ud/2\rfloor-K$ for the separate coupling in §8.

At an even date $v'$ the grid integer $j$ stands for odd count
$v'/2+j$. Use the updates in L14124, proof §4. On the active
step read the actual departure word of length $l$ from
$$
 x_{n_t}(s,j),\qquad
 x_z(v',j)=\lfloor 3^{v'/2+j}2^{-v'}z\rfloor .
$$
Use its odd count minus $l/2$ as the increment. On an ordinary
step of length $a'$ at $v'$ use the low $a'$ bits of
$x_{n_t}(v',d_{v'})$, where $d_0=0$ and
$d_{v'}=-\lceil K^{2/3}\rceil$ otherwise. Multiply by
$3^{j-d_{v'}}$ and use the resulting count of odd departures
in $a'$ steps minus $a'/2$. Start at $j=0$, clip and round
on the finite grids, and hold the last output $j_*$ from
$t_0$ to $t_*$. In the ideal experiment the ordinary words
and the active word are independent fair words, independent
of $M,b$. In particular the ordinary increments before
rounding have centered binomial laws. Write $\mathbb E^\circ$
for expectation over ideal words at fixed $b$.

### The interval test

Write $a=\lceil4m+\sqrt d\rceil=o(K)$, $h=\lfloor\sqrt K\rfloor$.
For incoming $j$ define the indicator $\phi_j$ on the active
departure word by the following tests.

* Require $b_{p'}=1$ and $J_i=c+B_{p'}-s/2-j$.
* Take the suffix $U$ of length $a$ ending at $i$. Require
  at least $m$ ones in $U$. Let $z$ be its affine offset
  modulo $3^m$. This determines the output residue since
  the input coefficient vanishes modulo $3^m$.
* Choose $D_1>B+3$. Apply the branches of the last $h$ fresh
  driver bits to zero. Require the result to lie in $I_z$
  trimmed at each end by $2d^{-D_1}$, discarding empty intervals.

At a replacement cut the normalized intercept equals
$$
 V_{p'}(b)+3^{B_{p'}}2^{-p'}(M/2^K+A/X)+3^{-d} V_t(e),
$$
where $e$ is the parity word of $n_t$. The last term is at
most $3^{-d}(3/2)^t$ and $A/X\le 2^{-\gamma K+o(K)}$.
The preceding affine output differs from the suffix test
value by at most $d^{-D_1}$ except with probability smaller
than any inverse power of $d$. Indeed the expected square
root of the slope of one fair bit is
$\chi=(1+\sqrt3)/(2\sqrt2)<1$, giving bounded half moments
and a factor $\chi^h$ on the discarded input. This estimate
uses no conditioning on the cut.

The fair suffix value hits a prescribed interval of length $w$
with probability $O(w)$. Start the same suffix also at the
stationary law $f$ of L14124, proof §5. The same contraction
and the bounded density give this estimate, and $O(d^{-D_1})$
for a boundary neighborhood of that order.

Let $G_t(b)$ be the probability of the last two tests on a
fair suffix $U$, multiplied by $[b_{p'}=1]$. Thus
$\mathbb E_b G_t(b)\ll w$. The peak bound on the free middle
count, since $i-r_0-a\gg K$, gives
$$
 \mathbb E^\circ\phi_j\ll_l G_t(b)/\sqrt K .                   \tag{5a}
$$
This holds also on fixing the first $r_0$ active bits. The
subscript allows dependence on the fixed ratio $l/K$.
For every prescribed $j$ we also have
$$
 \mathbb E_{b_{>\ell}}\mathbb E^\circ\phi_j
                 \ll_u w/\sqrt d                              \tag{5b}
$$
given any first $\ell$ fresh bits. Fix the active word and
last $h$ fresh bits. The count equality specifies one binomial
value among at least $ud/3$ remaining fresh bits. Use its peak
then average the suffix value. The constant in (5b) does not
grow as $\xi$ decreases.

## 6. Certifying a predicted cut

Fix $t$ and the fresh word $b$. Use the single progression $n_t$
throughout, including after the active interval. On the sampled
integers test $\phi_j$ at the incoming exponent $j$ and require a
miss at $x_{n_t}(t_*,j_*)$, with $j_*$ the final grid value. We
compare this prediction to the ideal experiment and bound the
mass of predictions on which a local comparison fails.

Use the words, fractional partitions and grid updates of
[[theory/models_computation/tao_power_rate/L14124_visitor_fractions_after_a_reflected_cut/_proof|L14124, proof §§3 and 4]].
The change $c-K/2=O_{B_0}(\sqrt K)$ shifts $\log q$ by
$O_{B_0}(\sqrt K)$. With $t_*$ set using the changed $\log X$,
the active frequency still exceeds one by an exponential factor
and the terminal floor has slope $2^{-K/2+O(\sqrt K)}$ in $M$.
All spacing margins are proportional to $K$. The translated count
in $\phi_j$ leaves the peak bounds unchanged. Choose the grids
independently of $b$. Keep the number of steps and the lower
bounds on their lengths in units of $K$ through $t_0$ fixed
as the final gap shrinks. For uniformity in $t$ one can pass to
a subsequence with $t/d$ converging and use fixed subdivisions
on either side of the active interval.

### Weighted projection

Fix a list of grid values. Write $H_i$ for the indicators of the
prescribed ordinary updates. For any $\eta>0$ at fixed grids the
cost of replacing these by their sparse projections against
$\phi_j$ and any remaining factor bounded by one is at most
$$
       \eta\,\mathbb E^\circ\phi_j+C_\eta 2^{-\kappa_\eta K}
                                                               \tag{6a}
$$
for sufficiently large $d$, with $\kappa_\eta>0$. Here and below
the subdivision may depend on the tolerance. The same estimate
holds for any test of the active word between zero and one, using
its own fair mean.

Indeed use the comparison without the leading bin on one whole
ordinary interval and the active interval. Even for touching
intervals their words are independent and fair. If the ordinary
interval comes first, the active word is uniform given the
preceding data. If it comes immediately after the active interval,
its starting fraction can depend on the active word. Given the
earlier fraction and active low bits, the next base bits are still
uniform by the odd multiplier. The composition argument of
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_proof|L13794, proof §4]]
works uniformly for a fixed starting fraction. The displacement
bounds are uniform and each intermediate fraction is known before
reading the next bits. The whole word and its subdivision words
use only the permitted fractional partitions.

Thus with weight $\phi_j$ the squared error of one projection is
arbitrarily small times $\mathbb E^\circ\phi_j$ plus exponentially
little. Indeed on $n$ subdivision words the resampling sum is
$O(\sqrt n)+o(1)$ at fixed $n$, so retaining components on at
most $n^{3/4}$ words costs $O(n^{-1/4})+o(1)$ in squared norm.
Expand the square of any preceding product of projections. Each
term uses $O(n^{-1/4}K)$ ordinary bits at fixed grids and fits the
sparse comparison for large fixed $n$. The weighted squared norm
is at most $\mathbb E^\circ\phi_j$ plus exponentially little by
independence and contraction of each orthogonal projection.
Weighted Cauchy-Schwarz gives (6a).

Now expand against the active update and the terminal test using
the comparison with the leading bin. Bins meeting floor jumps
cost exponentially little by L14124 §4. The projections preserve
the means of the composed indicators, which agree with the
single-step means up to $o(1)$. This gives the ideal prediction
with independent centered binomial increments on ordinary steps,
a fair active word and an independent uniform $M$. The error in
the means multiplies $\mathbb E^\circ\phi_j$ by independence.
Thus (6a) applies with arbitrarily chosen tolerance per list.

### Incoming failures

Fix $0<\zeta<1$. As in L14124 §4 take the grids up to $s$ with
total ideal clipping probability at most $\zeta^2$, mesh at most
$\zeta\sqrt K$ and sum of local failure and clipping probabilities
on the sampled integers at most $\zeta+o(1)$. This sum ranges over
all deterministic inputs at each step. Choose ranges first and
then meshes at each step in time order using L13794 (4),(5).

For one of these bad events $E$, write $H_\alpha$ for the product
of the incoming indicators along history $\alpha$, ending at
$j_\alpha$. In
$$
       \sum_\alpha\mathbb E_M[{\bf1}_E H_\alpha\phi_{j_\alpha}]
$$
replace each $\phi_j$ by its fair conditional mean given the
first $r_0$ active low bits. To justify this, project the incoming
indicators by (6a). Include the whole local event in each expanded
term without the bin. Its ordinary interval and delay, the active
interval and the sparse additional cells fit the $K/64$ budget.
Join overlapping readings into runs with the required fractional
cuts. Take $r_0$ a small fixed rational fraction of the common
incoming step length before rounding and use a common subdivision
with consistent even rounding. Take subdivision counts that are
not multiples of the reduced denominator of the delay fraction.
All readings apart from the active test end by $s+r_0$. Given
the exact initial fractions and the base bits through there,
the remaining active bits are fair by the odd triangular map.
This conditioning uses no partition indices. This proves
equality in the comparison law. Undo the projections by (6a) against the conditional
mean.

The clipped histories partition the sample even on $E$. By (5a)
the conditional mean is at most $C_l G_t(b)/\sqrt K$ pointwise.
Thus the sum costs at most this bound times $\Pr_M(E)$ up to the
projection errors. Sum over $E$ just once and then average $b$.
The cost is $O_l(\zeta+o(1))w/\sqrt K$ apart from those errors.

### Active and later failures

At the active step allow for every possible incoming $j$ when
choosing the range. In the local comparison split the first $i$
fair departures into two nearly equal parts and take the remaining
$l-i$ as a third part. A large centered count forces a large
deviation on one part. For a deviation in either of the first
two parts use the other for the count peak. For the third use
the first. Reserving $U$ still leaves $\gg K$ free bits. Given $U$
the fresh real suffix test costs $O(w)$ on averaging $b$. The tail
on the tested part thus makes the clipping cost arbitrarily small
in units $w/\sqrt K$. Deviations above $K^{2/3}$ cost less than any
inverse power even without the test.

On the covered range, given the active word and fraction, the
delay bits are fresh. With rounding error at most $D'$ the
failure bound in the proof of L13794 (5) is
$O((1+D'+\sqrt{V_l})/\sqrt{r_0})$, where $V_l$ is the active
offset. Delete the contribution from the first half of $i$ at
exponentially small cost in half moment by contraction. That half
now supplies the count peak, giving
$\mathbb E_{b,\circ}[\phi_j\sqrt{V_l}]\ll_l w/\sqrt K$
by the bounded half moment and the fresh real suffix bound.
Transfer only the bounded failure test. Take the mesh sufficiently
fine after counting the inputs.

For each later step read its whole interval and delay with the
active word. The same fixed-fraction argument gives the ordinary
L13794 bounds times (5a), up to exponentially little. Allow for
both active and current inputs in time order. Decrease the final
gap last, using $O((1+\sqrt{t_*-t_0})/\sqrt{r_0})+o(1)$ for
keeping the exponent unchanged. Choose all projection tolerances
after counting the lists. With $d$ tending to infinity first the
total error per date can thus be made arbitrarily small in units
$w/\sqrt K$ at fixed $\xi$.

On success the incoming paths agree in state and adjusted count
by $s+r_0<t$. Thus $T^t n_t=T^i x_{n_t}(s,j)$ and
$J_t(n_t)=s/2+j+J_i(x_{n_t}(s,j))=c+B_{p'}$ on the prediction.
This gives a replacement cut and $U$ gives its trits. The active
and later comparisons preserve the miss indicator by invariance
under $T$, even for overlapping delays. Together with the trimming
bound of §5 this certifies the desired replacement event without
estimating unpredicted cuts.

## 7. The first driver word

Fix $b$ and one incoming history ending at $j$. Let $H_{\rm pre}$
be the product of its update indicators. Put $y=[-3^{-c}M]_{2^K}$
using the least residue, lifting zero to $2^K$. This gives a
uniform binary period with the same first $K$ parities as $Y$.
For any indicator $F$ of $J_K(y)$ and the last $h$ of those
parities we claim
$$
 \mathbb E_M[F H_{\rm pre}\phi_j]
   =\mathbb E F\,\mathbb E^\circ H_{\rm pre}\,\mathbb E^\circ\phi_j
       +O(\varepsilon)\mathbb E^\circ\phi_j
       +O_\varepsilon(2^{-\kappa_\varepsilon K}).              \tag{7a}
$$
The tolerance is arbitrary as in (6a). We use no leading bin
here and read $z'=n_t$ only through the active interval.

### Two comparisons without the bin

Use the words and run partitions of
[[theory/models_computation/tao_power_rate/L14126_first_hit_histories_at_reflected_cuts/_proof|L14126, proof §§6 and 7]].
Write $R=\lceil K^{2/3}\rceil$, $p_v=v/2-R$ at positive cell
starts and $p_0=0$. The base at $v$ is $3^{p_v}2^{-v}$ times
the input. Join touching or overlapping readings on each row.
Use fixed subdivisions with consistent even rounding, lengths
and positive gaps within a row proportional to $K$, including
positive distances from zero. We need the following comparisons
with exponentially small error in summed absolute mass.

1. Read only the active word on $z'$ and any runs on $y$ of total
   length below $K/8$, allowing both endpoints $0,K$. The active
   word is fair and independent of the actual $y$ observations,
   including their fractional partitions.
2. Read the active word and earlier ordinary cells on $z'$, and
   ordinary cells on $y$ in $[\eta K,K]$ for fixed $0<\eta<1/10$.
   Take total ordinary length below $\eta K/128$. The disjoint
   cell words and the active word are independent and fair.

Prescribe $M$ modulo $2^{a_0}$ for the initial run length $a_0$,
zero if absent, on $y$ in case 1 and $z'$ in case 2. Its word
is exactly uniform by oddness. For the remaining runs of starts
$v_i$ and lengths $a_i$ put $T_i=v_i+a_i-a_0$. Use indices
$|h_i|\le 2^{a_i+\lambda K}$ with $2\lambda K$ below the positive
gaps and distances above. Choose $\lambda>0$ small enough that
$a_0+\sum_i(a_i+2\lambda K)$ is below $K/5$ in case 1 and $K/8$
in case 2. In case 2 require the same sum omitting the run
containing the active cell to be below $\eta K/16$.

Compare to independent uniform run circles on $z'$ times the
actual conditional marginal on $y$. Only indices with a nonzero
$z'$ term need consideration. As in L14126 §7 put
$$
 P_i=h_i q3^{p_{v_i}}2^{-T_i}\quad(z'),\qquad
 S_i=-h_i3^{p_{v_i}-c}2^{-T_i}\quad(y).
$$
The frequency in steps of $2^{a_0}$ is the sum with the power of
three in $S_i$ read modulo $2^{T_i}$ by odd inversion, since
$v_i+a_i\le K$ on $y$. Subtract its nearest integer to get $D$.
Then $D$ is integral at three and $Z=D-\sum P_i-\sum S_i$ is
integral at two.

Pass to a subsequence fixing the support and omit zero terms.
As in L14126 §7 the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
turns a product saving $2^{-\Omega(K)}$ at infinity, two and
three into a fixed rational relation on a further subsequence.
The heights are $2^{O(K)}$. Clearing common denominators at two
and three preserves the product. In dimension one use the product
formula. Within either list the valuations at two lie
in $[-T_i,-v_i+a_0+\lambda K]$, separated by linear margins.
Hence neither list has a fixed relation.

Every $P_i$ has log magnitude at least
$\theta(d-c)-\gamma s-\theta R-a_i+a_0>K/4$ eventually since
$s<d/2$ and $K<d/8$. Thus $|\sum P_i|>2$ eventually. Otherwise
replace the largest coordinate form at infinity by the sum on
this list, keeping coordinate forms elsewhere. The product is
at most $2\prod_i|h_i|/\max |P_i|$, giving the forbidden saving.
Each $S_i$ is exponentially small in real size since $p_{v_i}<c$
and $v_i-a_0-\lambda K$ is linearly positive. Thus $Z\ne0$.

In case 1 the sole $P_i$ has valuation at two linearly below
all the $S_i$ valuations since $s>K$ by a proportional margin.
In case 2 multiply any fixed integral relation on both lists by
$2^K3^c$. The $S$ side becomes an integer of size $O(2^K3^c)$
while the $P$ side has valuation at three at least $d$, even
with a dyadic denominator. This forces both sides to vanish.
Thus there is no fixed relation on the combined lists. This
argument allows late $S_i$ integral at three.

A relation involving $Z$ would make a nonempty fixed integral
combination of the two lists integral at two. Separation excludes
this in case 1 and for $P_i$ alone. In case 2 with an $S_i$,
use just the participating terms. Replace one coordinate form
at two by the combination, keeping coordinate forms elsewhere.
If the active run participates use it, saving at least
$K-a_0-\lambda K-\eta K/128$ bits since it starts no earlier
than $s-\eta K/128$. Otherwise use an $S_i$, saving at least
$\eta K-a_0-\lambda K$ bits. These beat the respective index
costs $K/8$ and $\eta K/16$, contradicting the combined test.
Finally replace the $Z$ form by the sum at infinity and three.
The product is at most $|D||D|_3|Z|_2\prod_i|h_i|\le |D|2^{K/5}$.
Hence $|D|>2^{-K/2}$ eventually.

Geometric summation costs $O(2^{a_0-K/2})$ per index with at
most $2^{K/5-a_0}$ indices. After the independent Fejér noises
of L14126 §7 the two densities differ uniformly by exponentially
little. The noise tails beyond $2^{-a_i-\lambda K/2}$ and the
mass this close to the $2^{a_i+o(K)}$ boundaries are exponentially
small also for the $y$ marginal. Indeed each such circle is
uniform on a grid of denominator $2^{T_i}$ by odd inversion,
with $T_i>a_i+\lambda K$ by a linear margin. Remove the noises
and read the words by the odd multipliers within runs. In case 2
the $y$ cells are exactly fair and independent given the initial
prescription since they start beyond $a_0$. This proves both
comparisons after averaging that prescription.

### The count and the last bits

First approximate $F$ in ordinary second norm. Use the product
composition of
[[theory/models_computation/tao_power_rate/L14123_mixing_at_a_fixed_reflected_level/_proof|L14123, proof §6]]
on an initial length $2\lceil\eta K/2\rceil$ and $n$ nearly equal
cells in the rest, right up to $K$. Initialize with the centered
initial count. A later cell of length $L$ and word $W$ sends
$a$ to $a+J_L(3^{R+a}W)-L/2$ on $|a|\le R$, fixing it outside.
Read also the last $h$ departures on the final cell.

At each positive boundary the true centered count has magnitude
at most $R/2$ and the offset at most $K^4$ except on $o(1)$
mass. On the unread quotient the two inputs have the same odd
slope and displacement at most $K^4+1+3^{2R}$ as there. Use the
displacement estimate by halfway through the final cell, still
at cost $O(\sqrt{(1+R)/L})$. Thus the last bits agree too.
For the common suffix comparison of length $L'$ use this same
argument on each input and absorb the two pure power inputs
by $L'-h$. Since $h=o(L')$ at fixed subdivision, failure for
$|a|,|a'|\le R/4$ still costs $O((1+|a-a'|)/\sqrt{L'})+o(1)$.

Starting the later composition at zero thus costs $O(\sqrt\eta)$
in probability up to $o(1)$ by the initial count variance.
Resampling cell $i<n$ changes its output by $O(\sqrt{K/n})$
in mean by the binomial increments. The variance bound discards
outputs beyond $R/4$ at cost $o(1)$. Thus the squared test changes
sum to $O(\sqrt n)+o(1)$ by summing $O((n-i)^{-1/2})$ and charging
one on the final cell. Keep orthogonal components on at most
$n^{3/4}$ words as in L14123 §6. This gives a finite sum $P$ of
bounded terms with $\|F-P\|_2\ll\eta^{1/4}+n^{-1/8}+o(1)$.
Take $\eta$ small and then $n$ large enough that each term uses
less than $\eta K/512$ bits.

We need this squared error with weight $\phi_j$. Fix $P$ first.
In $F-2FP+P^2$ case 1 transfers $P^2$ directly. For $F$ alone
or multiplied by one summand of $P$ use a separate rounded grid
on $y$ as in L14124 §4. Use steps proportional to $K$ below
$K/128$ and a proportional delay shorter than half the last step. Lift $y$ by $2^K$ for
positivity, preserving all observations ending by $K$. The base
bits on each step and delay are uniform given the earlier bits
by oddness. Thus L13794 (4),(5) at fixed starting fraction give
arbitrarily small total marginal failure as in §6, summed over
deterministic inputs. Round through the penultimate update.
On the last step use the unrounded count and last bits at the
incoming grid input. The preceding delay ends before those bits.
Each local failure including clipping uses a single run through
its delay with the fractional cuts. By case 1 its weighted cost
is its marginal probability times $\mathbb E^\circ\phi_j$ up to
exponentially little. Set tolerances after bounding the summand.

For each grid history project its indicators as in (6a), including
the bounded final test. In
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_proof|L13794, proof §§3 and 4]]
use halfway absorption for the final cell and for passage to the
single base map, and the shortened common suffix as above.
Case 1 applies on a whole step for the squared difference and on
sparse squares for preceding products. Keep the fixed summand
bounded during these replacements. After expansion use case 1
again with that summand included, refining subdivisions so the
union length stays below $K/8$. Undo all replacements on the
actual $y$ marginal. Thus $\mathbb E_M[(F-P)^2\phi_j]$ equals
$\|F-P\|_2^2\mathbb E^\circ\phi_j$ within (6a) to arbitrary
accuracy. No auxiliary history count multiplies $\|F-P\|_2^2$.

Use weighted Cauchy-Schwarz to replace $F$ by $P$ in (7a).
Project $H_{\rm pre}$ by (6a) with this bounded $P$. Apply
case 2 after expansion with sufficiently fine subdivisions.
Return the ideal update means and replace $\mathbb E P$ by
$\mathbb E F$. This proves (7a).

## 8. Coupling on the predicted event

Retain $|J_K(Y)-K/2|\le B_0\sqrt K$ and $V_K(Y)\le V_0+1$
for large fixed $V_0$, writing $V_K(Y)$ for the branch offset.
It suffices to test the last $h$ bits for offset at most $V_0$,
except at exponentially small cost in $h$ by the half moment.
Use (7a) on the discarded count or suffix, dropping all tests
after $\phi_j$. The ideal incoming probabilities sum to one and
are independent of $b$. By (5b), Chebyshev and the half moment
the loss is $O_u(B_0^{-2}+V_0^{-1/2})w/\sqrt d$ up to arbitrarily
small error in these units at fixed $\xi$.

Put $g=J_K(Y)-c$, so $0\le g\le2B_0\sqrt K+1$. By
[[theory/models_computation/tao_power_rate/L14124_visitor_fractions_after_a_reflected_cut/_proof|L14124, proof §2]]
the actual level at $K$ is $g$ below the replacement level
$D'=d+J_K(x)-c$. Take the replacement second input $y'$ with
the first $\ell=\lfloor ud/2\rfloor-K$ fresh parities of $b$.
Use the same first input $T^K x-3^{D'}y'$ on both rows. Only its
binary residue matters. By L14124 (3) the actual second input is
$3^g y'+W_g$ with
$$
        W_g=T^K Y=-3^g M/2^K+V_K(Y)\in\mathbb Z .
$$
Indeed $W_g$ is dyadic and has odd denominator. Both second
inputs are uniform modulo $2^\ell$ given $M$ by oddness.

Given the leading bin of $M$ take a representative $v'$ of $M/2^K$
in it. Put $I_g=-\lfloor3^g v'\rfloor$. The bin error times
$3^g$ is exponentially small, so $W_g=I_g+h'$ with $|h'|\le V_0+4$.
For all $g$ in the range above compare $y'$ with $y'+I_0$, then
each $3^g y'+I_g$ with the next such input, and each with all its
listed integral translates. Every slope on $y'$ is odd.
Since $|I_{g+1}-3I_g|\le2$, by
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744(b1)]]
as in L13794 §1 the union of failures costs
$O_{V_0}((1+B_0\sqrt K)/\sqrt\ell)$ on each bin. Lift $y'$ for
positivity. State and adjusted count equalities are independent
of the lift and compose at $\ell$, giving
$J_\ell(y')=g+J_\ell(3^g y'+W_g)$. Thus levels agree, then
intercepts agree by the common first input and equal second
states. Neither row can die by $t$. Use common fresh bits later.

The union test uses just the bin and the first $\ell$ fresh bits.
Apply (6a) to the incoming histories without $F$, then the binned
comparison of L14124 §3. The bin is independent of both words
and grids there. Sum the ideal history probabilities and apply
(5b) given those $\ell$ bits. Averaging the union test now costs
$O_{u,V_0}(B_0\sqrt\xi)w/\sqrt d$ up to arbitrarily small error
in the same units. This requires no count estimate within a bin.

## 9. The real test and the ordinary mean

In the ideal experiment fix $b$ and the grid outputs, ending
with exponent $j_*$. By
[[theory/models_computation/tao_power_rate/L14124_visitor_fractions_after_a_reflected_cut/_proof|L14124, proof §5 (8)]]
the terminal miss test uses
$$
 \left\lfloor H W\right\rfloor,\qquad
 H=3^{t_*/2+j_*}2^{-t_*} X\,2^{p'}3^{-B_{p'}},\qquad
 W=V_{p'}(b)+3^{B_{p'}}2^{-p'}W_0 ,
$$
where $W_0$ is independent uniform on $[1,2]$. Indeed first
put $M=\lfloor 2^K W_0\rfloor$. The floor changes on replacing
$M/2^K$ by $W_0$ with probability at most
$(2+3^{t_*/2+j_*}2^{-t_*}X)2^{-K}$ by counting crossings.
Removing $A/X$ costs at most $2A/X$ by translation. Both
errors are exponentially small. The cell and the miss must
use the same real draw. We next replace the trimmed suffix
test by $W\in I_z$.

For each prescribed $U$ the ideal weight of the count test
and that suffix, summed over all grid histories at fixed
$b$, is at most $O_l(2^{-a}/\sqrt K)$ by the earlier count
peak. The ideal weights including the grid outputs depend on
$b$ only through $B_{p'}$ and its last bit once the real test
is removed. At fixed $U$ the real boundary and contraction
bounds of §5 thus give total cost $O_l(d^{-D_1}/\sqrt K)$
after averaging $b$ and summing over $U$. This is $o(w/\sqrt d)$.

### The count on a common interval

Put $n=p'-1$ and let $F_{n,k}$ be the subdensity of
$V_n(b)+3^k2^{-n}W_0$ on $B_n=k$. Write
$\pi_n(k)=2^{-n}\binom nk$, extended by zero. For any interval
$I$ of length at most $w$ we have uniformly
$$
          \sum_k\int_I |F_{n,k}(y)-\pi_n(k)f(y)|\,dy=o(w).
                                                               \tag{9a}
$$
The same $I$ is used for every count.

Let $J$ be the uniform density on $[0,2^{-n^{1/4}}]$. For
each fixed $P$ the smoothing step of L14124, proof §5, gives
$$
       \sum_k\|F_{n,k}-F_{n,k}*J\|_1\ll_P n^{-P}.
$$
Indeed [[theory/models_computation/tao_power_rate/L13786_real_offset_density/_proof|L13786, proof (4)]] allows any fixed
inverse log power $L$ in the squared integral estimate.
Choose the count deviation parameter there as in L14124, proof
§5, small enough for that $L$. The middle frequency contribution
to the sum of squared norms is $O(n^{1-L/4})$ and both outer
ranges cost less than any inverse power. Use Plancherel and
Cauchy-Schwarz on $n+1$ counts and $[0,n^{2P+2}]$, taking $L$
large in terms of $P$. The bounded aggregate half moment
controls the remaining tail.

Use $P>B+2$ and replace the state before the final
$r=\lceil n^{1/3}\rceil$ bits by an independent draw from $f$,
keeping the count. As there, the summed first norm after
smoothing changes by $O(2^{n^{1/4}/2}\chi^r)$. The output now
uses only the suffix, the stationary draw and the smoothing.
For each suffix count $k'$ replace the law of
$k'+\operatorname{Bin}(n-r,1/2)$ by that of
$\operatorname{Bin}(n,1/2)$. The cost in first norm is
$O(r/\sqrt n)$ uniformly by telescoping translates of the
prefix law. Multiply by the conditional mass on $I$ before
averaging the suffix. The average mass is $O(w)$ since $f*J$
is bounded by $\|f\|_\infty$ by stationarity. This gives (9a)
with $f*J$ in place of $f$.

### Step approximation on each interval

For every $\eta>0$ approximate $f$ by a fixed iterate of the
operator of L13786 (1) on a Lipschitz probability density
supported on $[1,2]$. The uniform error is at most $\eta$.
Truncate every gap in the iterate at $\lceil(B+3)\log d\rceil$.
Each discarded portion costs $O(d^{-B-3})$ in first norm,
since a gap $g$ has integral weight $2^{-g}$. The retained
terms number at most $(\log d)^{O_\eta(1)}$. Each is the
original bump composed with an affine map and multiplied
by $3^{-k}$ for $k$ iterations. Approximate each term by
nonnegative steps to uniform error at most $\eta$ divided
by the number of terms. This still takes at most a fixed
power of $\log d$ steps at fixed $\eta$.

The step function is bounded and supported in a fixed compact
interval depending on $\eta$. Convolving it with $J$ costs
less than every inverse power in first norm by the number of
jumps and the support of $J$. The other errors on $I$, before
or after convolution, cost $O(\eta w)+o_\eta(w)$. Letting
$\eta$ decrease proves (9a).

Append the final bit one, so (9a) gives on the chosen interval
the density $\frac12\pi_n(B_{p'}-1)\psi$ up to $o(w)$ summed
over the counts. For each fixed $U$ this interval is common to
all counts. Thus even with the count-dependent miss test and
all final exponents the preceding peak bound makes the summed
error $o(w/\sqrt K)$ after summing over $U$. Discard
$|B_{p'}-p'/2|>K^{2/3}$ by the binomial tail. Otherwise
$\log H=\delta K+\gamma p'+o(K)\asymp d$ at fixed $\xi$.

Return to the miss indicator $F$ of §2, set to zero on nonpositive
integers. Uniformly for these $H$ and intervals $I$ of length at
most $w$,
$$
       \int_I F(\lfloor Hy\rfloor)\psi(y)\,dy
            =(1-p)\int_I\psi(y)\,dy+o(w).                     \tag{9b}
$$
Use the same step approximation with the last affine map
applied. Its support lies in a fixed compact interval starting
at $1/2$. Split at powers of two, intersect with $I$, and drop
pieces shorter than $d^{-B-2}$ at total cost $o_\eta(w)$.
On each remaining piece, endpoint rounding costs $O(1/H)$
in the integral for unit weight. The logarithmic width after
scaling by $H$ meets (2a) with a larger fixed exponent, for
instance $B+3$. The first norm of the step approximation
on $I$ is $O(w)$, so the uniform mean error costs $o(w)$ for
fixed $\eta$. Let $\eta$ decrease. This proves (9b) and
removes the terminal miss test at the same per-date precision.

## 10. Restoring the trits and the date

Sum out all updates after the active count test. At fixed
incoming exponent and driver count write $k$ for the required
number of ones through $i$. Replace the joint mass
$$
          2^{-a}\pi_{i-a}(k-|U|_1)
             \quad\text{by}\quad 2^{-a}\pi_i(k).
$$
The cost summed over $U$ is $O_l(\sqrt a/K)$, using an
independent copy of $U$ and the maximum adjacent difference
$O(1/(i-a))$ of the binomial masses, by their successive
ratios and Stirling's formula. The real weight is now
$O(w)$ uniformly, making this $o(w/\sqrt K)$. The probability
of fewer than $m$ ones in the independent $U$ is exponentially
small in $a$. Read the bits backwards, extending with fresh
bits if necessary. The first $m$ gaps then give the independent
law $\lambda_m$ since only these ones enter the offset modulo
$3^m$. The desired factor multiplying the ideal cut probability
is therefore
$$
             (1-p)\sum_z\lambda_m(z)\int_{I_z}\psi .
$$

In that probability remove the incoming clipping and rounding.
Couple to the same independent fair increments, giving clipped
histories probability at most $\zeta^2$ and otherwise count
displacement at most $M_0(\zeta\sqrt K+1)$ for the fixed
number $M_0$ of updates. The active peak and adjacent difference
bounds cost $O_l((\zeta^2+M_0\zeta)/\sqrt K+M_0/K)$.
The multiplier just displayed is $O(w)$. The unrestricted
first count now has law $\operatorname{Bin}(t,1/2)$ independent
of $b$. Complement the first $p'-1$ driver bits. The probability
with final one and the count equality is
$$
                 \tfrac12\pi_{t+p'-1}(c+p').
$$
The deviation from the center is $c-K/2+1/2$. By Stirling the
ratio to $1/(2\sqrt{\pi t})$ tends uniformly to one as $d$ grows
and then $\xi$ decreases at fixed $B_0$.

For clarity about the limits, given an error allowance in
units $w/\sqrt d$ take $B_0,V_0$ large first. Decrease $\xi$
to pay for the coupling in §8 and the Stirling comparison.
At this fixed $\xi$ choose the grid tolerances small enough,
the final gap small after the grids, and the projection errors
small after counting all histories. Choose the density tolerance
with these parameters fixed. Take $d$ sufficiently large last.
Each remaining certified prediction is an actual cut with the
specified residue, interval and miss. This proves (1a), hence
(1). No estimate on the cost of omitting other actual cuts is
required.
