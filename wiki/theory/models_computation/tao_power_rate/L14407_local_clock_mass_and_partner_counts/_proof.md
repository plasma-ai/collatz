---
name: theory/models_computation/tao_power_rate/L14407_local_clock_mass_and_partner_counts/_proof
desc: |
  Compare two first entrance clocks on one real argument,
  then integrate their coincidence probability over the span
  of the prescribed delays. Two stops on the integer inverse
  walk transfer shrinking balls. Truncation in probability
  permits all heads in the partner counts.
tags: []
sources: []
created: 2026-12-23T03:01:30Z
updated: 2026-12-23T03:06:12Z
---

# theory/models_computation/tao_power_rate/L14407_local_clock_mass_and_partner_counts/_proof

***

Use the notation and finite-place assumption of
[[theory/models_computation/tao_power_rate/L14407_local_clock_mass_and_partner_counts/_index|L14407]].
Write $J_t(x)$ for the number of odd departures before $t$.
For the common real samples we use three files in the
accompanying paper, under `paper/parts/p02_two_starts/`.
We refer to `shifts_and_residues.tex` as Shifts,
`several_tracks.tex` as Tracks and `erased_digits.tex` as Digits.
The inverse walk used below is the integer construction of
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_proof|L14031 §1]].

## 1. Exact ties on one real interval

Fix a finite set $F$ of positive integers. The raw record
of a start is the first entrance date and site in $F$, or
a miss. We may select a subset of the entrance sites and add
a fixed integer depending on the site to the date on selected
hits. Call the result the selected clock. Let $p_F$ be the
ordinary density of selected hits. We use the finite-set part
of [[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]],
which in particular gives this density and tight fluctuations
of first dates on hits at binary height $H$, centered at
$H/\gamma$ and scaled by $\sqrt H$. Both conclusions hold
on fixed positive intervals scaled by $2^H$ by subtracting
initial intervals. The centers at the ends differ by $O(1)$.

Let $Z$ have a fixed absolutely continuous law supported on
a compact interval in $(0,\infty)$. Take integers $s\ge0$
with $s/\sqrt H\to u<\infty$ as $H\to\infty$. Use the two starts
$$
       \lfloor2^H Z\rfloor,\qquad \lfloor2^H3^s Z\rfloor .
$$
Then the probability that both selected clocks exist and the
second minus the first equals a fixed integer $a$ tends to
$$
              p_F\,{\bf1}_{a=0}\operatorname{erfc}(\sqrt\gamma\,u).
                                                                  \tag{5}
$$
On joint raw hits, except on an event of probability $o(1)$,
either both records are identical or the second date exceeds
the first by more than any prescribed fixed constant. We
prove these statements for uniform $Z$ on each fixed interval.
Approximation of the density in $L^1$ then suffices.

### Restart for records

We detail the extension of the proposition “Restart on a real
interval” in Shifts. Keep a bounded test of the two records,
of modulus at most one, unchanged under adding a common
integer to all finite dates. Misses are left fixed. At height
$w$ and signed exponent gap $d$, $|d|\le w^{0.62}$, take an
even length $0.02w\le n\le0.2w$. Use the count experiment
there with zero translations. In order of increasing exponent
its inputs are
$$
          U,\qquad 3^{|d|}U+\lfloor3^{|d|}\phi\rfloor ,
$$
where $U$ is uniform modulo $2^n$ and $\phi$ is independently
uniform on $[0,1)$. Write $J_1,J_2$ for their $n$-step counts
in the original order. In expectation we can replace
$(w,d)$ by $(w-n+cJ_1,d+J_2-J_1)$ and use a fresh common
real point independent of this experiment, with error $o(1)$.

Indeed, in “One-path comparisons” (a) of Shifts the equality
of sites at dates $n+\lfloor w/4\rfloor$ and $\lfloor w/4\rfloor$
holds above $F$ throughout both prefixes. This adds $n$ to
the new first date on each hit. Comparison (b) uses equal
dates and preserves the raw record on coalescence. Both
failure bounds therefore apply. Discard deviations of the
actual counts beyond $w^{0.51}$ from $n/2$, at exponentially
small cost, and round to the nearest multiple of
$\lceil w^{0.49}\rceil$. Comparison (a) costs $O(w^{-0.01})$
before conditioning on any count. There are $O(w^{0.04})$
possible rounded pairs.

For each fixed rounded pair use the average of the **joint**
test at one common point per bin of Shifts, of length
$2^{\gamma n+2n^{0.8}}$ in its smaller real input. For two
independent points in a common uniform bin, the probability
of changing either record is $O(w^{-0.1})$. In fact each
rounded argument traverses a length $L_1$ with
$\log_2 L_1=O(n^{0.8})$ per bin and a total length $L_2>2^{w/2}$.
A prescribed pair of floors has probability $O(1/(L_1L_2))$,
with $O(L_1)$ possible differences. At a fixed difference use
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
with count offset zero on $\lfloor w/4\rfloor$ bits over
the whole image interval. The bound is
$O(\sqrt{(1+\log_2 L_1)/w})$ plus an exponentially small
incomplete period. The paths stay above $F$ until comparison.
Summing this marginal cost over the rounded pairs after
dropping their count restrictions still costs $o(1)$.

These averages are bounded bin weights fixed before
conditioning on the fractional part. Step 3 of the proposition
in Shifts uses only these properties of the weights. Its
low-frequency bound and translation smoothing give error
$O(n^{-4})$ per exact count pair, summable over $(n+1)^2$
possibilities. This separates the count experiment from
the fresh point. Undo the bin averages on that point and
restore the exact exponents by (b), at cost $O(w^{-0.01})$
for rounding. Thus the restart keeps differences of dates.
Averaging the two tests on separate points would lose them.

### Separating the atom from the continuous part

Fix small $\delta>0$. Use the deterministic even block
lengths in the proof of “Accumulated counts at separated
exponents” in Shifts. They reduce the nominal height
$H-\gamma\sum n$ to $\delta H+O_\delta(1)$ in a fixed
number of steps at this $\delta$. We use only this
subdivision, with the restart just proved. Binomial
marginals put both height errors and the signed gap within
$O_{\Pr}(\sqrt H)$ of their nominal values at each restart.
Thus admissibility fails with probability $o(1)$.

For gaps $d=O(\sqrt H)$ we may drop the intercept
$\lfloor3^{|d|}\phi\rfloor$ in a block at cost
$O(\sqrt{(1+|d|)/n})=o(1)$ in the count law by L14135.
The slope is odd and permutes the low bits. An integral
lift by a whole period ensures positivity. Now apply
“Coalescing rows” in Tracks with both rows $(1)$, initial
exponents $0,d$ in the original order and scaling parameter
$H$. The extra common power of three there permutes the
uniform word, also when $d<0$ after reordering. In units
$\sqrt H$ and time $\gamma n/H$ each centered count has
variance rate $1/(4\gamma)$. The gap has variance rate
$1/(2\gamma)$ until first contact and then stays zero.
The one-block conclusion holds along every sequence with
converging scaled gap. The limiting gap transition is
continuous in the initial gap, by Brownian reflection.
Truncating to bounded scaled gaps and conditioning successively
therefore gives convergence of the final scaled gap to the
absorbed Brownian gap from $u$ at time $1-\delta$.

At the final independent real point let $g$ be the actual
remaining signed gap divided by $\sqrt H$. Use
$0<\eta<\delta^{1/4}$. On $|g|\le\eta$, comparison (b)
makes the raw records identical except at integrated cost
$O(\eta/\sqrt\delta)+o(1)$. The selected mass on the first
row tends uniformly to $p_F$ for these remaining heights.
On $g\ge\delta^{1/4}$ the two time centers are separated by
at least $c\delta^{1/4}\sqrt H/\gamma$, against marginal
fluctuations of order $\sqrt{\delta H}$. By L14131 the upper
limiting chance of joint hits without the stated strict
order and gap tends to zero with $\delta$. Apply each
marginal bound before requiring the other hit. These
comparisons may first restrict the two height errors to a
fixed multiple of $\sqrt H$, then let the multiple grow.

The limiting gap is nonnegative. Its positive density is
the difference of the normal densities from $u$ and $-u$,
bounded uniformly for small $\delta$. Thus $g<-\eta$ costs
$o(1)$ and the remaining range $\eta<g<\delta^{1/4}$ costs
$O(\delta^{1/4})+o(1)$. Take $H\to\infty$, then
$\eta\downarrow0$, then $\delta\downarrow0$. Reflection gives
the probability of absorption by time one as
$\operatorname{erfc}(\sqrt\gamma\,u)$. This proves the
raw order assertion and (5), since bounded site corrections
agree on identical records. The argument only took weak
limits at nonzero gap thresholds.

## 2. The measure on a head and its inverse cuts

By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
the supported heads are the odd $v$ prime to three with
$P(v)=v$, and $\pi_v\asymp1/v$. By the
[[theory/models_computation/tao_power_rate/L14200_selecting_partners_by_clock_differences/_proof|fixed-list limit of L14200 §§1 and 2]]
the head and phase laws exist. For the powers of five in the
statement they converge jointly to independent copies at
each fixed pool size. Indeed the phase used there is
$$
 \log_3(vD)\bmod1,\qquad D=\frac{x3^{J_h(x)}}{2^h v},
 \qquad v=P(x),\quad h=h(x).
$$
For a supported $v$, $P(x)=v$ means precisely strict arrival
at $v$. Writing an inverse path as $u_0=v$, $Tu_j=u_{j-1}$,
strictness means $u_j>2^{\sigma j}v$ at each positive date,
where $\sigma=1/128$. The product of the corrections
$1+1/(3u_j)$ at odd $u_j$ is $1+O(1/v)$ by geometric summation
and equals $1/D$ at the full duration.

At a unit $z$ (prime to three), use the integer walk of L14031
before imposing any constraint on $t-2J_t$. A cut is a strict
minimum of $\log_2 u_j-\sigma j$ over its own and all later
dates of the finite inverse path. The next cut from zero is the
last minimum over the positive dates. The portions between
successive cuts are complete blocks. Appending a strict path
at a cut preserves the decomposition through that cut.
The conditional probability of a specified block from $z$
to $u$ is $(z/u)\kappa_u/\kappa_z$. Here $\kappa_z\asymp1$
on units and vanishes on multiples of three. It is also
the limiting total mass of the duration-$t$ strict row,
with each strict arrival $x$ weighted by $z/x$.

For every odd unit $u$, let $b_u$ be the constant in
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]].
We need
$$
                   \kappa_u=2\gamma(\ln2)b_u                   \tag{6}
$$
even when $u$ is not a head. Strict arrivals through $X$
have density $2b_u/u$ in the limit, summing over initial
halvings. The count is $O(X/u)$ uniformly, using strictness
to bound the number of steps when $X/u$ is bounded. Partial
summation gives total weight $u/x$ asymptotic to
$2b_u\ln(X/u)$ at fixed $u$. In the duration row of L14031 §1,
the mass with $|J_t-t/2|>\eta t$ is $o(1)$ for each fixed
$\eta>0$, by truncating the absolutely summable shifts of
the fair binomial rows there. On the remainder
$$
             \log_2(x/u)=\gamma t+O(c\eta t+1)
$$
by the strict product estimate. Only $O(\log(X/u))$ rows
enter. Squeezing the duration cutoff between
$(\log_2(X/u)\pm O(1))/(\gamma\mp c\eta)$, with the two
sign choices, and sending $\eta$ to zero gives (6).

Start the integer walk with mass $\pi_v=2b_v/v$. Telescoping
and (6) give mass $2b_u/u$ for a specified history ending at
an odd cut $u$. Its extensions in the integer sample are
exactly the strict arrivals to $u$, including time zero.
The phase diameter of the extensions is $O(1/u)$ by the
strict product bound at $u$. This realizes $\mu_v$ by the
infinite walk. Indeed an even block end must be a single
doubling, since a final doubling strictly increases tilted
height. Runs of $s$ doubling blocks cost $O(2^{-s})$ by
telescoping. Hence the $j$th odd cut exists almost surely.
The densities of its countably many histories sum to $\pi_v$,
so finitely many exhaust all but arbitrarily little mass in
the limit. Their phase diameters are $O(2^{-\sigma j}/v)$.
Let $j$ grow. We always partition histories, even if their
phase images overlap.

For a finite comparison take $U$ uniform on $[0,1)$ and use
$x=\lfloor R3^U\rfloor$, adding one if the floor is divisible
by three. For odd cut $u$ with $R/u\to\infty$, the mass of
the same history is
$$
                    (1+o(1))\,2b_u/u                           \tag{7}
$$
uniformly. In fact the unrounded logarithmic weights are
$1/(x\ln3)+O(R^{-2})$ apart from endpoints. Rounding gives
multipliers $0,2,1$ in residues $0,1,2$ modulo three,
of mean one. Apply L13814 (1) with one ternary digit and
partial summation after any fixed number of initial
halvings. Doubling permutes the three residues. The
contribution after at least $j$ initial halvings is
$O(2^{-j}/u)$ by the uniform count. The endpoint error
$O(1/R)$ is negligible. This proves (7), including at $u=v$.

## 3. Duration tails and two cuts for shrinking balls

The block law has a uniform exponential length tail. For
a block of length $l$ from $z$ to $u$ with $j$ odd steps put
$w=3^j2^{-l}$. Then $wu=z+O(1)$ by the strict product bound
and $w\le2^{-\sigma l}$. Thus for each $j$ the possible $u$
lie in an interval of length $O(1/w)$, each of conditional
mass $O(w)$. Each $u$ specifies the path at this length.
For $t=\lfloor l/256\rfloor$ the minimum property of the
block end gives $T^t u\ge2^{-\sigma t}u$ for $l>1$. The
correction on these first $t$ forward steps is bounded by
the full product. Hence
$$
             cJ_t(u)\ge(1-\sigma)t-O(1).
$$
For large $l$ the proportion of ones exceeds $1/2$ by a
fixed positive margin. Each full period of $2^t$
consecutive integers gives all $t$-bit parity words once by
successive lifting. Cover the interval by full periods at
cost $O(1/w)$ integers since $1/w\ge2^{2t}$. A binomial
tail followed by summation over $j\le l$ proves the bound.

Write $H_v=\log_2(R/v)$. In the rounded sample of §2,
for $H_v$ large and $z\ge1$, some absolute $a_0>0$ gives
$$
 \Pr(P(x)=v,\ |h(x)-H_v/\gamma|>z\sqrt{H_v})
 \ll v^{-1}\exp(-a_0\min(z^2,z\sqrt{H_v})).                   \tag{8}
$$
Indeed all sites are units and a sample of mass $O(1/x)$
has walk cylinder mass comparable to $1/x$, even at an even
end. Each history has boundedly many cuts in $[R-1,3R+1]$
since each block multiplies the cut site by at least
$2^\sigma$. At such a cut of duration $t$,
$$
 t=O(H_v),\qquad H_v=\gamma t+c(t-2J_t)/2+O(1).
$$
In the block number, $t-2J_t$ plus a bounded function of
the node is a martingale by L14031 §1. Its increments have
uniform conditional exponential tails by the block bound,
so their conditional exponential moments at small real
$\lambda$ are bounded by $\exp(C\lambda^2)$ by centering
and Taylor expansion. Stop the exponential supermartingale
with either sign at the first excursion of size proportional
to $z\sqrt{H_v}$ through $O(H_v)$ blocks. Taking $|\lambda|$
a small multiple of $\min(1,z/\sqrt{H_v})$ proves (8).

Fix $k\ge2$, supported heads $v_0,\ldots,v_{k-1}$ and integers
$a_i$ with $a_0=0$. For phases $u_i$ consider
$$
 E(r)=\int\prod_{i=1}^{k-1}{\bf1}_{\|u_0-u_i-a_i\theta\|<r}
                           \prod_{i=0}^{k-1}d\mu_{v_i}(u_i).
$$
Let $E_R(r)$ be the probability in independent rounded
samples with the specified heads and the same phase tests.
Put $m=\log_2(1/r)$. Take $\log_2 R\asymp m$ with $Rr\to\infty$.
At fixed delays $d_i=h(x_i)-h(x_0)$ the tests require
$$
          \|U_i-U_0-(d_i-a_i)\theta\|<r+O(1/R),                \tag{9}
$$
where $U_i$ are the independent uniforms before rounding.
Given any one uniform coordinate the strips cost
$O_k(r^{k-1})$ over the others, integrating $U_0$ first
if needed. This ignores the actual head and date tests.

For $\max|d_i|>K\sqrt m$, charge to the arm farthest from
$(\log_2 R)/\gamma$ in duration. At deviation $D$ it has
$D>K\sqrt m/2$ and allows at most $(4D+1)^{k-1}$ delay
tuples. Integrate over the other arms first. By (8), since
the centers differ by bounded amounts at fixed heads,
the resulting cost divided by $b^{k-1}$ tends uniformly to
zero as $K\to\infty$ in upper limit. Indeed summing on
$D/\sqrt m$ in unit intervals gives a polynomial times an
exponential tail. The other tuples cost $O_{k,K}(b^{k-1})$,
or $o(b^{k-1})$ at fixed $K$ if one arm is restricted to
an event of vanishing marginal probability. Thus the whole
estimate is $O(b^{k-1})$ and the restricted version is
$o(b^{k-1})$, taking $K$ large last. This holds also at
radii asymptotic to $r$.

Stop at the first odd cut above $v_i2^A$ on each arm.
Overshoot by more than $D$ binary digits costs
$O((1+A)e^{-a_1 D})$ for some $a_1>0$. There are at most
$128A+1$ blocks up to the first crossing at any cut and
each inverse step grows by at most two. Apply the length
tail there. If the crossing is at an even end, include the
subsequent run of doublings and the length of the next odd
block. The latter tail follows by summing the conditional
block bound against the geometric run probabilities.

First take $A=D=Cm$, $R=2^{3Cm}$ with $C$ so large that
the discarded probability is $o(r^{k-1})$. On good histories
(7) is uniform and the diameter including finite extensions
is $o(r)$. For good cylinder tuples meeting the phase tests,
all finite extensions pass tests with radius $r+o(r)$.
Summing (7) proves $E(r)=O(b^{k-1})$ and the restricted
$o(b^{k-1})$ estimate for any one-arm event of mass $o(1)$
decided at this stop. Indeed (7) transfers the small
marginal mass too.

Now take
$$
 A=m+\sqrt m,\qquad D=\sqrt m,\qquad R=2^{m+3\sqrt m}.
$$
The overshoot event has probability $o(1)$ and is decided
at the preceding deeper stop by monotonicity of cut heights.
It costs $o(b^{k-1})$ in the infinite collision estimate.
The finite sample outside the good cylinders on each
specified head also has mass $o(1)$ since (7) transfers the
good mass and the full finite mass tends to $\pi_{v_i}$.
Use the finite restricted estimate there. Comparing the
remaining tuples in both directions sandwiches $E(r)$
between $(1+o(1))E_R(r(1\pm o(1)))$ up to additive
$o(b^{k-1})$. No rate of weak convergence is required.

## 4. Integration over the delays

We claim
$$
 \lim_{r\downarrow0}\frac{E(r)}{b^{k-1}}
 =\pi_{v_0}\frac{k2^{k-1}\Gamma(k/2)}{\sqrt\pi\,\beta^{k-1}}
            {\bf1}_{\text{all heads equal and all }a_i=0}.     \tag{10}
$$
Use the second $R$ of §3. For delay tuples with $d_0=0$
and $d_i/\sqrt m\to t_i$ finite, impose the ideal strips (9)
of radius $r$ before testing actual delays. Their mass is
$(2r)^{k-1}$. Rounding affects measure $O_k(r^{k-2}/R)$,
negligible relative to that mass. A change of radius by
$o(r)$ likewise costs a vanishing relative amount. Given
the ideal strips, put $l_i=d_i-a_i$. Then
$$
                    U_i=\{U_0+l_i\theta+e_i\}
$$
with $e_0=0$ and independent uniforms $e_i$ in $(-r,r)$
for $i>0$, independent of uniform $U_0$. Braces denote
fractional part. Each marginal is still uniform.

Use the raw records at $F=[1,B]\cap\mathbb Z$ for fixed $B$
above the specified heads. On a hit at $y$ assign head $P(y)$
and add $h(y)$ to the date. This recovers the true head and
date whenever the head is at most $B$, since that head itself
is in $F$. The chance of any incorrect recovery or missing
entrance tends to zero as $B\to\infty$ after $m\to\infty$.
Indeed (7) at each fixed head and total mass one give tightness
under the rounded marginals. Use these estimates under the
ideal strips before testing actual delays.

Replace each rounded start by $\lfloor R3^{V_i}\rfloor$,
$V_i=\{U_0+l_i\theta\}$. Wraps cost $O_k(r)$. For $i>0$ a
prescribed pair of old and new integers off wraps has
probability $O(1/(R^2r))$ by the density of $e_i$ and the
derivative of the logarithm. Displacements are $O(Rr)$.
For each fixed displacement, L14135 on
$\lfloor(\log_2 R)/3\rfloor$ bits gives exceptional fraction
$$
 O\left(\sqrt{\frac{1+\log_2(Rr)}{\log_2 R}}+R^{-2/3}\right)=o(1)
$$
on the full interval, including the incomplete period. Sum
over $O(Rr)$ displacements with the pair bound. For $i=0$
only the possible unit adjustment is needed. All paths
stay above $B$ throughout this comparison. Thus the raw
records are unchanged except with probability $o(1)$.

Put $l_*=\min_i l_i$, $n_i=l_i-l_*$ and
$U'=\{U_0+l_*\theta\}$. Split the unit interval at changes
of $K_i=\lfloor U'+n_i\theta\rfloor$. Then
$$
       R3^{V_i}=2^{n_i}3^{-K_i}R3^{U'}.
$$
Apply comparison (a) of Shifts at length $n_i$ with rounded
count $\lfloor n_i/2\rfloor$. The raw clock becomes $n_i$
plus the clock at $\lfloor3^{s_i}R3^{U'}\rfloor$ where
$$
       s_i=\lfloor n_i/2\rfloor-K_i,\qquad
       \frac{s_i}{\sqrt{\log_2 R}}
          \longrightarrow -\frac{\gamma}{c}(t_i-\min_j t_j).
$$
The error is $O((1+\sqrt{n_i})/\sqrt{\log_2 R})=o(1)$ by
fair parity counts up to the exponentially small endpoint
error. Use domination for the bounded log sampling density.
For the finitely many varying intervals pass on subsequences
to limiting endpoints and discard vanishing pieces. On a
surviving piece use the corresponding fixed absolutely
continuous law for $3^{U'}$ at cost $o(1)$.

The required adjusted date differences after this removal
are $a_i$ relative to arm zero, since $n_i-n_0=d_i-a_i$.
Apply §1 to pairs, absorbing the smaller exponent into the
height. Any fixed bounded difference on joint hits requires
identical raw records except on probability $o(1)$. Thus
unequal heads or nonzero shifts cost $o(1)$ conditionally.
Otherwise order by $s_i$. A selected tie of the two extremes
forces all intermediate raw dates to agree on hits by the
pairwise order. The tied sites agree too. Missing hits cost
a vanishing amount as $B$ increases, and the single selected
mass tends to $\pi_{v_0}$ by L13778. Hence (5) gives the
conditional factor
$$
     \pi_{v_0}\operatorname{erfc}
       \big(\beta(\max_i t_i-\min_i t_i)\big)
$$
in the equal case. This uses only two clocks at a time.

The limit holds along every converging sequence of scaled
delays, so the finite probabilities sum by Riemann sums on
compact boxes. The tails are controlled by (8) as in §3.
With $t_0=0$ the volume of span at most $z$ in the other
$k-1$ coordinates is $kz^{k-1}$. For minimum zero the volume
is $z^{k-1}$. For each other choice integrate the minimum
from $-z$ to zero, with the remaining free coordinates in
an interval of length $z$. Integrating the Gaussian tail
and including the strip width factor gives
$$
 2^{k-1}\frac{2\beta}{\sqrt\pi}
       \int_0^\infty kz^{k-1}e^{-\beta^2 z^2}\,dz
     =\frac{k2^{k-1}\Gamma(k/2)}{\sqrt\pi\,\beta^{k-1}} .
$$
This proves (10). With all heads $v$ and all shifts zero,
divide by $\pi_v$ to sample the center. At $q=k-1$ the
resulting limit of the $q$th moment is
$$
           (2/\beta)^q\frac{2\Gamma((q+3)/2)}{\sqrt\pi}.
$$
These are the moments of (1) by substitution in its density.
Its Gaussian tail determines the distribution, so the method
of moments proves (1). The $k=2$ bound also implies that
each $\mu_v$ has no atoms.

## 5. Conditional sampling of partners

For each fixed $M$ use the independent limiting draws
$(v_i,u_i)$ of §2, with joint one-arm law $\mu_v(du)$.
The finite deadline permits these draws for the first
rule by L14200. In particular the tilted date difference
gives $u_0-u_i$ modulo one in (2) before subtracting
$a\theta$. There is no boundary mass at either end of a
fixed window by atomlessness and independence.

For the second rule partition heads by component under
intersection of forward orbits. On a cyclic component let
$e_v$ be the first time from $v$ to the least cycle site.
On an escaping component fix one site $z$ there and put
$e_v=j-k$ whenever $T^jv=T^kz$. This is well defined by
absence of repeats. Translate each phase on head $v$ by
$-e_v\theta$ and call the resulting measure $\eta_v$.
For two heads in a component the first arrival difference
at a common downstream site on escape, or at the cycle
minimum, is the head date difference plus $e_{v_i}-e_{v_0}$.
Indeed a head cannot occur after visiting the cycle minimum,
since all subsequent tilted values would be larger.

On escape any common site gives the same difference.
On a cycle basin a smaller shared site than the cycle minimum
must be transient on both paths and adds the same remaining
time to that minimum. Thus once the indicated downstream
sites have been reached, the difference at the least shared
value gives the translated reference phase minus the translated
partner phase in (2). In the component of one every such
pair is discarded. The deadline suffices at fixed $M$ by
truncating to finitely many heads. On this finite set the
extra times to the chosen common sites are bounded, and
L14200 §2 leaves this much time outside an event of vanishing
probability, using $1/\gamma<5$. Exhaust the heads after
$X\to\infty$. Again all fixed arc boundaries are null.

Consequently for the second rule, conditional on reference
head $v$ in a component $C$ missing one and translated phase
$u$, the limiting count is binomial with $M$ trials and
probability
$$
                q_r(u)=\sum_{w\in C}\eta_w(B(u-a\theta,r)).
$$
For the first rule take all heads as one group and set
$e_v=0$ everywhere. We show in either case that under the
reference law $\eta_v/\pi_v$,
$$
 \frac{q_r(u)-{\bf1}_{a=0}\eta_v(B(u,r))}{b}
                     \longrightarrow0\quad\text{in probability}.  \tag{11}
$$
For each fixed $w$ other than the retained term, the integral
of its contribution against $\eta_v$ is $o(b)$ by (10) at
$k=2$. The translations only change the shift by an integer
multiple of $\theta$. Markov's inequality handles a finite
list. For an omitted tail measure $\tau$ of mass $\epsilon$,
partition the circle into equal cells of lengths between
$r/3$ and $r/2$. The sum of squared $\eta_v$ cell masses is
$O_v(b)$ by (10). Each cell meeting
$\{\tau(B(u-a\theta,r))>\delta b\}$ has mass above $\delta b$
under $\tau$ after translation and enlargement by $r$ on
each side. Bounded overlap permits $O(\epsilon/(\delta b))$
such cells. Their total reference probability is
$O_v(\sqrt{\epsilon/\delta})$ by Cauchy-Schwarz. Send
$\epsilon$ to zero to obtain (11).

For $Mb\to\lambda\in(0,\infty)$, (1) and (11) give
$Mq_r\Rightarrow\lambda Y$ at zero shift and convergence
to zero otherwise. At each $0<s<1$ the generating function
$(1-(1-s)q_r)^M$ therefore converges in law to
$\exp(-(1-s)\lambda Y)$ at zero shift, and to one otherwise.
Boundedness gives convergence of expectations. The chance
of any match among the discarded terms of (11) tends to zero
by the same argument, or by bounding it by one and by $M$
times their total mass. This proves the fixed-head statements.
Average bounded probabilities against $\pi_v$ to obtain (3),
since the mass in components missing one is $p$ by L13778.

The inner limiting chances of any match at zero shift are
nondecreasing in $M$. Compare with $\lfloor\lambda/b\rfloor$
and let $\lambda$ decrease to zero or increase to infinity.
The upper bounds are respectively one and $p$ in the two
rules. This gives the two other regimes. Finally any missed
component has positive density. From the successor of an
odd site there all later sites are prime to three, so its
head has positive mass by L13778. Since $Y>0$ almost surely,
the asserted vanishing criterion follows.

## 6. Deterministic weights on the shared-site list

Here $R=(3c+\epsilon)L$ as in the statement. The prefix
calculation of
[[theory/models_computation/tao_power_rate/L14216_bounded_marks_with_a_shared_left_site/_proof|L14216]]
gives $f(y_i)=f(3^{2L+22+i}z-1)$ for large $L$ uniformly,
since the prescribed paths avoid all fixed defects.
The ordinary first and second moments exist by
[[theory/models_computation/tao_power_rate/L14137_marks_at_macroscopic_translates/_index|L14137]].
Write $g=f-\rho$.

For $i\le j$ put $d=j-i$, $Q=3^{2L+22+i}$, $X=QZ$ and
$w=\log_2 X=R+O(W+1)$. As in L14216 apply
[[theory/models_computation/tao_power_rate/L14125_joint_progression_comparison_for_translated_inputs/_index|L14125]]
to $n-1,3^dn-1$ with $n=Qz$. Choose
$3c/(3c+\epsilon)<\alpha<1$, so $Q\le X^\alpha$
eventually and $cd=o(w)$. Keep first entry below $X^\xi$
for $0<\xi<1-\alpha$ and the endpoint at
$\lceil(\log_2 Q)/\gamma+w\rceil$. A mark is read at entry
or at that endpoint if there is no entry. We can therefore
use uniform integers $n$ in $[X,2X)$ for this pair at cost
$o(1)$ in the expected product.

Introduce an independent uniform $u\in[0,1)$. For $l=0,d$
replace $3^l n-1$ by $\lfloor3^l(n+u)\rfloor$. At fixed $u$
the shift is $1+\lfloor3^l u\rfloor$. On $\lfloor w/2\rfloor$
bits the odd slope permutes a period and L14135 at offset
zero costs
$O(\sqrt{(1+W)/w}+2^{-w/2})=o(1)$ including the incomplete
period. All prefixes stay above the defects that long.
Hence with $t=(n+u)/X$ uniform on $[1,2)$,
$$
 \mathbb E_z g(y_i)g(y_j)
   =\int_1^2 g(\lfloor2^w t\rfloor)
               g(\lfloor2^w3^d t\rfloor)\,dt+o(1).             \tag{12}
$$

For bounded $d/\sqrt w$, the proposition “Two marks on one
real argument” in Digits gives the half squared difference
of the marks on $[0,1)$ as
$V(2\Phi(d\sqrt{2\gamma/w})-1)+o(1)$ for standard normal
distribution function $\Phi$. Extend at zero as in Digits.
The integral on $[1,2)$ is twice the integral for $w+1$
on $[0,1)$ minus that for $w$ and has the same asymptotic.
Each centered second moment tends to $V$. Polarization gives
$V\operatorname{erfc}(d\sqrt{\gamma/w})+o(1)$ in (12).

When $d/\sqrt w\to\infty$, use “Separated scales” in Shifts
on $[1,2]$ at translation zero, since $d\le W\le2w^{3/5}$.
The centered product integral tends to zero. Indeed $f$ is
a function of the completed label of L14137, recording first
entry to the defect set or the component on a miss. Approximate
it uniformly by finite linear combinations of label indicators
and center them. The estimate for each pair of indicators
suffices by boundedness.

As $w/R\to1$ uniformly, taking subsequences on which
$d/\sqrt R$ has a finite or infinite limit gives the same
kernel with $R$ in place of $w$, with uniform $o(1)$ error.
Multiply by $w_iw_j$ and sum. The weights total one, proving
(4) without any joint comparison of a growing list.

If the maximum interval weight is $a_L$, the kernel sum
is at least $a_L^2\operatorname{erfc}(\sqrt\gamma)$. For any
fixed $D>0$ the terms within $D\sqrt R$ of each index have
weight $O((1+D)a_L)$ and the remaining kernel is bounded by
$\operatorname{erfc}(D\sqrt\gamma)$. Let $L$ and then $D$
tend to infinity. This proves the criterion when $V>0$.
