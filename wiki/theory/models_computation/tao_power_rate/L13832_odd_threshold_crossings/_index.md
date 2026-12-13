---
name: theory/models_computation/tao_power_rate/L13832_odd_threshold_crossings
desc: |
  The largest inverse offset over a ternary
  residue has a finite moment at every order
  below two. Its first crossings of odd positive
  thresholds have exponentially small total mass
  at large depths.
tags: []
sources: []
id: L13832
statement: |
  At a ternary unit z let M_n(z) be the greatest
  offset on a path of n odd returns ending in the
  given terminal class modulo 3^(n+1) with unit source.
  Use zero on multiples of three. With Haar probability
  m on the ternary integers, M_n increases to a function
  M in L^p for every 0<p<2. For every integer a>=0
  the sum of m{M_a<=y<M} over all positive odd integers
  y is O(3^(-a/40)).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13830]
created: 2026-12-13T10:49:23Z
updated: 2026-12-13T10:56:39Z
---

# theory/models_computation/tao_power_rate/L13832_odd_threshold_crossings

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13832_odd_threshold_crossings/_proof|_proof]]: Bound offset moments by summing norms over
suffix lengths. Count first crossings by parity
at the rational source and by the number of
different maximizing prefixes on positive lifts.

***

**One count bounds the error from stopping an inverse
search at a fixed depth, summed over all positive odd
thresholds.**

## Statement

Use $T(2x)=x,T(2x+1)=3x+2$ on the positive integers.
For odd $x>0$ put $g(x)=v_2(3x+1)$ and
$Sx=(3x+1)/2^{g(x)}$. An ordinary unit is a positive
integer coprime to six. Write $H_i(x)$ for the sum
of the gaps $g$ on $i$ odd returns starting at $x$.

Let $m$ be Haar probability on the ternary integers
$\mathbb Z_3$, so each residue modulo $3^i$ has mass
$3^{-i}$. A ternary unit is an element not divisible
by three. At a ternary unit $z$ choose any ordinary
unit $v$ congruent to $z$ modulo $3^{n+1}$ and set
$$
 M_n(z)=\max_{\substack{x\ {\rm ordinary\ unit}\\S^nx=v}}
              \big(v-3^n2^{-H_n(x)}x\big).
$$
This is independent of the choice of $v$ by
[[theory/models_computation/tao_power_rate/L13830_product_on_one_ternary_period/_proof|the proof of L13830]].
Set $M_n(z)=0$ elsewhere. Thus $M_0=0$.
Then $M_n$ increases weakly to a function $M$ with
$$
     \int M^p\,dm<\infty\qquad(0<p<2).                         \tag{1}
$$
For any integer $a\ge0$,
$$
 \sum_{y>0\ {\rm odd}}m\{M_a\le y<M\}\ll 3^{-a/40}.          \tag{2}
$$
The constant is absolute.

## What it says

A single ternary residue can cross many integer
thresholds. At a first crossing one can recover the
gap word and the threshold together from a small
negative rational number.

## What it does not give

The assertion concerns the ternary average. It
gives no pointwise time bound at a specified
ordinary input.

## Comparison

L13830 counts ordinary maximizing sources on an
interval. Here the source used for counting is
obtained by inverting the winning word at a different
target, namely the threshold it just crossed.

The search covered odd thresholds, offset moments,
first crossings and greatest offsets in the ledger,
theory, research and library.

## Standing

Proved, tier 0, recorded by Plasma AI. L13830 gives
the unit trit rule and the maximizing prefix property.

## How to verify

Check the measure for each fixed inverse word, the
strict inequalities at a first crossing, the number of
terminal classes per numerator and the number of
winning prefixes at each depth.

## Roadmap

- [x] Sum the error over all thresholds.
- [ ] Independent adversarial verification for tier 1.
- [ ] Determine the asymptotic tail of $M$.
