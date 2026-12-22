---
name: theory/models_computation/tao_power_rate/L14035_meetings_at_positive_odd_count_differences
desc: |
  Sum powers of reciprocal square mass by equal odd return
  classes. A two-sided bound transfers this to smaller visitors
  in prescribed progressions on escaping components. The
  estimate includes a finite stop at arbitrary reference starts.
tags: []
sources: []
id: L14035
statement: |
  Let T(2u)=u and T(2u+1)=3u+2 on positive integers. Write J_t
  for the prior odd count, G_t=3^J_t/2^t, S for odd return.
  Group odds b,b' when S^j b=S^j b' for some common j>=0.
  With alpha=.90679804, using L13886(D) including the finite-place
  rational Subspace Theorem and its integer checks, for all p>alpha/2
  the sum over classes of (sum b^(-2) in the class)^p is finite.
  For a>=1,t>=0,d>=1 put X=a+2^t 3^d n. Let e_(t,d)(a) be the
  natural density of n>=1 for which T^l v=T^t X for some l>=0
  and 1<=v<X. It exists. Set E_d(a)=sup_t e_(t,d)(a).
  In each acyclic component C minimize F(b)=lim_s T^s b/G_s(b)
  at a=a_C, breaking ties by least b. Put D(b)=J_s(b)-J_t(a)
  for T^s b=T^t a, W_a(d)=sum of F(b)^(-2) over odd b in C
  of label d. Then E_d(a)/F(a)^2 lies between
  20W_a(d)/(9K(F(a)+6)) and W_a(d), K(u)=14+13u.
  At every other a, E_d(a)=1 for all sufficiently large d.
  The p-sum of E_d(a_C)/F(a_C)^2 over all C and d>=1 is finite.
  For any a, restrict E_d to dates t with nonperiodic target
  such that every T^s b=T^t a has G_s(b)<=G_t(a), equality
  requiring b>=a. With empty supremum zero, the sum over d>=1
  of these restricted suprema to power p is O_{p,epsilon}
  (a^(alpha+epsilon)) for each epsilon>0. The same power
  estimates hold with alpha replaced by H_2(1/log_2 3)
  without L13886, for p above half that exponent.
  [map: shortcut T and its odd return S]
status: proved
tier: 0
depends_on: [L13778, L13822, L13848, L13886]
created: 2026-12-17T06:12:26Z
updated: 2026-12-17T06:12:33Z
---

# theory/models_computation/tao_power_rate/L14035_meetings_at_positive_odd_count_differences

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14035_meetings_at_positive_odd_count_differences/_proof|_proof]]: Stop inverse paths at a slope crossing and count odd
sources in each maximal ternary class. Sum reciprocal
squares by the first tilted minimum and prior odd count.
At a finite stop group the last short paths by label.

***

**Group all starting values that meet after the same number of
odd returns.** For each such class take the sum of reciprocal
squares before taking a power. This gives a convergent series
even for some powers below one half.

## Statement

Use binary logs, $\theta=\log 3$, the shortcut $T(2v)=v$,
$T(2v+1)=3v+2$ on positive integers and its odd return $S$.
Write $J_t(x)$ for the number of odd departures before date $t$ and
$G_t(x)=3^{J_t(x)}2^{-t}$. For $a\ge1$, $t\ge0$ and $d\ge1$ put
$$
 x_n=a+2^t3^d n,\qquad
 e_{t,d}(a)=\operatorname{dens}_{n\ge1}
 \{\exists\,0<v<x_n,\ l\ge0:\ T^l v=T^t x_n\},\qquad
 E_d(a)=\sup_{t\ge0}e_{t,d}(a).
$$
All inputs and dates are integers. Each natural density exists.
The limit in sample size precedes the supremum in $t$.

Group starts into components by intersection of their forward orbits,
allowing different dates. In each component $C$ without a cycle put
$$
 F(b)=b\prod_{\substack{i\ge0\\T^i b\ {\rm odd}}}
                 \left(1+\frac1{3T^i b}\right).
$$
Choose $a=a_C$ minimizing $F$, breaking ties by the smaller integer.
It is odd. No equality with the least integer of $C$ is assumed.
If $T^s b=T^t a$ put $D(b)=J_s(b)-J_t(a)$. For $d\in\mathbb Z$ set
$$
 W_a(d)=\sum_{\substack{b\in C\ {\rm odd}\\D(b)=d}}F(b)^{-2},
 \qquad K(D)=14+13D.
$$
Then for every $d\ge1$,
$$
 \frac{20}{9K(F(a)+6)}W_a(d)
 \ \le\ \frac{E_d(a)}{F(a)^2}\ \le\ W_a(d).                 \tag{1}
$$
Every other positive $a$, including every start in a component with
a cycle, has $E_d(a)=1$ for all sufficiently large $d$.

Put $\alpha=0.90679804$. Use L13886 (D) with zero corrections,
including the finite-place rational Subspace Theorem and the two
integer vector checks. For every $p>\alpha/2=0.45339902$,
$$
 \sum_{C\ {\rm escaping}}\sum_{d\ge1}
 \left(\frac{E_d(a_C)}{F(a_C)^2}\right)^p
 \le \sum_{C\ {\rm escaping}}\sum_{d\in\mathbb Z}W_{a_C}(d)^p
 \ll_p 1.                                                     \tag{2}
$$
Here escaping means that the component contains no cycle.
There is a separate estimate for arbitrary $a$. Call $t$ admissible
if $y=T^t a$ is nonperiodic and every $T^s b=y$ satisfies
$$
 G_s(b)\le G_t(a),\qquad G_s(b)=G_t(a)\ \Longrightarrow\ b\ge a.
$$
For $E_d^\circ(a)$ take the supremum over admissible dates only,
using zero for an empty supremum. For every $p>\alpha/2$ and $\epsilon>0$,
$$
             \sum_{d\ge1} E_d^\circ(a)^p
                        \ll_{p,\epsilon}a^{\alpha+\epsilon}.     \tag{3}
$$
At $a_C$ every date is admissible. No endpoint estimate at
$p=\alpha/2$ is asserted.

For the same $p>\alpha/2$ sum over the classes $\mathcal D$ of
all positive odd integers, where $b,b'$ are equivalent when
$S^j b=S^j b'$ for some common $j\ge0$. Then
$$
 \sum_{\mathcal D}\left(\sum_{b\in\mathcal D}b^{-2}\right)^p<\infty .
$$
This includes components with cycles. All three power bounds
also hold by an elementary argument with $\alpha$ replaced by
$H_2(1/\theta)$ and $p>H_2(1/\theta)/2$, where $H_2$ denotes
binary entropy.

## What it says

The [[theory/models_computation/tao_power_rate/L14035_meetings_at_positive_odd_count_differences/_proof|proof]] groups sources by their first
tilted minimum and the number of odd steps taken to get there.
At fixed odd count the mass estimate sums over all possible
durations. In an escaping component each class has a single
signed label. Positive labels describe sources using more odd
departures than the reference path. The competitors in the
progression test can use any number of steps.

At the selected minimum, $p=0.454$ gives
$\liminf_{d\to\infty}d^{2.2}E_d(a)=0$. The proof also compares
the source distribution for these meetings with ordinary counting
and gives an equivalent test using tilted minima.

## What it does not give

A power sum can converge even if the contribution at every positive
label is nonzero. No estimate here forces enough smaller visitors
to exclude a fixed escape. The class estimate places no upper
bound on the number of cycles.

## Related estimates

[[theory/models_computation/tao_power_rate/L13833_rates_of_ternary_residuals/_index|L13833]]
uses equal odd dates for a ternary event.
[[theory/models_computation/tao_power_rate/L13905_first_entries_and_competing_parents/_proof|L13905, proof (5) and (6)]]
counts tilted sites and bounds the interval of sources at fixed
duration. Its excess subtracts even departures from odd ones on
one path. Here we compare odd counts on two paths. Summing
reciprocal squares over durations gives a bound for each class,
including the masses of all its representatives.

## Standing

Proved, tier 0, on the stated inputs. Plasma AI derived the
density and two-sided comparison from working arguments on
smaller visitors and ternary crossings. The proof gives the
truncation for restricted sources, the power sums and the finite
terminal estimate. Independent Astra readers separate from the
writer checked the stopping rule, the summation and the source
comparisons. These checks give no formal verification.

**Dependency roles.**

* [[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_index|L13886 (D)]]
  with zero corrections counts possible tilted minima for (2),
  (3) and (7). It uses the finite-place rational Subspace Theorem
  and two integer vector checks. The resulting bounds are
  ineffective. The proof of (1) and the entropy alternative do
  not need this input.
* [[theory/models_computation/tao_power_rate/L13848_strict_arrivals_at_a_prescribed_duration/_index|L13848 (1)]]
  supplies an arrival above the entropy threshold in (8), with
  its finite-place Subspace Theorem input.
* [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a,b)]]
  gives the law of the first tilted minimum and positive component
  density. [[theory/models_computation/tao_power_rate/L13822_parities_at_first_entrance/_index|L13822 (3)]]
  supplies the time estimate for the ordinary sample after (8).
  Only L13778 is needed to interpret (10) by two independent draws.

## How to verify

Check the shortest witness before truncating the duration.
Stop each inverse word at the first strict slope crossing before
counting nested classes. In (6) sum over durations with the odd
count fixed. At the last admissible date check the short remaining
durations separately, including even terminal sites.

## Roadmap

For a fixed escaping component it would suffice to force divergence
of the positive-label sum for one $p>\alpha/2$. The comparison
in (10) isolates the required masses at first minima. A lower
bound on the count of visitors at a single label would need
additional information on their sizes and on other labels.
