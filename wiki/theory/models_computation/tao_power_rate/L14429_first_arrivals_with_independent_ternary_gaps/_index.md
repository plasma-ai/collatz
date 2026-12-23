---
name: theory/models_computation/tao_power_rate/L14429_first_arrivals_with_independent_ternary_gaps
desc: |
  For a prescribed translate of an independent ternary gap sum,
  the total normalized first-arrival mass is o(sqrt d) in a
  central band of width o(sqrt d). The estimate allows every
  odd date. It does not apply to the inverse law at a second
  fixed integer.
tags: []
sources:
  - "Corvaja and Zannier, On the length of the continued fraction for values of quotients of power sums (2005), p. 741, finite-place rational Subspace Theorem."
  - "Bugeaud and Laurent, J. Number Theory 61 (1996), Theorem 3, as quoted in L591 (C.1)."
id: L14429
statement: |
  Assume the finite-place rational Subspace Theorem and the
  two-logarithm bound of L591 (C.1) at three. Let f be the
  density in L13786, zero on nonpositive arguments. From a
  fixed positive odd integer x=u_0, choose g_i>=1 with mass
  f(u_i)/(3f(u_(i-1))) for u_i=(2^(g_i) u_(i-1)-1)/3. For a
  positive integer gap sequence g put H_i=sum_(s=1)^i g_s
  and Z(g)=sum_(i>=1) 3^(i-1) 2^(-H_i) in Z_3. Put
  D_x=x-Z(g). Independently let Z_* be Z of independent gaps
  with mass 3/4^r at every integer r>=1. Set S(v)=(3v+1)
  /2^(v_2(3v+1)) on positive odd integers and let tau_x(v)
  be the least j>=0 with S^j(v)=x, infinity if none.
  For integers d>=1, b>=0, h and a translate a in 3 Z_3,
  let F(b,h) be
  3^(d+b) times the probability that D_x/(a-Z_*) equals
  3^b 2^(-h) modulo 3^(d+b) and u_b is an integer with
  tau_x(u_b)=b. Let P(b,h) omit the first arrival condition.
  For x=1 and b>=1, F(b,h)=P(b,h)-P(b-1,h-2), with each
  P at its own precision. For x=5, F=P. Uniformly for
  integer d>=1, real L>=0 and a prescribed for that d,
  sum_(b>=0) sum_(h in Z, |h-b log_2 3|<=L) F(b,h)
  <<_x 1+L+d^(7/16) ln^3(2d). Count integer h even when
  residues repeat. [map: positive odd return S]
status: proved
tier: 0
depends_on: [L591, L13744, L13786, L13889]
created: 2026-12-23T03:04:49Z
updated: 2026-12-23T03:18:23Z
---

# theory/models_computation/tao_power_rate/L14429_first_arrivals_with_independent_ternary_gaps

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14429_first_arrivals_with_independent_ternary_gaps/_proof|_proof]]: Sum by integer trial positions. Bound ternary character sums
with the gap total retained, compare two continuations of the
same prefix, then replace a duration in a partition adapted
to the remaining test. Summing over positions preserves mass.

***

**With independent gaps in the denominator, even summing the
first arrivals at all odd dates gives $o(\sqrt d)$ when the
clock band has width $o(\sqrt d)$.**

## Statement

Assume the finite-place rational Subspace Theorem and the
two-logarithm estimate of L591 (C.1) at three. For positive odd
integers put
$$
 S(v)=\frac{3v+1}{2^{v_2(3v+1)}},\qquad
 \tau_x(v)=\inf\{j\ge0:S^j(v)=x\},\qquad \inf\varnothing=\infty.
$$
For a sequence of positive integer gaps $g$ write
$$
 H_i=\sum_{s=1}^i g_s,\qquad
 Z(g)=\sum_{i\ge1}3^{i-1}2^{-H_i}\quad\text{in }\mathbb Z_3 .
$$
Take $f$ to be the left-continuous real density of the same series
evaluated over the reals with independent gap probabilities $2^{-r}$
at $r\ge1$. Extend it by zero on nonpositive arguments.

Use two independent experiments.

- From $u_0=x$ a fixed positive odd integer, choose gap $g_i=r$
  with probability $f(v)/(3f(u_{i-1}))$ where
  $v=(2^r u_{i-1}-1)/3$, and set $u_i=v$. Put $D_x=x-Z(g)$.
- Take $Z_*=Z(g^*)$ with independent gaps of mass $3/4^r$
  at $r=1,2,\ldots$.

Choose $d\ge1$ integral and $a\in3\mathbb Z_3$. For integers
$b\ge0$ and $h$ let $P(b,h)$ be $3^{d+b}$ times the probability of
$$
 \frac{D_x}{a-Z_*}\equiv 3^b2^{-h}\pmod{3^{d+b}} .
$$
The denominator is a ternary unit. The event forces $u_b$ to be
an integer. Write $F(b,h)$ for the same normalized mass restricted
to $\tau_x(u_b)=b$. For $x=1$ and $b\ge1$ this is
$P(b,h)-P(b-1,h-2)$. For $x=5$ it is $P(b,h)$.

Put $\theta=\log_2 3$. Then for every real $L\ge0$,
$$
 \sum_{b\ge0}\ \sum_{\substack{h\in\mathbb Z\\ |h-\theta b|\le L}}
 F(b,h)\ll_x 1+L+d^{7/16}\ln^3(2d).                       \tag{1}
$$
Use one prescribed $a$ throughout the sum. It may vary with $d$.
Different integer clocks count separately even for equal residues.

## What it says

If $L\to\infty$ and $L=o(\sqrt d)$, every fixed pair $(b,h)$
is eventually included. The full sum divided by $\sqrt d$ tends
to zero uniformly in the translation. A test requiring a positive
limit on this scale must distinguish its denominator from this
independent gap model.

## What it does not give

The denominator for a second fixed inverse target uses conditional
gap weights. The proof gives no lower bound there. It also gives
no estimate of this strength for unrestricted laps at one or
arbitrary unit multipliers replacing $2^{-h}$.

## What was on file and what is new

[[theory/models_computation/pair_trace/L9184_squared_clock_affine_law/_index|L9184]]
identifies the ternary gap law with squared inverse clocks and
detects persistent variation from one digit to the next.
[[theory/models_computation/tao_power_rate/L14209_moments_of_the_cost_on_successful_starts/_index|L14209]]
and
[[theory/models_computation/tao_power_rate/L14360_cycle_poles_of_gap_likelihood_moments/_index|L14360]]
compare forward word likelihoods to the same product gap law.
Here the denominator is the translated sum in $\mathbb Z_3$.
The bound controls the sum of first-arrival masses with no
cutoff on the odd date.

**The search behind "new".** On 2026-12-23 the ledger, theory
and research pages and library cards were searched for tilted
gaps, $3/4^g$, $3/4^a$, $3/4^r$, independent denominators,
prescribed ternary translates and first arrival sums. There was
no outside literature search or priority assessment.

## Standing

Proved at tier 0 under the stated inputs. The statement and
argument come from working notes on translated ternary gap sums
and a dyadic partition of the clock range. Two Astra readers
examined the source argument independently of this writeup.
The card author derived the [proof](_proof.md),
using a common frequency estimate for the initial localization
and the two continuations. The following inputs are used as
stated, without rederiving them. These readings confer no
verification tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]]
normalizes the inverse transition pointwise and bounds $f$ by
a quadratic envelope.
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
bounds the correction before first arrival.
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744 (b1)]]
bounds the time to merge two fair paths at equal odd counts.
[[theory/g1_tower/L591_linear_forms_import_row/_index|L591 (C.1)]]
supplies the valuation bound for the independent bases $2,r$
at three in the unequal intervals. These four cards are at
tier 0. The library records
[[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|the two-logarithm theorem behind L591]]
and the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
at read status claims checked. The latter excludes collisions
and bounded digit costs using fixed forms at infinity, two
and three. The threshold can be ineffective.

## How to verify

Check the cancellation of both inverse weights before summing.
In the Fourier proof keep the duration event through the change
to counts from the right. In the two-copy argument check the
residue bound before conditioning on any count guess. Use the
original copies for the conditional second moments. Sum each
whole level of the partition before selecting intervals, then
sum the convolution over integer positions. No finite search
is needed.

## Roadmap

The estimate is complete for the indicated independent gaps.
An application to positive integer visits would need to control
how the conditional inverse law at a fixed source changes the
sum in (1).
