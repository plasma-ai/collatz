---
name: theory/models_computation/tao_power_rate/L14523_first_visit_moment_increments
desc: |
  For fixed powers above one, the change in the sum of powers of
  first-visit weights at consecutive odd depths recovers the sum of
  powers of escaping component densities.
  A moving exponent near one adds an explicit term. For squares the
  change balances mergers against first repeats.
tags: []
sources: []
id: L14523
statement: |
  On positive odds let Sx be the odd part of 3x+1 and tau_y(x)
  the first j>=0 with S^j x=y, infinite on a miss. Put q=2-log_2 3,
  d=1-q, c=ln(4/3)/2. For integer n>=0 let A_n(y) sum 1/(cx) over
  x<=2^n with tau_y(x)=n and P_n(p)=sum_y A_n(y)^p. Include
  all positive odd starts and sites. Write d_E for the natural
  density among all positive integers of an escaping component E
  under eventual meeting at arbitrary dates after stripping initial
  powers of two. Uniformly for 1<=p<=P with fixed finite P>1,
  P_(n+1)(p)-P_n(p)=sum_E d_E^p+(d/q)2^(-dn(p-1))+o(1) and
  P_n(p)/n=sum_E d_E^p+(1/q) integral_0^d 2^(-nt(p-1)) dt+o(1).
  Thus for u_n>=0 tending to zero each statistic at p=1+u_n
  tends to the escape density iff n u_n tends to infinity.
  For fixed p>=2 the increments have summable absolute successive
  differences. For j=n,n+1 let A_(j,n) be A_j with common
  start cutoff 2^(8n). Then the sum over y<=4^n of
  f(A_(n+1,n)(y))-f(A_(n,n)(y)) tends to sum_E f(d_E)
  uniformly over real f on [0,infinity) vanishing at zero
  with any common bound on the Lipschitz constant.
  For the original A_n put V_y=sum_(Su=y) A_n(u),
  L_y the weight from x<=2^n first repeating any site at n+1
  at y, F_y the part of A_(n+1)(y) from x>2^n. The square
  increment equals the sum of A_n(u) A_n(v) over ordered u!=v
  with Su=Sv, minus sum_y L_y(2V_y-L_y), plus
  sum_y F_y(2V_y-2L_y+F_y). The first two sums converge and
  the last is summable in n. No positive orbit escapes iff the
  liminf of the first sum minus the second is at most zero.
  [map: positive odd return S]
status: proved
tier: 0
depends_on: [L13782, L13783, L13784, L14365]
created: 2026-12-24T03:49:15Z
updated: 2026-12-24T03:49:28Z
---

# theory/models_computation/tao_power_rate/L14523_first_visit_moment_increments

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14523_first_visit_moment_increments/_proof|_proof]]: Subtract one lap and group the changing signed sources by
their meeting dates. The increments telescope on each escaping
component. A moving input cutoff contributes a second term
from sites near a single logarithmic height.

***

**The change in the sum of squared first-visit weights over one
odd return tends to the sum of squared escaping component densities.**
The finite calculation uses no test of the endpoints' future.

## Statement

For positive odd integers put $Sx=(3x+1)/2^{v_2(3x+1)}$.
Write $\tau_y(x)$ for the first $j\ge0$ with $S^j x=y$, infinite
if there is none. Include one and odd multiples of three, both as
starts and as sites. Put
$$
 q=2-\log_2 3,\qquad d=1-q,\qquad c=\tfrac12\ln(4/3).
$$
For integers $n\ge0$ set
$$
 A_n(y)=\sum_{\substack{x\le2^n\\\tau_y(x)=n}}\frac1{cx},
 \qquad P_n(p)=\sum_y A_n(y)^p .
$$
Two positive integers belong to the same component if, after
removing their initial powers of two, their paths meet at
possibly different dates. Let $E$ run over components tending
to infinity, with natural densities $d_E$ among all positive
integers.

**Moving exponent.** For fixed $1<P<\infty$, uniformly for
$1\le p\le P$ as $n\to\infty$,
$$
 P_{n+1}(p)-P_n(p)=\sum_E d_E^p+\frac d q\,2^{-dn(p-1)}+o(1),     \tag{1}
$$
$$
 \frac{P_n(p)}n=\sum_E d_E^p+
              \frac1q\int_0^d 2^{-nt(p-1)}\,dt+o(1).             \tag{2}
$$
Use the same exponent at both dates in (1). For every fixed
$p\ge2$ the increments in (1) have summable absolute successive
differences. For $u_n\ge0$ tending to zero, each left side at
$p=1+u_n$ tends to the escape density $\sum_E d_E$ if and only
if $nu_n\to\infty$.

**Common cutoffs.** For $j=n,n+1$ put
$A_{j,n}(y)=\sum_{x\le2^{8n},\,\tau_y(x)=j}1/(cx)$.
For real Lipschitz functions $f$ on $[0,\infty)$ with $f(0)=0$,
uniformly for any common bound on the Lipschitz constant,
$$
 \sum_{y\le4^n}\big(f(A_{n+1,n}(y))-f(A_{n,n}(y))\big)
                    \longrightarrow\sum_E f(d_E).               \tag{3}
$$

**Finite balance.** Return to the original cutoff. Put
$V_y=\sum_{Su=y} A_n(u)$. Write $L_y$ for the sum of $1/(cx)$
over $x\le2^n$ whose first repeat of any site occurs at date
$n+1$ at $y$. Let $F_y$ be the part of $A_{n+1}(y)$ with
$2^n<x\le2^{n+1}$. Then
$$
 \begin{aligned}
 P_{n+1}(2)-P_n(2)
  &=\sum_{\substack{u\ne v\\Su=Sv}} A_n(u) A_n(v)
       -\sum_y L_y(2V_y-L_y)\\
  &\quad+\sum_y F_y(2V_y-2L_y+F_y).
 \end{aligned}                                                    \tag{4}
$$
Pairs are ordered. All three sums are nonnegative. The first
two have limits, and the last is summable in $n$. No positive
orbit escapes if and only if the liminf of the first sum minus
the second is at most zero.

## What it says

At $p=1+1/\sqrt n$ either (1) or (2) recovers the full escape
density. At $p=1$ both have the additional limit $d/q$.
With common cutoffs (3) gives the escape density directly at
$f(t)=t$. The output restriction matters there. With a common
start cutoff and all sites, the linear change is nonpositive
since each first repeat removes a start.

For (4), multiplying through by $c^2$ leaves rational sums.
Distinct parents produce the first gain, first repeats the
loss, and new starts the last gain.

## What it does not give

The [proof](_proof.md) supplies no upper bound forcing the first
gain to be at most the loss up to a vanishing error on any
unbounded subsequence. Such a bound would exclude escape and
still allow additional cycles. In particular, a bound restricted
to parents tending to infinity would omit every fixed pair.

## What was on file and what is new

The first-visit subtraction is the identity `mass_visits` in
`paper/parts/p04_backward_tree/inverse_mass.tex`. Its `mass_levels`
already groups signed sources by relative meeting dates and gives
the cumulative masses along an escaping ray. The offset in the
proof here is the negative of that level.
[[theory/models_computation/tao_power_rate/L14170_norms_of_inverse_mass_differences/_index|L14170]]
takes norms of differences of all-visit masses above one.
[[theory/models_computation/tao_power_rate/L14365_filtered_histograms_at_two_odd_depths/_index|L14365]]
selects one corrected octave and tests for returns after arrival
in its cube sum.
[[theory/models_computation/tao_power_rate/L14519_first_visits_with_separate_deadlines/_index|L14519]]
bounds first visits at separate deadlines with a charge for the
number of targets reached by each start. An escaping start can
visit $n+1$ distinct sites by depth $n$.

Here we take differences of nonlinear functions after removing
repeats. At the changing sites the differences telescope over
relative meeting dates. At the moving input boundary they give
the exponential term in (1).
[[theory/models_computation/tao_power_rate/L14361_increments_of_the_reciprocal_square/_index|L14361]]
allows repeated shortcut visits and divides by lap multiplicity.
Its square increments retain period terms. The first-visit rule
in (4) instead charges a start exactly once at its first repeat.

## Standing

Author-recorded at tier 0. The fixed-power limits, the transition
in (2), the common-cutoff argument and the square balance come
from working notes on first visits. Separate GPT-family readers
checked the transition in (2) and the adjacent-depth arguments
away from the boundary in (1). Anthropic-family readers checked
the leading limits and the condition on $nu_n$ in (2).
Independence from the writers and the card author is unverified.
The card author derived the proof here, including the boundary
term in (1) by locating the change of the signed expansion in
logarithmic height. The input estimates are used at tier 0
without rederiving the mixing or density theorems.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14365_filtered_histograms_at_two_odd_depths/_index|L14365, proof §2]]
gives the joint expansion by site and halving total.
[[theory/models_computation/tao_power_rate/L13783_one_more_parity_bit/_index|L13783, proof §§1 to 3]]
gives the periodic mean bound and identifies the signed mass
of each invariant set.
[[theory/models_computation/tao_power_rate/L13784_balanced_first_visits/_index|L13784, proof (4)]]
bounds the fifth absolute moment used in the cutoff estimate.
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
with zero prescribed digits gives positivity on each component.

## How to verify

Check the strict inequality in (7) of the proof at cycle sites.
In (11) retain whole rows at the changing sites of finitely
many sources. In §§5 and 6 check the coupled gap shift, the
linear mass of the change and the derivative estimate at small
signed arguments. In (4) check both orientations of each pair
and remove the old starts that first repeat before adding the
new starts.

## Roadmap

The limit formulas and the reduction in (4) are proved.
To exclude escape by (4), compare the first two sums including
contributions at fixed sites.
