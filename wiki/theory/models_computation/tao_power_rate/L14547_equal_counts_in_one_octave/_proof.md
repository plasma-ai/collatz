---
name: theory/models_computation/tao_power_rate/L14547_equal_counts_in_one_octave/_proof
desc: |
  Control discarded paths by a uniform first-visit bound.
  At one fixed odd site in each escaping component count
  odd departures and round the duration on the input octave.
tags: []
sources: []
created: 2026-12-24T06:24:19Z
updated: 2026-12-24T06:24:19Z
---

# theory/models_computation/tao_power_rate/L14547_equal_counts_in_one_octave/_proof

***

Use the [notation of L14547](_index.md). Put $L=\log X$,
$\gamma=\delta/2$ and $c=\gamma\ln 2$. The normalizing
sum of odd reciprocals in the octave is
$Z_X=(\ln 2)/2+O(1/X)$. Call a path simple through a date
when all its sites up to and including that date are distinct.

## 1. Discarding a small part of either sample

For every site $z$ and integers $h,j\ge0$,
$$
 \Pr(T^h x=z,\ J_h(x)=j,\ \text{simple through }h)
             \ll N^{-1/2}.                                     \tag{4}
$$
Indeed such a path first visits $z$ at $h$. If the cell
is nonempty, multiplying the step ratios gives
$\log z+h-\theta j\ge\log x\ge L$. Use
[[theory/models_computation/tao_power_rate/L14199_recentered_joint_law_of_first_visits/_index|L14199]]
with singleton target, one allowed site per octave and no
prescribed digits. Its series is bounded by
$\sum_{m\ge0}\sqrt{1+m}\,2^{-m/2}<\infty$. The Gaussian
is bounded independently of its center. The full reciprocal
row thus costs $O(1/\sqrt L)$, which bounds the restricted
sum too. Divide by $Z_X$ to get (4).

With either start given, the other must realize one specified
endpoint and count, or the event is impossible. Thus dropping
any subset of either sample of probability $\epsilon$ costs
$O(\epsilon)$ in $\sqrt N\,P_X(a,k)$, uniformly in both offsets.

## 2. One odd target per component

By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a),(b)]]
component densities sum to one, since they are the masses
of a probability on the sites of the first tilted minimum.
Each is positive. Indeed start at an odd successor prime
to three and take its tilted minimum. It is odd since a
halving decreases the tilted value, remains prime to three
and has its own minimum at time zero.

In each escaping component $E$ take successive odd sites $y$
on one orbit after an odd departure, so $3\nmid y$. Their
visitor sets increase and exhaust $E$. Their densities
$d(y)$ tend to $d_E$ since each finite list of tilted minima
in $E$ reaches every sufficiently late $y$. All starts
with those minima visit $y$. The densities at fixed sites
exist by [[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]].
In each cyclic component choose one odd cycle site prime to
three, visited by the entire component.

For an odd target the even visitors are exactly doubles of
visitors. This is also true of component membership. Hence
by subtraction and partial summation the probabilities of
these sets in the odd reciprocal octave tend to their
all-start natural densities. For any fixed such target
all but $o(1)$ of the octave sample that visit it do so by
$H-r$ for any fixed $r\ge0$. Indeed
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
for the singleton through $2X$ gives $o(X)$ later visitors
since $1/\gamma<5$. Each sampled start has weight $O(1/X)$.

Keep finitely many components omitting density at most
$\epsilon$. In each retained escaping component choose a
fixed $y$ so late that the sum of omitted densities
$d_E-d(y)$ is at most $\epsilon$. In the second sample
discard cyclic visitors not reaching the selected cycle
site by $H$ minus its period. All others in those cyclic
components fail simplicity. Require the second sample's
visits to the chosen escaping targets by $H$. By (4) the
total scaled loss from discarding starts outside the
selected components, missing their chosen sites or
visiting too late in the second sample is
$O(\epsilon)+o(1)$. Equal endpoints force a common component.

For two visitors to the same escaping target $y$ let $h,h'$
be their first visit dates and $j,j'$ their odd counts there.
If $h'\le H$, the required event is exactly
$$
                      h-h'=a,\qquad j-j'=k .                    \tag{5}
$$
Indeed the second endpoint lies on the path from $y$.
The first path cannot reach it before $y$, since this
would produce a return to $y$. The remaining lengths
must be equal by absence of repetitions, and the remaining
odd counts then agree. Conversely (5) gives both equalities
and $H+a\ge h$. This also treats negative $a$.

## 3. The row for a fixed escaping target

Fix such a $y$. At a visit write
$$
 D_x=\frac{x3^j}{2^h y},\qquad u=\log D_x,\qquad
 \ell=\log(29/20)<1 .
$$
By [[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
we have $-\ell\le u\le0$, since no odd departure is one
and the path is simple. Let $\rho_y$ be the image under
binary log of the limiting measure of $D_x$ in L14158.
It has mass $d(y)$. For integer $j$ put
$$
 \begin{aligned}
 s_j&=L-\log y+\theta j,\\
 g_N(j)&=\frac{\delta}{\sqrt{4\pi N}}
             \exp\left(-\frac{\delta^2(j-N)^2}{4N}\right),\\
 R_X(h,j)&=g_N(j)\int {\bf1}_{\{h=\lceil s_j-u\rceil\}}\,d\rho_y(u).
 \end{aligned}                                                   \tag{6}
$$
The rounding is exact because $X\le x<2X$ is equivalent
to $s_j\le h+u<s_j+1$. For fixed $j$ at most two integers
$h$ occur.

Write $M_X(h,j)$ for the actual octave probability of first
visiting $y$ at these counts, extended by zero to all
integer pairs. We claim
$$
 \|M_X-R_X\|_1=o(1),\qquad
 \|M_X\|_\infty+\|R_X\|_\infty=O(N^{-1/2}).                       \tag{7}
$$
The supremum follows from (4) and (6). For
$|j-N|\le A\sqrt N$ with fixed $A$ and either possible
duration, $w=h-\theta j=L+O_y(1)$. Use
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_proof|L14158, proof under The size cutoff at one date]].
For the mark interval in (6), the reciprocal sum over
all starts before restriction to odds is
$$
 \frac{2c\sqrt\gamma}{\sqrt w}\,
 \varphi\left(\frac{2j-h}{\sqrt{w/\gamma}}\right)
 \int {\bf1}_{\{h=\lceil s_j-u\rceil\}}\,d\rho_y(u)
      +o(N^{-1/2})
$$
with $\varphi$ the standard normal density. The error is
uniform since the tests on $D_x$ are interval indicators
of bounded variation. Even starts contribute half the
full row at $h-1,j$ with the **same** mark interval.
The first halving preserves the mark and the smaller
start has no octave restriction beyond this test.
Replacing $h$ by $h-1$ in the coefficient costs
$o(N^{-1/2})$. Since $2j-h=\delta(j-N)+O_y(1)$,
division of the odd remainder by $Z_X$ gives (6) up to
$o(N^{-1/2})$ per cell. Errors on this central range
sum to $o(1)$. Both total masses tend to $d(y)$ by Section 2
and the Gaussian Riemann sum. Sending $A$ to infinity
proves (7).

## 4. Two rounded dates

For this fixed target we can drop the restriction $h'\le H$
when summing pairs satisfying (5). Its removal adds
$o(N^{-1/2})$ by (7) and the late-visit bound. For each
second cell there is only one possible first cell.
The resulting probability is
$$
    \sum_{h,j} M_X(h,j)M_X(h-a,j-k).
$$
Replacing both rows by $R_X$ costs $o(N^{-1/2})$ by (7),
uniformly in $a,k$. For fixed marks $u,v$ the sum left
inside the two integrals is
$$
 \sum_j g_N(j)g_N(j-k)
 {\bf1}_{\{\lceil s_j-u\rceil-\lceil s_j-\theta k-v\rceil=a\}} .
                                                               \tag{8}
$$
As a function of $s_j$ modulo one the indicator selects a
circular interval of length $(1-|a-\theta k+u-v|)_+$.
Indeed the arguments of the ceilings differ by
$\theta k-u+v$. For uniform phase the rounded difference
takes the two surrounding integers with probabilities
given by linear interpolation, or is constant for an
integer difference.

The weights $g_N(j)g_N(j-k)$ are unimodal with maximum
$O(1/N)$ and sum $O(1/\sqrt N)$ uniformly in $k$. Partition
the integers into blocks of $\lfloor N^{1/4}\rfloor$
consecutive indices. Replacing the weights by block averages
costs at most block length times total variation, hence
$O(N^{-3/4})$. The phases advance by the irrational
$\theta$ modulo one. Their discrepancy on each block tends
to zero uniformly over circular intervals and starting phases.
Indeed for each fixed nonzero Fourier frequency the block
average tends uniformly to zero by the geometric sum.
Approximation by trigonometric polynomials gives the result
for continuous functions, then upper and lower continuous
approximations for each interval on a finite grid suffice.
Refining the grid gives uniformity over intervals.

Thus (8) equals the interval length times the total weight
up to $o(N^{-1/2})$ uniformly. Completing the square gives
$$
 \begin{aligned}
 \sum_j g_N(j)g_N(j-k)
 &=\frac{\delta^2 e^{-\delta^2 k^2/(8N)}}{4\pi N}
      \sum_j e^{-\delta^2(j-N-k/2)^2/(2N)}\\
 &=\frac{\delta e^{-\delta^2 k^2/(8N)}}{\sqrt{8\pi N}}
      +O(N^{-1}).
 \end{aligned}
$$
The sum differs from its integral by at most two by
monotonicity on each side of the maximum. Neither estimate
restricts the translation or $k$.

## 5. Removing the fixed targets

The product converges to $q(x)\in[20/29,1]$ on escape by
L13889 and monotonicity. The measure $\nu_E$ exists with
mass $d_E$ by
[[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_index|L14316]]
and continuity of log on this range. Translate $\rho_y$
by $\log q(y)$. This leaves the double integral of the
triangle unchanged and gives a submeasure of $\nu_E$:
on visitors to $y$ we have $q(x)=D_x q(y)$, and inclusion
of visitor sets in $E$ gives the measure inequality by
testing against nonnegative continuous functions. Replacing
the translated measure by $\nu_E$ in the double integral
therefore costs at most $d_E^2-d(y)^2$.

Sum over the fixed list from Section 2 and let $X$ increase.
All approximation errors after scaling are $o(1)$ at fixed
list and fixed targets, uniformly in $a,k$. Replacing the
measures and restoring the omitted components costs
$O(\epsilon)$ by the choices there, as does the original
sample truncation in the limit. Send $\epsilon$ to zero.
This proves (1).

The integer translates of $(1-|t|)_+$ sum to one. Since
$|u-v|\le\ell<1$, only $|a-\theta k|<2$ can contribute.
There are at most four such integers, so (2) follows
with a uniform error. At $k=0$ the three events are
disjoint because a repeated endpoint at two dates violates
simplicity through the later date.

For independent $U,V$ of law $\nu_E/d_E$ with distribution
function $F$,
$$
       \mathbb E|U-V|
          =2\int_{-\ell}^0 F(t)(1-F(t))\,dt\le\ell/2
$$
by integrating the indicator that the variables lie on
opposite sides of $t$. This proves (3). The test follows
from positivity of every $d_E$.

In fact the count test is automatic at equal dates and
equal endpoints. A simple path from this octave cannot
depart from one, since it would have entered from two and
would repeat two. For the two paths the ratio of the larger
power of three from their counts to the smaller is less
than $2(29/20)<3$ by the octave restriction, the step
product and L13889. It must equal one.
