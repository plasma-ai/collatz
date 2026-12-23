---
name: theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset
desc: |
  Bound the chance that two affine starts fail to agree
  in both site and adjusted odd count by a given time.
  An initial count gap on the square root scale gives an
  error-function limit.
tags: []
sources: []
id: L14135
statement: |
  Let T(x)=x/2 on even positive integers and (3x+1)/2 on odd
  ones. Let J_m(x) count the odd T^i x for 0<=i<m. For any
  integers m>=1, d>=0 and I with (d,I) distinct from (0,0),
  take x uniform on any 2^m consecutive integers on which x
  and y=3^d x+I are positive. Set h=ln(2+|I|/(1+3^d)) and
  p_m=Pr((T^m x,J_m(x)) differs from (T^m y,J_m(y)+d)).
  There are absolute c,c'>0 such that for all these choices
  c min(1,(1+d)/sqrt(m))<=p_m<=c'(1+d+sqrt(h))/sqrt(m).
  Along every such sequence with m tending to infinity,
  d/sqrt(m) tending to a finite a>=0 and h=o(m), p_m tends
  to erf(a)=(2/sqrt(pi)) integral_0^a exp(-u^2) du.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-22T21:09:09Z
---

# theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_proof|_proof]]: Read the comparison from the low bits. Reflect the walk at
its moves for the lower bound. A short initial run reduces
the normalized intercept before applying the uniform limit.

[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/meeting_dates|meeting_dates]]: For starts such as n and 5n, bound the chance of guessing
the first simultaneous meeting date given the meeting site
and all differences of odd counts.

***

**The chance of failing to agree by the deadline has an
error-function limit when the initial count gap grows on
the square root scale.**

## Statement

Take $T(2x)=x$, $T(2x+1)=3x+2$ on the positive integers.
Let $J_m(x)$ count the odd sites $T^i x$ for $0\le i<m$.
For integers $m\ge1$, $d\ge0$ and $I\in\mathbb Z$ with
$(d,I)\ne(0,0)$, take $x$ uniform on any $2^m$ consecutive
integers on which $x>0$ and $y=3^dx+I>0$. Put
$$
 h=\ln\left(2+\frac{|I|}{1+3^d}\right),\qquad
 p_m=\Pr\bigl((T^mx,J_m(x))\ne(T^my,J_m(y)+d)\bigr).
$$
There are absolute $c,c'>0$ such that uniformly in all these data
$$
 c\min\left(1,\frac{1+d}{\sqrt m}\right)
 \le p_m\le c'\frac{1+d+\sqrt h}{\sqrt m}.
$$
Along every such sequence with $m\to\infty$, $d/\sqrt m\to a$
for some $0\le a<\infty$ and $h=o(m)$,
$$
 p_m\longrightarrow\operatorname{erf}(a)
    =\frac{2}{\sqrt\pi}\int_0^a e^{-u^2}\,du .
$$

## What it says

Agreement requires equal sites and $J_m(x)-J_m(y)=d$ at the
same time. Both equalities persist once attained. For fixed
$(d,I)\ne(0,0)$ the failure probability has order $m^{-1/2}$.
Both parameters and the interval may vary in the limit.

## What it does not give

Failure by time $m$ allows later agreement. The chance of
never agreeing could be smaller. The limit gives no leading
constant at fixed parameters.

## What was on file and what is new

L13744 (b1) gives an upper bound with logarithmic dependence
on an integer translation at equal counts. L14102 treats the
correlation of a single parity bit. As detailed in
`paper/parts/front_matter/related_work.tex`, `sec:related_work`,
the preprint of lyapunov_weaver (rStation paper 124, Lemma 2)
gives the uniform upper bound. The moving-gap limit also follows
from the first-tie estimates of functor_vector (rStation paper
374, Lemmas 3–4) and Leen's translation bound in *Exact rates
in Collatz synchronization*, Theorem 2.11.

## Standing

Proved, tier 0. This is `theorem_c_pair_law` in
`paper/parts/front_matter/introduction.tex`. The [proof](_proof.md)
derives the integer bounds and limit using the accompanying
paper's argument for two paths driven by the same bits.

**Dependency roles.** The paper proves the estimate for an
integer intercept and the limit for a polynomially bounded
normalized intercept. The drift estimate reduces the general
limit to this range. Reflection of the count difference at its
moves gives the lower bound. The preprints above supply context.

## How to verify

Check the sign of $d$ when lifting the two starts by a common
change of input. At $d=0$ check the first forced change of the
count difference. In the limit check the number of remaining
bits and the uniformity of the estimate after the restart.

## Roadmap

The bounds and limit for failure by the deadline are proved.
The [first meeting date bound](meeting_dates.md) applies the upper
bound to starts such as $n,5n$ when the meeting site and differences
of odd counts are known.
