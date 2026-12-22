---
name: theory/models_computation/tao_power_rate/L14099_strict_arrivals_skipping_a_height_band/_proof
desc: |
  Count all visits with a finite window of parity bits.
  Retain the odd count in the renewal sum. Cut at a tilted
  minimum and then count last visits.
tags: []
sources: []
created: 2026-12-18T05:26:11Z
updated: 2026-12-18T05:26:11Z
---

# theory/models_computation/tao_power_rate/L14099_strict_arrivals_skipping_a_height_band/_proof

[[theory/models_computation/tao_power_rate/L14099_strict_arrivals_skipping_a_height_band/_index|..]]

***

Use the [[theory/models_computation/tao_power_rate/L14099_strict_arrivals_skipping_a_height_band/_index|statement]] and set
$\lambda=1/128$, $h=2-\theta=2\gamma$. The route to (1)
is to count every visit to a fixed log interval, keeping
a finite string of departure bits around it. The last visit
then gives the fraction of paths that visit at least once.

## 1. Two counts and a height interval

Let $G_v(r,b)$ be the sum of $v/x$ for strict arrivals at
$v$ at duration $r$ and odd count $b$, including the empty
path. Use zero at invalid indices, also for
$p_r(b)=2^{-r}\binom rb$. Uniformly at all positive terminals,
$$
        G_v(r,b)=\kappa_v p_r(b)+O((1+r)^{-1}),\qquad
        \sum_b G_v(r,b)=\kappa_v+O((1+r)^{-1}).              \tag{4}
$$
The $\kappa_v$ are bounded. Indeed use the convolution of
[[theory/g2_divergence/L14029_polynomial_peaks_after_a_low_visit/_proof|L14029 (2)]]
with the all-terminal errors $E_i(t)$ of
[[theory/g2_divergence/L14006_first_entry_clocks/_proof|L14006 §1 (5)]].
The convolution is $\sum_{i,t}E_i(t)p_{r-t}(b-i)$, with
$\kappa_v=\sum_{i,t}E_i(t)$. It works also at even and
periodic sites. At $t\le r/2$ changing the atom to $p_r(b)$
costs $O(t/(1+r))$ by Pascal's identity and the adjacent
binomial difference bound, since $0\le i\le t$. For larger
$t$ use the uniform absolute first moment directly. Summation
of the convolution over $b$ gives the second assertion.

Write $\mathcal V_u$ for all strict starts to $u$ over all
durations. The duration $m$ and its odd count $k$ are unique
for each $v\in\mathcal V_u$, as a prior visit to $u$ prevents
strictness. On any such path the product of the factors
$1+1/(3y)$ at odd departures $y$ has log $O(1/u)$ by strict
geometric summation, also on every subinterval. Thus
$$
               m=\log(v/u)+\theta k+O(1/u).                  \tag{5}
$$

For $v\in\mathcal V_u$ put
$$
             t=\log(v/X),\qquad
             Z=(k-H/h)h^{3/2}/\sqrt{2H}.
$$
On compact $t$ intervals the weights $u/(b_u v)$, with
$b_u\asymp1$ from
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]],
converge to
$$
  2\ln(2)\,dt
       \ \times\ \text{standard normal in }Z
       \ \times\ \text{fair initial bits}
       \ \times\ \text{uniform initial trits}.                \tag{6}
$$
Here bits are departure parities and trits give $v$ modulo
a power of three. We test any fixed number of each. The
convergence on intervals with these tests is uniform in the
terminal as $H\to\infty$.

### Keeping the cutoff in the renewal sum

First use odd starts without digit tests, giving half the
mass in (6). Use the notation of
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_proof|L13814 §§3 to 5]].
Retain the row cutoff $N=\lfloor H/h+B\sqrt H\rfloor$
for fixed real $B$ in its (10). With $K_i$ the strict measures
of odd starts at odd count $i$, $U_N$ the free renewal sum
and $M_i$ the signed differences there, we have
$$
  \sum_{i=0}^N K_i*\phi(H)=
  \sum_{i=0}^N M_i*(U_{N-i}*\phi)(H)
$$
for a smooth compactly supported test $\phi$.
At the free sum the proof of (9) there gives
$$
 U_N*\phi(H)\ \longrightarrow\
      \frac1h\Phi(Bh^{3/2}/\sqrt2)\int\phi ,
$$
where $\Phi$ is the standard normal distribution function.
Indeed in the central rows $i=H/h+w\sqrt H$ the weight of
one atom near $H$, times $\sqrt H$, tends to
$\sqrt{h/(4\pi)}\exp(-h^3w^2/4)$. The same equidistribution
on blocks of $\lfloor H^{1/4}\rfloor$ rows applies. A partial
block at the cutoff costs $O(H^{-1/4})$. The Gaussian and
exponential tails there justify integration up to $B$.
Bounded shifts of position and cutoff leave this limit
unchanged, uniformly on compact sets of shifts.

The free convolutions have uniform bounds on their values and
Lipschitz constants by the unit interval bound of (9) there.
Thus (8) there controls the tail in $i$ on the right uniformly.
For fixed $i$ truncate the positions of $M_i$ by the uniform
tail estimate of §5 there. The resulting limit multiplies the
free answer by the signed mass sum, equal to $h\ln(2)b_u$
by that section. Smooth approximation gives the interval
claim, with the sign of the test argument reversed since
$t=\log(v/u)-H$.

Retain a fixed class modulo $2^{a+1}3^e$ with odd initial
bit. Use L13814 proof (7) on the normalized restricted
measures. Terms below $cH$ for sufficiently small fixed $c$
are exponentially small in sum by the estimate in §5 there.
In larger rows the summed Lipschitz errors are $O(H^{-6})$.
The comparison shifts the count cutoff by the fixed number
of prescribed ones and translates the position by a variable
with a fixed geometric tail. Truncate the translation first,
using the uniform octave bound in L13814 (2) on the unrestricted
odd sum. Bounded shifts preserve the limit just proved.
Removing the normalization thus gives the class factor
$2^{-a}3^{-e}$.

Finally $v=2^a w$ with $w$ odd is in $\mathcal V_u$ exactly
when $w$ is, since $u$ is odd. Each fixed initial run of
$a$ halvings contributes factor $2^{-a}$, unchanged $k$, a
bounded shift in position and a permutation of the trit
classes. The remaining runs have a uniform geometric tail
by L13814 (2). The sum gives factor two and fair initial
bits. This proves (6). In particular the sum of $u/v$ over
$\mathcal V_u$ in any octave is bounded absolutely, even
when the octave is near the terminal, by L13814 (2) and the
same stripping of halvings.

## 2. The prefix at the cut

For $v\in\mathcal V_u$ at a bounded $t$, multiply the weights
in (6) by
$$
                     G_v(l-m,j-k)/p_l(j).                      \tag{7}
$$
For $k\le j$, (5) gives $m\le H+\theta j+O(1)$ and therefore
$l-m\gg_\epsilon l$. The factor is bounded in terms of
$\epsilon,A$ by (4), and differs by $O_{\epsilon,A}(l^{-1/2})$
from $\kappa_v p_{l-m}(j-k)/p_l(j)$. For $k>j$ both are zero.
On bounded $Z$ ranges the counts are valid for large $H$.
Along any subsequence where $2H/(hl)\to\rho<1$ and
$(2j-l)/\sqrt l\to a$, Stirling gives the limiting binomial
ratio
$$
  (1-\rho)^{-1/2}\exp\left(
     \frac{a^2}2-\frac{(a-\sqrt{\rho}\,Z)^2}{2(1-\rho)}\right).
$$
Indeed $2k-m=\sqrt{2H/h}\,Z+O(1)$ by (5). The convergence
is uniform for bounded $Z$. The ratio integrates to one
against the standard normal law, including $\rho=0$.
Boundedness permits removal of the $Z$ truncation.

To insert $\kappa_v$, approximate it uniformly by the second
row of (4) at a fixed large duration $b$. For each fixed
inverse word with $f$ ones, integrality is one class modulo
$3^f$ in $v$. Inverting a halving doubles and inverting an
odd step takes $y$ to $(2y-1)/3$, so each odd inverse fixes
one further trit. For large $v$ the weight is
$3^f2^{-b}+O_b(1/v)$, and strictness through each inverse
prefix of length $i$ with $f_i$ ones reduces to
$3^{f_i}<2^{(1-\lambda)i}$. Equality for $i>0$ is impossible
by prime factorization. Thus the approximation uses only
fixed trits. On averaging over these trits each allowed
word contributes $2^{-b}$. Let $b$ grow. The limiting
factor is a constant $\bar\kappa$ independent of the height
and the forward bits. Since the averaged binomial ratio
was one on every converging subsequence, the measures with
(7) inserted have limit
$$
          2\ln(2)\bar\kappa\,dt
                   \ \times\ \text{fair initial bits}          \tag{8}
$$
for tests independent of $Z$ and the trits.

## 3. Visits in a finite log interval

Write $R_i=\log(T^i x/X)$ in this section. Weight the whole
path by $u/(x b_u p_l(j))$. Count every visit to a compact
interval $I$ in the $R$ coordinate, subject to a fixed number
of subsequent bits if desired. By (5) and the central range,
$R_0\to+\infty$ uniformly, and $R_l=-H$. Thus every visit
has arbitrarily many steps on each side for large $H$.

For each visit take the first minimum of $2^{\lambda i}T^i x$
through the visit. Let $v$ be its site and $s$ the duration
from there to the visit. The path to $v$ is strict. From
$v$ there is a strict suffix of length $m$ to $u$, satisfying
$$
              T^i v\ge2^{-\lambda i}v\qquad(0\le i\le s).
$$
Conversely these conditions with the visit test give the same
cut on every concatenation. Thus the count, with multiplicity,
is the sum over these $(v,s)$ of $u/(b_u v)$ times (7).
The value $v$ fixes $m,k$ and the prefix counts.

### Large lags

Even without (7),
$$
         \sum_{(v,s):\, s\ge S} u/v\ll_I e^{-c_0 S}             \tag{9}
$$
for some $c_0>0$. For $s>0$ the site $v$ is odd, since a
halving immediately lowers the tilted value. The visit restricts
$v$ to $O_I(s+1)$ octaves within a factor $2^{s+O_I(1)}$
of $X$, and $v/u>2^{\lambda s}$. Put $q=\lfloor c_1s\rfloor$
for a small fixed $c_1>0$. In each such octave meeting the
lower bound on $v/u$, L13814 (1) applies to all $q$ initial
bits for large $s$, by choosing $c_1$ below its allowed
precision rate times $\lambda/2$. Each word costs $O(2^{-q})$
in $u/v$ there. The tilt inequality at $q$ and the bounded
product from (5) require at least
$(1-\lambda)q/\theta-O(1)$ ones. Since $(1-\lambda)/\theta>1/2$,
the binomial tail saves an exponential. This proves (9),
using the octave bound for small $s$.

For pairs that contribute after insertion of (7),
$m-s\le H+\theta j+O_I(1)$ by (5) at the visit.
For $s$ at most a sufficiently small fixed fraction of $l$
the factor (7) is still bounded in terms of $\epsilon,A,I$.
For larger $s$ even the crude $O_A(\sqrt l)$ is absorbed
by (9). Thus large lags have uniformly small total weight.

### Fixed lags and later visits

At fixed $s$, $t=\log(v/X)$ lies in a compact interval.
The first finitely many log displacements converge on each
parity word to the corresponding $S_i$, with vanishing errors
from the unit addition. The tilt tests at positive times
have no equality in the limit. Apply (8) and translate
$t$ by $S_s$. The restrictions through $s$ use the first
$s$ bits only. The subsequent bits are independent and fair.
After summing over $s$, the limiting visit measure is
$$
        C\,dz\ \times\ \text{fair future bits},\qquad
 C=2\ln(2)\bar\kappa\sum_{s\ge0}
       \Pr(S_i+\lambda i\ge0\text{ for }1\le i\le s),          \tag{10}
$$
where $z$ denotes log height at the visit. The sum is finite
by negative tilted drift. The same formula gives independent
fair bits on any fixed window about the visit. For a prescribed
past of length $b$, count instead $b$ steps earlier, translating
the height interval by the displacement of that word. The
endpoint errors have zero limiting mass, by (10) on arbitrarily
short fixed intervals.

We will also use that the weight of visits to $I$ followed
after more than $J$ steps by another visit to $I$ tends to
zero in upper limit as $J\to\infty$. Count each first visit
in such a pair once, without multiplying by the number of
later visits. First truncate its lag $s$ by (9). Now $v/X$
is in a fixed compact interval of positive numbers, and (7)
is bounded. On the path from $v$ take the first tilted minimum
$w$ through a later visit, with lag $q$ from $w$ to this
later visit. Then $w\ge X2^{-q-O_I(1)}$. Strict arrival
from $v$ at $w$ costs at most $128\log(v/w)$ steps, so
$J<129q+O_{I,s}(1)$. For large $J$ we have $q>0$ and $w$
is odd. At this fixed $w$ the sum of $w/v$ is $O_{I,s}(1)$
by the octave bound after (6) applied to terminal $w$.
If $w$ is divisible by three only initial halvings can
arrive, giving the same bound. Sum $u/w$ by (9) on $(w,q)$.
This proves the truncation.

## 4. Last visits

Count a visit to $(0,d]$ with no further visit in the next
$J$ steps. Integrate the test against (10) and then let
$J$ tend to infinity. By the truncation the limit counts
each path hitting the band once, giving $C c(d)$.
At $d=1$ all paths hit, since the start is above $2X$
and no step falls by more than one bit. The limiting constant in (10) is positive.
The trit average $\bar\kappa$ is the probability the walk
$S_i+\lambda i$ stays negative for all $i>0$, positive by
taking enough initial negative steps before an independent
walk with finite supremum.

To evaluate $c(1)$, the expected length of the union of the
intervals $(-S_i,d-S_i]$ for $0\le i<n$, divided by $n$,
tends to $c(d)$. Assign each point to its last covering
interval and take Cesàro means. At $d=1$ the length equals
one plus the range, since each step has magnitude at most
one. The strong law and bounded increments give $c(1)=\gamma$.
For $d$ increasing by $a$, the union length increases by
at most $na$. Thus $c$ is continuous. The full-width count gives
$\kappa_u/b_u=C\gamma+o(1)$ by (4) at the central counts.
This proves uniform positivity since $b_u\asymp1$. Dividing
by the full-width case proves (1), uniformly in $d$ by monotonicity
and a finite grid. In fractions of the strict row the visit
intensity (10) is therefore $dz/\gamma$.

The trit of a visit can be retained. Its latest preceding odd
step sets the residue to two and every subsequent halving
negates it. A past of $b$ zeros at the visit has limiting
weight $O_I(2^{-b})$. By the finite-window law the limiting
trit is two with probability $\sum_{r\ge0}2^{-2r-1}=2/3$,
and one otherwise, independently of the future. This
calculation uses the visit law after summing the cut lags.

For the exit marks, the odd parent of $a$ is $(2a-1)/3$.
This gives the stated set. The rounding interval above
$3X/2$ has vanishing weight by (10). Count the last visit
to a mark using the trit and the future bits, then remove
the future cutoff by the same truncation on the full octave.
This proves (3). The integral is positive. Two initial
halvings followed by the fair multiplier maximal inequality
give a positive chance of no further visit in the interval.
It is strictly below one as a fraction of paths, since
skipping the full band up to $3X/2$ has positive limiting
fraction by (2).

## 5. Near width one

For $\beta<d<1$, an upward step starting at or below $X$
cannot pass above $2^d X$ for large $X$. Thus on avoidance,
at the last site $a>X$ the height $z=\log(a/X)$ lies in
$(d,1]$, every preceding height exceeds $d$, the next step
halves and every subsequent height is nonpositive.

It suffices to impose these tests in a finite window about
a visit and then let the window grow. Indeed a counted
site with a later positive height outside the test has a
later visit in $(0,1]$ by the final descent. Charge such
sites by the truncation in §3. Among remaining sites there
is at most one per path, the last positive one. An earlier
violation outside the test requires a distant earlier visit
in $(0,1]$, since the path starts above one in log height
and no step falls by more than one. Charge to that earlier
visit by the same truncation. This also works with any fixed
past test retained.

Read the fair past backwards, subtracting the corresponding
increments. The test on that side has probability $F(z-d)$.
The halving has probability $1/2$, and the subsequent test
has probability $F(1-z)$. Equality at boundaries does not
affect the integral in $z$. The visit intensity gives (2)
for $\beta<d<1$, and continuity extends it to the endpoints.
Indeed the integral is continuous by bounded convergence
away from the countably many discontinuities of $F$.
Right continuity at zero proves the asymptotic. The value
$F(0)$ is positive by negative drift as in §4.

For $t=z-d$, exactly $k\ge1$ zeros back to the most recent
odd departure contribute
$$
                       2^{-k-1} F(t+k-\beta)
$$
to the past test. This follows by reading $k$ negative
increments and then one positive increment. A longer
unread run of zeros has geometrically small weight. Thus
the trit fractions have limits. An odd $k$ gives trit one
and an even $k$ gives trit two. Since $2^{S_i}$ is a
nonnegative martingale, $F(r)\ge1-2^{-r}$ for $r>0$.
The terms $k=1,2$ therefore contribute at least $1/16$
and $5/64$ respectively, even before division by $F(t)$.
Average with the weights in (2). Also $Ta=a/2$ must be
even. Otherwise the next step would exceed $X$ since
$3\cdot 2^d/4>1$. That next step is present as $u<X/2$.

Finally remove the odd count condition. By (4) the central
range summed over $j$ has mass equal to $\kappa_u$ times
the corresponding binomial probability up to $O_A(l^{-1/2})$.
The total is $\kappa_u+O(1/l)$ with $\kappa_u$ bounded below.
Let $A$ grow after taking the height limit. For the conditional
trit fractions use positivity of (2) at each fixed $d<1$
in the indicated range. Paths never above $X$ are outside
any fixed central range for large $H$, so their omission
in these fractions has vanishing cost.
