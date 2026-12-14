---
name: theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation
desc: |
  Iterate a decreasing map to an odd number or a
  power of two. The mean final exponent of two tends
  to the density of starts reaching one. The value
  one remains open. For either sign in the shortcut,
  the endpoint, odd excess and its maximum together
  give little information about one input trit.
tags: []
sources: []
id: L13856
statement: |
  On positive integers let T and T_- halve even x
  and take odd x to (3x+1)/2 and (3x-1)/2 respectively.
  For either map U let J_t(x) count odd departures
  in the first t steps, D_t=2J_t-t and
  Z_d(x)=(D_d(x),max_(0<=i<=d) D_i(x),U^d x).
  For real b>=2 put X=2^b and d=floor(b/2).
  For every N>0, uniformly in j mod 3 and U, the
  sum over triples z of the absolute values of
  X^(-1) sum_(1<=x<=X, Z_d(x)=z) (3[x=j mod 3]-1)
  is O_N(b^(-N)), with brackets denoting an indicator.
  The same bound holds for the first norm difference
  of the laws of Z_d for uniform starts through X in
  the class j mod 3 and uniform starts through X.
  Let P fix odd x and take even x to
  (3x+2^(v_2(x)))/4. Its iterates reach a fixed
  point, an odd integer or a power of two. Let H(x)
  be the exponent of two in that point. As the
  positive integer M tends to infinity the mean of
  H(x) through M and the fraction of starts through
  M reaching one under T both converge to the same
  positive number rho. The mean of H(x)-v_2(x)
  tends to rho-1. Its upper limit is nonnegative
  iff rho=1 iff every positive integer reaches one
  under T.
  [map: shortcut T, absolute negative shortcut T_- and decreasing map P]
status: proved
tier: 0
depends_on: [L13778, L13782]
created: 2026-12-14T05:25:53Z
updated: 2026-12-14T05:25:53Z
---

# theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13856_the_mean_terminal_valuation/_proof|_proof]]: Keep a minimum when splitting the reversed gaps.
One ternary digit then compares the three input
classes. Normalize the mean by the initial allowance
plus one and stop the resulting walk at a fixed
input size.

***

**The mean final exponent of two tends to the natural
density of the integers that reach one.**

## Statement

Use the shortcut $T$ and the absolute negative shortcut
$T_-$ on positive integers. Both halve even $x$. On
odd $x$ they give $(3x+1)/2$ and $(3x-1)/2$ respectively.
For either map $U$ let $J_t(x)$ count odd departures
among the first $t$ steps and put
$$
 D_t(x)=2J_t(x)-t,\qquad R_t(x)=\max_{0\le i\le t}D_i(x),
 \qquad Z_t(x)=(D_t(x),R_t(x),U^t x).
$$
For real $b\ge2$ put $X=2^b$ and $d=\lfloor b/2\rfloor$.
For every $N>0$, uniformly in $j\bmod3$ and $U$,
$$
 \left\|\frac1X\sum_{1\le x\le X}
   (3[x\equiv j\bmod3]-1)\delta_{Z_d(x)}\right\|_1
                      \ll_N b^{-N}.                         \tag{1}
$$
Brackets denote indicators, $\delta_z$ is unit mass
at $z$ and the norm sums absolute masses over all triples.
The same estimate holds for the difference of the two
probability laws obtained by sampling uniformly in the
class and uniformly on the full interval.

Write $v_2(x)$ for the exponent of two in $x$. Set
$$
 P(x)=
 \begin{cases}
   x & x\text{ odd},\\
   (3x+2^{v_2(x)})/4 & x\text{ even}.
 \end{cases}
$$
The iterates reach a fixed point, an odd number or
a power of two. Write $H(x)$ for its exponent of two.
Let $V$ be the set of positive integers that reach
one under $T$, including one itself. Both limits exist
and
$$
 \boxed{\lim_{M\to\infty}\frac1M\sum_{x=1}^M H(x)
   =\lim_{M\to\infty}\frac{\#(V\cap[1,M])}{M}
   =\rho>0.}                                                \tag{2}
$$

## What it says

Every change under $P$ multiplies the input by at
most $5/6$. Thus $H(x)=v_2(P^x(x))$ is a finite
calculation. The mean change satisfies
$$
 \lim_{M\to\infty}\frac1M\sum_{x=1}^M(H(x)-v_2(x))
                         =\rho-1.                           \tag{3}
$$
The upper limit of this mean is nonnegative if and
only if $\rho=1$, equivalently if and only if every
positive integer reaches one under $T$.

## What it does not give

The lower bound zero for the upper limit remains open.
The class estimate (1) controls the sum of the absolute
errors. For a triple of exponentially small mass it
gives no relative estimate. Only the class comparison
concerns $T_-$.

## Comparison

[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756 (E2)]]
controls the error in making high ternary digits uniform
while keeping the total length of a list of gaps. Here
one extra digit suffices. For the reversed gaps $g_i$
we also keep the minimum of the nonempty partial sums
of $2-g_i$. This determines $R_d$ given $D_d$.
The proof derives the digit bound using the method
described in [[../library/leen_2026_tilted_3_adic_syracuse_laws/_index|Leen's abstract]].

## Standing

Proved, tier 0, recorded by Plasma AI. The mean
identity, the criterion and the proof by stopping
at a fixed input size come from a working text
on the decreasing map. Two separate readers (Astra),
distinct from its writer and the author of this card,
checked the digit comparison and the limits respectively.
The proof here derives the argument, including (1)
for the joint observation, both signs and every fixed
power. No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (b)]]
gives the density of the invariant set $V$.
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
at ternary precision zero gives positive lower density
of visits to one and to any fixed odd target prime to
three on a path missing one.

## How to verify

Check the maximum just after each odd departure.
In the digit estimate retain both block minima and
both totals. Check the two ends of the image interval
for either sign. Follow the normalization by $r+1$
through the recurrence and the stopped path probabilities.
Take the large input limit with the lower cutoff fixed.

## Roadmap

- [x] Compare all three input classes with the full average.
- [x] Identify the mean terminal valuation and prove the criterion.
- [ ] Independent adversarial verification for tier 1.
- [ ] Prove the lower bound zero for the upper limit in (3).
