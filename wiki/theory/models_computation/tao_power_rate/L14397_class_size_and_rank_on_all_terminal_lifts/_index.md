---
name: theory/models_computation/tao_power_rate/L14397_class_size_and_rank_on_all_terminal_lifts
desc: |
  With independent parity bits of odd probability 3/4, the
  chance of at least B words in the sampled class has order
  1/(B sqrt(ln(2B))) once the length exceeds a constant times
  ln(2B). Count all tied or better arrivals at each compatible
  terminal. The largest of these counts has the same tail
  order. The probability law is on words.
tags: []
sources: []
id: L14397
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers. Sample
  independent chronological bits with probability 3/4 of a
  one at each step. Let h count ones in the first m bits.
  A compatible terminal y is any T^m x with these departure
  parities. Let K_m count length-m words with h ones that
  reach the same terminal. This count is independent of the
  compatible y. Let R_m be the maximum over compatible y of
  the number of length-m words reaching y with at least h
  ones, including ties. For absolute positive c,C,A and
  every integer m>=0 and real B>=1,
  Pr(K_m>=B)<=Pr(R_m>=B)<=C/(B sqrt(ln(2B))).
  If m>=A ln(2B), Pr(K_m>=B)>=c/(B sqrt(ln(2B))).
  Both means have order sqrt(1+m). The increasing limit
  K_infty is finite almost surely and Pr(K_infty>=B) has
  order 1/(B sqrt(ln(2B))) for all B>=1.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13756, L14106]
created: 2026-12-23T02:44:20Z
updated: 2026-12-23T03:18:23Z
---

# theory/models_computation/tao_power_rate/L14397_class_size_and_rank_on_all_terminal_lifts

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14397_class_size_and_rank_on_all_terminal_lifts/_proof|_proof]]: Locate the first crossings of the reciprocal multiplier
in one class. Count strict continuations after the last
minimum of a reversed prefix. Erase surplus ones to pass
from class size to rank. Fair crossings give the lower bound.

***

**The size of a random class and the largest rank over all its
terminal lifts have the same tail order.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on the positive integers. Read
independent bits in forward order with probability $3/4$ of a one.
For the first $m\ge0$ bits $w$, let $h$ count the ones and let
$Y(w)$ consist of all $T^m x$ with $x\ge1$ whose first $m$
departure parities are $w$. Write $N_m(y,j)$ for the number
of length-$m$ words with $j$ ones that reach $y$.

Each $Y(w)$ consists of all positive integers in one class
modulo $3^h$.
For any $y\in Y(w)$ define the class size and the rank by
$$
 K_m=N_m(y,h),\qquad
 R_m=\max_{z\in Y(w)}\sum_{j=h}^m N_m(z,j).
$$
The first count is the same for all such $y$. Both counts
include $w$ and all ties. The maximum uses a single terminal
for all terms of the sum.

There are absolute constants $c,C,A>0$ such that for every
real $B\ge1$ and every $m$,
$$
 \Pr(K_m\ge B)\le\Pr(R_m\ge B)
                 \le\frac{C}{B\sqrt{\ln(2B)}}.                 \tag{1}
$$
For $m\ge A\ln(2B)$,
$$
 \Pr(K_m\ge B)\ge\frac{c}{B\sqrt{\ln(2B)}}.                     \tag{2}
$$
In particular
$$
 \mathbb E K_m\asymp\mathbb E R_m\asymp\sqrt{1+m}.
$$
Along the same sequence of bits $K_m$ increases to a finite
$K_\infty$ almost surely, with
$$
 \Pr(K_\infty\ge B)\asymp\frac{1}{B\sqrt{\ln(2B)}}
 \qquad(B\ge1).
$$

## What it says

The limiting class has infinite mean. Even so, the probability
of size at least $B$ is smaller than order $1/B$ by a factor
of order $\sqrt{\ln(2B)}$. Allowing arrivals with more ones
and choosing the terminal after seeing the word preserves
that saving.

## What it does not give

The probability law is on words. The estimates give no
comparison with the maximum odd count at a uniformly chosen
terminal prime to three. They do not determine the loss of
a search that repeatedly sorts and trims its list, or the
rank along a prescribed positive orbit.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14106_finite_classes_at_the_critical_count/_index|L14106]]
bounds the date of the last addition to the class.
[[theory/models_computation/tao_power_rate/L14046_power_sums_of_ternary_offsets/_index|L14046]]
gives exponential rates for power sums at a prescribed count.
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779]]
estimates the density of the ternary offset for gaps with
probabilities $2^{-g}$ at a uniform ternary argument.
Here the estimate concerns how many words accumulate in one
sampled class, including additions at early dates. The upper
bound uses the concentration of first crossing dates within
the class. The lower bound uses a change of bias at a crossing.

**The search behind "new".** The search on 2026-12-23 covered
the ledger, theory, research and library pages for class size,
class multiplicity, rank tail, rank including ties, tail of
the class, $|C_\infty|$ and $B\sqrt{\ln(2B)}$. No outside
literature search was made.

## Standing

Proved, tier 0, recorded by Plasma AI. The lower bound comes
from a first passage argument for equal-count mergers. The
upper bound comes from work on ranks in inverse lists. Two
Astra readers independent of the source and of this presentation
examined the strict arrival estimate and the crossing argument.
A Fable 5.2 referee checked the tail, mean and limit arguments
in Sections 1 to 6 assuming (6) and the class facts from
L14106. That reading did not cover the derivation of (6)
in Section 7 or verify either input.

The [proof](_proof.md) derives both tails and the mean estimates.
Its strict arrival lemma (6) is the formula for $K_z(t,k)$ in
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_proof|L14031, proof §1]].
Section 7 derives it here for every positive terminal from
the stated digit estimate below. Only the upper bounds with
the logarithmic saving use (6). The lower bounds and almost
sure finiteness use the elementary class properties alone.
No independent verification record is filed.

**Dependency roles.** Both inputs are used at tier 0.
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756 (a1), (E2)]]
allows one extra ternary digit to be replaced by a uniform
digit while retaining the duration. Section 7 takes exponent
ten to bound the absolute tail of the signed rows.
[[theory/models_computation/tao_power_rate/L14106_finite_classes_at_the_critical_count/_index|L14106, proof §1]]
identifies the classes and gives their inclusion under common
extension.

## How to verify

In Section 7 check the signed convolution at fixed count and
the period allowed in (15). Check that the extra digit is
redrawn at fixed duration. Verify the common lift in Section 1.
At a first crossing change the bias only on the stopped
prefix. In the comparison with a later crossing, leave
the remaining bits independent. Check that
erasing surplus ones bounds the rank simultaneously on all
compatible terminals.

## Roadmap

The two tails have matching order in the stated length range.
The bounds do not identify a leading constant.
