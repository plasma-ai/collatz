---
name: theory/models_computation/tao_power_rate/L14388_a_shrinking_window_for_first_arrival_delays
desc: |
  At the least value shared by the lists from x and 5x, discard
  pairs sharing one. In each fixed bounded nonempty open interval
  of scaled delays, the mass in a shrinking window and the largest
  atom have lower bounds proportional to the density missing one.
  At a fixed least shared site, a descent gives the opposite bound.
tags: []
sources:
  - "G. Rhin, Approximants de Padé et mesures effectives d'irrationalité (1987), Proposition (7), p. 160"
id: L14388
statement: |
  Use the irrationality estimate of L328 from Rhin's Proposition
  (7). On positive integers let T(2u)=u, T(2u+1)=3u+2. For real X
  tending to infinity put N=log_2 X, L=log_2 N, r=L^(-1/1000),
  ell=log_2(1/r) and H=floor(5N). Sample x uniformly on the positive
  integers through X and list the sites of x and 5x at dates 0
  through H inclusive. Discard disjoint lists and pairs sharing
  one. For the others let z be the least common value and let
  d=tau_z(5x)-tau_z(x), where tau_z is the first nonnegative visit
  date at z. Write b_X(d) for the probability of retention with
  delay d, normalized by all starts. Let p be the natural density
  never visiting one. For each fixed bounded nonempty open interval
  I there is a constant c_I>0 such that, summing over integers d
  with d/sqrt(N) in I and dist(d log_3 2-log_3 5,Z)<r,
  liminf_(X->infinity) sum_d b_X(d)/(r sqrt(ell)) >= c_I p.
  Also liminf_(X->infinity) sqrt(N/ell) times
  max_(d/sqrt(N) in I) b_X(d) >= c_I p.
  A single miss implies p>0. For each fixed integer v>1 prime
  to three with T^t v>=v at every t>=0 both lower bounds hold
  with the extra restriction z=v and a positive right side c_(I,v).
  Thus sqrt(N) max_(d/sqrt(N) in I) Pr(z=v, delay=d) tends to
  infinity. For fixed v>1 prime to three with T^t v<v at some t,
  sqrt(N) Pr(z=v) tends to zero. Multiples of three cannot be shared.
  For each such I all positive starts reach one iff the scaled
  maxima with factor sqrt(N) have finite lower limit for every
  fixed v>1 prime to three.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L328, L13778, L13814, L14031, L14133, L14135, L14158]
created: 2026-12-23T00:41:08Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14388_a_shrinking_window_for_first_arrival_delays

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14388_a_shrinking_window_for_first_arrival_delays/_proof|_proof]]: Retain the first entrance time in a comparison on common bits
for slopes one and five. Control moving site labels by dyadic
averages, then match the log corrections in a cover of the
unrestricted strict inverse section.

***

**A single start missing one forces concentration of first-arrival
differences between $x$ and $5x$ in each fixed bounded nonempty
open interval on the square root scale.**

## Statement

Use L328's irrationality estimate from Rhin's Proposition (7).
On positive integers take $T(2u)=u$, $T(2u+1)=3u+2$.
For large real $X$ put
$$
 N=\log_2 X,\quad L=\log_2 N,\quad r=L^{-1/1000},
 \quad \ell=\log_2(1/r),\quad H=\lfloor5N\rfloor .
$$
For a uniform positive integer $x\le X$, list the sites of $x$
and $5x$ at dates $0,\ldots,H$. Discard disjoint lists and
pairs sharing one. Otherwise let $z$ be the least shared value.
Write $\tau_z(y)$ for the first nonnegative date at $z$ from $y$.
Let $b_X(d)$ be the fraction of **all** starts retained with
$\tau_z(5x)-\tau_z(x)=d$.

Let $p$ be the natural density of starts never reaching one.
For a fixed bounded nonempty open interval $I\subset\mathbb R$,
write
$$
 R_X(I)=
 \sum_{\substack{d\in\mathbb Z,\ d/\sqrt N\in I\\
         \|d\log_3 2-\log_3 5\|<r}} b_X(d)
$$
with $\|u\|$ the distance to the nearest integer.
There is a constant $c_I>0$ such that
$$
 \liminf_{X\to\infty}\frac{R_X(I)}{r\sqrt\ell}\ge c_I p,\qquad
 \liminf_{X\to\infty}\sqrt{\frac N\ell}
             \max_{d/\sqrt N\in I} b_X(d)\ge c_I p .
 \tag{1}
$$
One miss gives $p>0$. Write $b_X(v,d)$ for the fraction of all
starts retained at $z=v$ with delay $d$. A multiple of three
cannot be shared. Fix any integer $v>1$ prime to three.
If $T^t v\ge v$ for all $t\ge0$, both bounds in (1) hold with
$b_X(v,d)$ in place of $b_X(d)$ and a positive right side
$c_{I,v}$. In particular the alternatives are
$$
\begin{aligned}
 T^t v\ge v\ \text{for all }t\ge0
 &\ \Longrightarrow\
 \sqrt N\max_{d/\sqrt N\in I} b_X(v,d)\longrightarrow\infty,\\
 T^t v<v\ \text{for some }t\ge1
 &\ \Longrightarrow\
 \sqrt N\,\Pr(z=v)\longrightarrow0 .
\end{aligned}
\tag{2}
$$
For each such $I$, every positive integer reaches one exactly when
the scaled maximum in (2) has finite lower limit for every fixed
$v>1$ prime to three.

## What it says

The maximum in (1) uses first visits at possibly different dates.
Under any failure of convergence, for all sufficiently large $X$
some delay in the given interval has mass at least a positive
constant times
$\sqrt{\log_2\log_2\log_2 X}/\sqrt{\log_2 X}$.
The lower bounds use all the mass missing one, including any
extra cycles and escapes.

## What it does not give

There is no uniformity in $v$ in (2). The bounds give no delay
profile or upper bound ruling out the first case.
The least common value can be reached after other intersections.
A finite pair of lists missing one need not miss it forever.

## What was on file and what is new

L14158 gives a one-start law at a fixed target. The
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/meeting_dates|meeting-date bound with L14135]]
concerns prediction of the first simultaneous meeting.
L14138 gives independence at $x,5x$ for fixed marks under its
Subspace Theorem hypothesis. Here the label varies with $X$,
the two times are retained separately and the window shrinks
as the sample grows.

## Standing

Proved, tier 0, recorded by Plasma AI. The argument comes from
working notes on first-arrival differences and fixed shared sites.
One pair of Astra readers examined the slope-five digit argument
and varying entrance sets. A second pair examined the fixed-site
alternatives. Both pairs read independently of the writer and
the card's author. The card's author derived
(1) and (2) from the inputs below and the common-digit arguments
in the paper, including uniformity for the moving labels.
The underlying input theorems were used at their recorded
standing without rederiving their proofs. These readings carry
no verification tier.

**Dependency roles.**
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
gives the rotation bounds for the initial dyadic partition and
for counting admissible delays. Its tier 1 derivation uses
[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's Proposition (7)]]
with coefficients $0,-a,b$ for approximation of $\log_2 3$ by
$a/b$. The library checked the statement only.
The remaining inputs are recorded at tier 0.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
supplies the head masses and the density of misses.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]]
bounds arrivals and the reciprocal tail of the heads.
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_index|L14031]]
supplies the unrestricted neighborhood estimate in Section 2
of its proof.
[[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]]
gives positivity for a nonempty invariant set.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
bounds failures at equal times when comparing each input with a
replacement whose slope ratio is a power of three.
[[theory/models_computation/tao_power_rate/L14158_first_visit_at_an_exact_time/_index|L14158]]
bounds first visits in the final fixed number of dates in (2).

## How to verify

Check the trit retained at a change of order in the
[proof](_proof.md), then the cost of early visits on the shortest
intervals after lowering the height. In the final comparison
integrate the common mass of the two label laws before squaring.
Only the direct transfer error must be smaller than the window.
No finite enumeration is used.

## Roadmap

Both lower estimates hold at the stated width. An upper bound
giving zero for either lower limit in (1) for a single such
interval would exclude every miss. The second line of (2)
controls only the sites known to descend.
