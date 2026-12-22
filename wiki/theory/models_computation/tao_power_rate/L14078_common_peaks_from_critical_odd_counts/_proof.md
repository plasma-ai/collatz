---
name: theory/models_computation/tao_power_rate/L14078_common_peaks_from_critical_odd_counts/_proof
desc: |
  Dilate the count profiles to handle atoms. Extract common
  peak deadlines before taking the component average.
tags: []
sources: []
created: 2026-12-17T20:47:27Z
updated: 2026-12-17T21:09:57Z
---

# theory/models_computation/tao_power_rate/L14078_common_peaks_from_critical_odd_counts/_proof

***

We prove the [[theory/models_computation/tao_power_rate/L14078_common_peaks_from_critical_odd_counts/_index|two growth formulas]].

## The two statistics

Use the notation of the statement. Put $\sigma=\theta/(2g)$,
$R=\sigma\sqrt N$. Take one representative $x_C$ per component
under eventual meeting with arbitrary time offsets. By
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|L13790 (2)]]
every sequence $b\to\infty$ admits an extraction with simultaneous
locally uniform limits on $u\ge0$
$$
 h_C(u)=\lim D_{Ru}(x_C)/\sqrt N,\qquad f_C(u)=h_C(u)-u,
$$
using linear interpolation. The $f_C$ vanish at zero and are
$(\sigma+1)$-Lipschitz. For every fixed start in $C$ the change
to the unscaled counts is bounded by a constant depending on
the two meeting times. The component weights $p_C$ are natural
densities summing to one. Each is positive by
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
at precision zero, since removing powers of two and taking one
odd return gives an odd site prime to three.

On every extraction, for each fixed $x$ in $C$,
$$
      \frac{\log_2 T^{\lfloor Ru\rfloor}x}{gR}
          \longrightarrow (f_C(u))_+                            \tag{1}
$$
locally uniformly. Indeed
$$
 \log_2 T^n x=\log_2 x-gn+(\theta/2)D_n(x)
    +\sum_{i<n,\ T^i x\ {\rm odd}}\log_2(1+1/(3T^i x)).
$$
For distinct departures the sum is $O(\log(n+2))$ by summing
reciprocals. This proves (1) on escape, with $f_C\ge0$.
In a cycle basin heights are bounded and the positive sum per
lap makes $f_C$ linear with strictly negative slope.

For random $X$, the variable $\log_2(T^N X)/(gR)$ differs from
$(D_N(X)/\sqrt N)_+$ by a quantity tending to zero in probability.
On distinct departures use the same identity, $b-gN=O(1)$ and
tightness of $b-\log_2 X$. On repetition by $N$, the endpoint
lies on a cycle and is bounded in probability on this event.
Indeed one can retain finitely many components omitting arbitrarily
little limiting mass, and each retained cyclic component has only
one cycle. The nonnegative correction in the identity then bounds
the positive count part by a quantity tending to zero as well.

## Exact envelopes

For either statistic the excess along a profile extraction has
lower and upper limits between
$$
 I_>(f,a)=\sum_C p_C\int_{u>0,\ f_C(u)>a}\phi(u)\,du,\qquad
 I_{\ge}(f,a)=\sum_C p_C\int_{u>0,\ f_C(u)\ge a}\phi(u)\,du,
$$
where $\phi$ is the standard normal density. Indeed at the
central date L13790 gives $Z$ for $Z\ge0$ and $f_C(-Z)$ otherwise,
with standard normal $Z$ independent of $C$. The first branch
contributes $\bar\Phi(a)$, and the second gives the open and
closed tail bounds. Taking the positive part preserves these
bounds for $a>0$.

In fact
$$
       E_-(a)=\min_f I_>(f,a),\qquad E_+(a)=\max_f I_{\ge}(f,a).
                                                                    \tag{2}
$$
Extract on sequences realizing the respective limits. For the
reverse inequalities take any extraction and replace $b$ by
$\lfloor c^2 b\rfloor$ for fixed $c>0$. The resulting profiles
are $f_C(cu)/c$ by local uniform convergence. For $c>1$ the
closed bound gives
$$
 E_-(a)\le\sum_C p_C\int_{v>0,\ f_C(v)\ge ca}\phi(v/c)\,dv/c.
$$
As $c\downarrow1$ this tends to $I_>(f,a)$. For $c<1$ the
open bound gives $E_+(a)$ at least the same expression with
strict inequality inside the integral. Let $c\uparrow1$ to
get $I_{\ge}(f,a)$. A constant times $\phi(v/2)$ dominates
near one. This proves (2) including at atoms.

## Peaks on a common interval

For every fixed $t>0$,
$$
     \min_f\sup_C\max_{0\le u\le t}(f_C(u))_+=tW_- .             \tag{3}
$$
For the lower bound restrict to starts $x\le F$, pass to
the limit at $n=\lfloor tR\rfloor$ by (1), then let $F$ grow.
For the reverse choose increasing $n_i$ such that the peak
ratio through $n_i$ for $x\le i$ is at most $W_-+1/i$. Take
$b_i$ nearest to $g(n_i/(t\sigma))^2$, so $tR_i=n_i+o(1)$.
One extra step can raise the log peak by at most one. Extract
simultaneous profiles. Each fixed representative is in the
list eventually, giving the upper bound on every component
on this one extraction.

With $v>W_-$ take $t=a/v$ in (3). All profiles of that extraction
stay strictly below $a$ through $t$, giving $E_-(a)\le\bar\Phi(t)$.
For $0<v<w<W_-$ fix $F$ with lower peak ratio limit greater than
$w$. On every extraction some component meeting $[1,F]$ exceeds
$wt$ at some $u\le t$, again by (1) with $t=a/v$. Its weight is
at least the minimum $p>0$ on this finite list.

For the upper excess, (1) gives $(f_C(u))_+\le uW_+$ on every
extraction. Hence $E_+(a)\le\bar\Phi(a/v)$ for $v>W_+$. If
$0<v<w<W_+$, take a fixed start with upper growth ratio above
$w$. At times attaining that upper limit use the same rounding
as in (3) and extract. On this extraction its profile exceeds
$wt$ at $u=t=a/v$. Use its component weight for $p$.

In either lower estimate, the profile stays above $a$ on
$[u,u+\delta t]$ for $\delta=(w-v)/(2(\sigma+1))$. Since
$\phi$ decreases on the positive half-line, this interval
has at least the mass of $[t,(1+\delta)t]$. Thus
$$
     E(a)\ge p\big(\bar\Phi(a/v)-\bar\Phi((1+\delta)a/v)\big).
$$
Keep $v,w,p$ fixed as $a$ grows. Normal tail asymptotics and
approaching $W$ from both sides prove the exponent for $W>0$.
For $W=0$ send $v$ down to zero in the upper bound at fixed $a$.
Finally $W_-=0$ gives common deadlines by taking the lists
$x\le i$ with peak ratios at most $1/i$ in (3). Conversely
common deadlines give lower peak ratio zero for every finite list.

## A local estimate for high endpoints

Use the same $R,N$ and fix $a>0$. Write $H=\{y:y>2^{agR}\}$.
For $0\le j\le d=\lceil2\log_2 R\rceil$ let $Q_j$ be the
endpoint law at date $N$ for weights proportional to $1/x$
on $(2^{b-j},3\cdot2^{b-j}]$. Uniformly for these $j$ and $y\in H$,
$$
 RQ_j(y)=M_b(y)+o(1),\qquad
 M_b(y)=\sum_{C\ {\rm escaping}}p_C
     \sum_{k\ge0}\phi(k/R)[T^k x_C=y].                         \tag{4}
$$

Let $D$ be the sites $z$ with $2^{i/128}T^i z\ge z$ for every
$i\ge0$. Use the first hit of $D$ at site $z$ and date $m$.
Write $\pi$ for the limiting law of $z$ from
[[theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_index|L13817]].
Then $\pi(C)=p_C$ since the component is unchanged.

Two exceptional probabilities are smaller than every inverse
power of $R$. These are $m<N-R\ln R$ and a visit to a specified
$y\in H$ before $m$. To see this, the harmonic sample is
dominated up to an absolute factor by uniform starts through
$3\cdot2^{b-j}$. Use
[[theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_proof|L13817 proof (3)]]
with stopping height $\sqrt R$ on $D$ and $D\cup\{y\}$
respectively. Before $N-R\ln R$ the fair walk must deviate
downward by at least $gR\ln R-O(\sqrt R+\ln R)$ to stop.
Sum the binomial bound over at most $N$ dates. From any
restart through $2^{\sqrt R}$ the first hit of $D$ takes
at most $128\sqrt R$ steps. Since $Tx\le2x$, this is too
soon to visit $y$ before that hit. The estimate is per site.

For a periodic site of period $l$ with $s$ odd steps in a lap,
$$
       y\le(2^l-3^s)y\le3^l-2^l .
$$
The middle expression is the positive affine numerator, largest
for the all-odd word of that length by stepwise comparison.
Hence on any path successive visits to a site in $H$ are
separated by at least $agR/\theta$ steps. This includes
cycles changing with $b$.

Set $N_j=\lfloor(b-j)/g\rfloor$ and $R_j=\sigma\sqrt{N_j}$.
L13817 (1) applied to $D$ gives first-hit masses
$$
    \pi(z)R_j^{-1}\phi((m-N_j)/R_j)
$$
with sum over $z$ of the date suprema of absolute errors
$O(R^{-3/2})$. Normalizing the weights changes them by a
relative $O(2^{j-b})$. For $m$ between $N-R\ln R$ and $N$
there are only $O_a(1+\ln R)$ possible dates for each $z,y$
with $T^{N-m}z=y$, so the propagated error is $o(1/R)$.
After multiplying by $R$ replace the Gaussian factor by
$\phi(k/R)$ at $k=N-m$ and extend to all $k\ge0$.
Indeed $N-N_j=O(\ln R)$ and $R_j/R\to1$ uniformly. On
compact intervals of $k/R$ the error per visit tends to zero.
Beyond them both sums have uniformly small tails by spacing.

Consequently discarding all but finitely many $z$ costs at
most a constant depending on $a$ times the omitted $\pi$ mass.
Each retained cyclic path stays below the cutoff eventually.
Each retained escaping path agrees with its representative
after fixed offsets. Their initial finite pieces also lie
below the cutoff, and the offsets change the scaled Gaussian
by $o(1)$ at the unique visit. Exhausting $\pi$ proves (4).

## Transfer and the two rates

Write $B_b=R^{-1/p}\|M_b|_H\|_p$. In counting measure divided
by $R$, the first norms of $RQ_j$ and $M_b$ are bounded by
the total probability and a Gaussian sum, respectively.
Interpolation with (4) therefore gives
$R^{1-1/p}\|Q_j|_H\|_p=B_b+o(1)$ for each fixed $p>1$,
including infinity, uniformly in $j$.

For the uniform law through $2^b$ one has pointwise
$$
 cQ_2\le P_b\le C\sum_{j=1}^d 2^{-j}Q_j+V,\qquad
 V\ge0,\qquad \|V\|_1=2^{-d}.
$$
Indeed the sample for $Q_2$ is inside the interval and
the successive binary shells are covered by the corresponding
harmonic samples. The scaled norm of $V$ is $o(1)$.
For the uniform octave the upper bound is $CQ_0$.
For the lower bound take the sample for $Q_1$ and double
each start at most $2^b$, leaving the others alone. This
gives a law bounded above by an absolute constant times
the uniform octave law since each start has at most two
preimages under this change. At the same date $N$ each
old endpoint is either unchanged or replaced by a one-step
predecessor. Hence each cell splits into at most three, and
combining cells only increases the norm relative to keeping
the pieces separate. Use the old cutoff $2^{agR+1}$ so
every piece stays in $H$ since $Tx\le2x$. Splitting retains
at least $3^{1/p-1}$ of the norm. Thus writing $B_b(a)$
for $B_b$ and $U_b(a)$ for the scaled norm in either sample,
$$
 c_p B_b(a+1/(gR))-o(1)\le U_b(a)\le C_p B_b(a)+o(1).
$$
The shifted cutoff is a subset of $H$ so (4) still applies.
The constants are independent of $a$.

The rays in (4) are disjoint and injective. For $v>W$ take
$t=a/v$ as in (3). For the lower limit use the extraction
there, and for the upper limit use any extraction. On every
fixed finite list of rays all terms through $tR$ are below
the cutoff eventually by (1). Omitted rays cost at most
a bounded Gaussian norm times their total weight. Thus
$A(a)\le C\|\phi\|_{L^p[t,\infty)}$. For $0<v<w<W$ the
same list or single path as in the lower estimates for $E$
gives an interval $[u,u+\delta t]$ with $u\le t$ strictly
above the threshold, with room for the extra bit. Its
component is escaping. By (1), monotonicity of $\phi$ and
Riemann sums, or the maximum for $p=\infty$,
$$
 A(a)\ge c_p p_0\|\phi\|_{L^p[t,(1+\delta)t]},
$$
where $p_0>0$ is the minimum weight on the chosen list,
independent of $a$. Both Gaussian norms have log
$-t^2/2+O_p(\ln t)$ as $t\to\infty$. The same limits in $v$
as before prove the claimed zero tests and rates.
