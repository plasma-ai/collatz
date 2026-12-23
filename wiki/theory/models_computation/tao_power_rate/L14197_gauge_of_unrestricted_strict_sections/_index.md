---
name: theory/models_computation/tao_power_rate/L14197_gauge_of_unrestricted_strict_sections
desc: |
  At tilt 1/128 the unrestricted strict inverse section has finite
  positive Hausdorff measure at every ternary unit for the gauge
  r sqrt(m log log(16m)), with m = 1 + log(1/r) and binary logs.
  The bounds are uniform in the unit.
tags: []
sources: []
id: L14197
statement: |
  Use binary logarithms. For inverse shortcut bits b_1,b_2,...
  set k_t=sum_(j=1)^t b_j, w_t=3^(k_t) 2^(-t) and
  Y(t)=sum_(j=1)^t b_j w_j/3. At a ternary unit v let F(v)
  consist of the real limits of Y(t) with Y(t)=v mod 3^(k_t)
  in Z_3 and w_t<2^(-t/128) for every integer t>=1. For
  m=1+log(1/r) use the gauge h(r)=r sqrt(m log log(16m))
  near zero. The Hausdorff h-measure of F(v), using ordinary
  diameters, is bounded above and below by positive absolute
  constants uniformly in v. [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13804, L13814, L14031, L14095]
created: 2026-12-22T21:31:24Z
updated: 2026-12-22T21:36:32Z
---

# theory/models_computation/tao_power_rate/L14197_gauge_of_unrestricted_strict_sections

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14197_gauge_of_unrestricted_strict_sections/_proof|_proof]]: Stop the unrestricted walk at the first cut past a prescribed
duration to bound interval masses. For the upper bound, change
a short final segment at a simultaneous merger and use the
probabilities of the resulting lists to bound the cover cost.

***

**The gauge $r\sqrt{m\log_2\log_2(16m)}$, with $m=1+\log_2(1/r)$,
gives finite positive Hausdorff measure uniformly at every ternary
unit.**

## Statement

Use binary logarithms except for $\ln$. Take the shortcut map
$T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. Read bits
$b_1,b_2,\ldots$ backwards from the target towards the source. Put
$$
 \theta=\log 3,\qquad \gamma=1-\theta/2,\qquad \sigma=1/128,
$$
$$
 k_t=\sum_{j=1}^t b_j,\qquad w_t=3^{k_t}2^{-t},\qquad
 Y(t)=\tfrac13\sum_{j=1}^t b_j w_j,\qquad
 e_t=(1-\sigma)t-\theta k_t .
$$
At a ternary unit $v\in\mathbb Z_3^\times$ let $F(v)$ consist of
all real limits of $Y(t)$ subject at every $t\ge1$ to
$$
          Y(t)\equiv v\pmod{3^{k_t}},\qquad e_t>0 .
$$
Read the dyadic rationals in the congruence in $\mathbb Z_3$.
Strictness means $w_t<2^{-\sigma t}$. Equivalently the position
$H_j$ of each one must satisfy $H_j>\theta j/(1-\sigma)$.
Zeros preserve strictness. There is no additional condition on
the sign of $t-2k_t$.

Put $L(u)=\log\log(16u)$ and $R(u)=\sqrt{uL(u)}$ for $u\ge1$.
For small $r>0$ use the gauge
$$
              h(r)=rR(m),\qquad m=1+\log(1/r),
$$
with $h(0)=0$. Use ordinary diameters in Hausdorff measure.
There are absolute constants $c,C$ such that for every such $v$,
$$
                0<c\le\mathcal H^h(F(v))\le C<\infty .         \tag{1}
$$

## What it says

Every gauge $g$ with $g/h\to0$ gives zero measure on $F(v)$.
If $g/h\to\infty$ the measure is infinite. Both assertions follow
by comparing costs on covers of vanishing mesh.

The uniform neighborhood estimate for $F(v)$ in
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_proof|L14031, Section 2, (3)]]
gives a cover at one resolution with cost $O(\sqrt{L(m)})$.
The [proof](_proof.md) varies the resolution. At a suitable cut,
many inverse words with different odd counts project into one
interval. Their combined probability bounds its cost.

## What it does not give

The bounds do not evaluate the measure. Strictness tests the
multiplier. At a fixed integer target $z$ it does not require
the inverse integer at step $t$ to exceed $2^{\sigma t}z$.
The result does not decide visits from a prescribed start.

## Comparison

In the gap notation of
[[theory/models_computation/tao_power_rate/L13826_null_inverse_sections/_index|L13826 (1)]]
the parameter here is $b=\theta/127$. Indeed
$3^j2^{-H_j}\le2^{-bj}$ is equivalent to
$H_j\ge128\theta j/127$ and equality is impossible.
The comparison in (1) concerns this one slope.
[[theory/models_computation/tao_power_rate/L14095_finite_measure_at_the_critical_gauge/_index|L14095]]
imposes $H_j\ge2j$, which is stronger.

## Standing

Proved, tier 0, recorded by Plasma AI. The statement and the
argument come from working notes on strict inverse sections.
An Astra reader independent of the writer and the card's author
checked the interval estimate, the short final segment in the
merger test and the covering argument. The card's author derived
both bounds from the four inputs below. Their stated estimates
and the indicated proof sections are used at their recorded
standing, without rederiving the underlying results. No formal
verification is claimed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_index|L14031]]
supplies the unrestricted walk on complete blocks, its bounded
martingale correction and the neighborhood estimate in Sections
1 and 2 of its proof.
[[theory/models_computation/tao_power_rate/L14095_finite_measure_at_the_critical_gauge/_index|L14095]]
gives the conditional exponential tail for block durations in
Section 1 of its proof.
[[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_index|L13804 (2)]]
gives a lower bound for the proportion of binary classes
admitting all the simultaneous mergers.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]]
counts strict integer arrivals in each such class with one
ternary digit prescribed. All four inputs are recorded at tier 0.

## How to verify

No finite search is needed. Check strictness by
$2^{127t}>3^{128k_t}$. At target $1$ reverse the paths
$1,2,1$ and $4,2,1$. Their inverse words $01$ and $00$ have
offsets $1/4$ and $0$ and weights $3/4$ and $1/4$. They satisfy
the substitution in (5) of the proof for $d=b=1$. Only the second
word has a cut at date one. Both are formally strict, while the
first fails the integer test at date two.

For the bounds check the last block in Section 3, the uniform
subtraction at the two endpoints in Section 5 and the use of
whole lists from the root in Section 7.

## Roadmap

Both bounds are proved for the unrestricted strict section at
tilt $1/128$.
