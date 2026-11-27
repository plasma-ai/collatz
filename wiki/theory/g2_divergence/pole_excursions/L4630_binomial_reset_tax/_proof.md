---
name: theory/g2_divergence/pole_excursions/L4630_binomial_reset_tax/_proof
title: "An open growth tax for the exact binomial reset family \u2014 argument"
desc: "An open growth tax for the exact binomial reset family."
tags: []
sources: []
created: "2026-10-27T10:50:00Z"
updated: 2026-10-27T11:06:55Z
---

# An open growth tax for the exact binomial reset family — argument

The object is a single specified rational orbit for each $J=113+5k$,
not an arbitrary rational of that denominator. Starting from
$c=10/17$, $a=(17/32)3^J$, the zero root is

$$
\beta=\frac{10\,3^J+32}{17\,3^J}.
$$

[[theory/g2_divergence/pole_excursions/L4629_zero_root_and_reset_termination/_index|L4629's positive-pole argument]]
proves that the first formal zero-block reset has finite length $N$ and
input odd count $A\ge J$. The proposed additional estimate is

$$
2^{32N-A}\ge3^{32A},
\quad\text{equivalently}\quad
N\ge A\left(\log_2 3+\frac1{32}\right).                 \tag{PB}
$$

No all-parameter proof is supplied.

## Exact recurrence and finite first test

Start with $Q=3^J$, $p=10Q+32$, $A=N=0$. While $Q>1$, let
$e=p\bmod2$. If $e=0$, replace $p$ by $p/2$. If $e=1$, replace
$Q$ by $Q/3$, then replace $p$ by $(p+17Q)/2$ and increase $A$ by one.
Increase $N$ at every step. Once $Q=1$, the positive root is $p/17$.
An even step halves $p$; an odd step sends it to $(3p+17)/2$ and
increases $A$. The exact crossing condition is then

$$
p+17\le32\,3^{A-J}.
$$

No earlier crossing is possible while $A<J$, by L4629. All numerators
and divisions here are integers; each odd-denominator parity is its
actual numerator parity.

The checker starts from the full binomial for every $0\le k\le256$,
and all $257$ resets satisfy (PB) by integer exponent comparisons.
The smallest tested $N/A$ is $420/229$, attained at $J=A=458,N=840$.
Ten selected rows are also replayed using rational one-step pole updates,
independently of the integer implementation. This finite check neither
extends to $k>256$ nor changes the open standing.

## Possible use and the exact additional gaps

For a fixed original input put
$H=\log_2 P_{\rm input}-J/32$. The negative eleven-cycle of
[[theory/g2_divergence/pole_excursions/L4628_paid_resonance_full_depth_obstructions/_index|L4628]]
has $\Delta J=4$, $\Delta\log_2P=7\log_2 3-11$;
$3^{56}<2^{89}$ proves a strict decrease in $H$.
The positive seven-cycle has $\Delta J=5$ and multiplier $9/128$;
$3^{64}<2^{229}$ proves another strict decrease.
During this reset, (PB) would give

$$
\Delta H=A\log_2 3-N+A/32\le0.
$$

At its endpoint $J\le0$, the original condition $P_{\rm input}\ge1$
gives $H\ge0$. This suggests a way to bound repeated shadows using a
fixed original growth budget. It is not yet a global argument:
$H$ can be negative without bound when $J$ is large and positive,
bridges may increase it, and arbitrary actual output words need not
decompose into these two cycles and pure zero blocks.

The proof must exploit the full binomial numerator. L4629 gives exact
positive local counterexamples to any replacement by positivity and a
ternary denominator alone. Even a proof of (PB) would leave controlled
bridge costs, actual word occurrence and original-source acquisition
open. No strictly weaker K or solution of L528 is claimed.
