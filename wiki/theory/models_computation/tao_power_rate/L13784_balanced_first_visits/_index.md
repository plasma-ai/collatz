---
name: theory/models_computation/tao_power_rate/L13784_balanced_first_visits
desc: |
  The reciprocal sum for first arrivals at 1 in 2m shortcut
  steps with m odd departures, multiplied by sqrt(pi m),
  tends to ln(4/3)/2 times the density reaching 1.
tags: []
sources: []
id: L13784
statement: |
  Let T divide evens by 2 and take odd x to (3x+1)/2. Write N_H
  for the odd count before time H, rho for the natural density
  among odd starts of those reaching 1, and c=ln(4/3)/2. For
  m>=1 sum 1/x over all positive x with N_(2m)=m, T^(2m)x=1
  and T^(2m-2)x different from 1. This sum times sqrt(pi m)
  tends to c rho. On odd inputs alone the multiplier is
  sqrt(4 pi m) for the same limit. Equivalently on all words
  of length 2m with ones at 0<=i_1<...<i_m<2m-2 put
  C=sum_j 3^(m-j) 2^i_j and keep C=4^m mod 3^m. The sum of
  1/(1-C/4^m) over these words times sqrt(pi m)(3/4)^m
  tends to c rho. The weights are uniformly bounded. A limsup
  at least c is equivalent to full convergence. More generally
  put h=2-log_2 3. Let A_m(t) be the reciprocal sum on odds
  first visiting 1 at time 2m-t with m odd departures. Let
  p_m be the law of 2m minus the sum of m independent positive
  gaps of masses 2^(-a). Then ||A_m-c rho p_m||_1 tends to
  zero. For every fixed 0<gamma<h, sqrt(m) times the maximum
  absolute error over integers t<=gamma m tends to zero.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13782, L13783]
created: 2026-12-12T05:44:25Z
updated: 2026-12-12T05:46:14Z
---

# theory/models_computation/tao_power_rate/L13784_balanced_first_visits

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13784_balanced_first_visits/_proof|_proof]]: Taking consecutive differences at site 1 isolates the first
visits. A bound for distinct paths confines late source terms
to offsets away from the center of the gap law.

***

**The weighted count on one balanced row measures the whole
basin of 1. All the weights are positive and bounded.**

## Statement

Let $T$ divide even inputs by two and take odd $x$ to $(3x+1)/2$.
Write $N_H(x)$ for the number of odd states among $T^i x$ for
$0\le i<H$. Let $\rho$ be the natural density among odd starts
of those reaching 1. Put $c=\tfrac12\ln(4/3)$.

For $m\ge1$ take all binary words of length $2m$ with $m$ ones
and ending in two zeros. Number positions from zero. For ones
at $i_1<\cdots<i_m$ set
$$
 C(w)=\sum_{j=1}^m3^{m-j}2^{i_j}.
$$
Keep the words with $C(w)\equiv4^m\bmod 3^m$. Then
$$
 \lim_{m\to\infty}
 \sqrt{\pi m}\,(3/4)^m\sum_w\frac1{1-C(w)/4^m}=c\rho .          \tag{1}
$$
On these words $0\le C(w)/4^m\le 1-\epsilon$ for some
absolute $\epsilon>0$.

The expression on the left before taking the limit is exactly
$$
 \sqrt{\pi m}
 \sum_{\substack{x\ge1,\ N_{2m}(x)=m\\ T^{2m}x=1,\ T^{2m-2}x\ne1}}
 \frac1x .
$$
These are first visits to 1. Restricting to odd inputs and
replacing the multiplier by $\sqrt{4\pi m}$ gives the same limit.
For either test a limit superior at least $c$ is equivalent to
every positive integer reaching 1.

More generally take $A_m(t)$ to be the sum of $1/x$ over positive
odd starts first reaching 1 at shortcut time $2m-t$ with exactly
$m$ odd departures. Use zero for impossible times. Let $p_m$
be the law of $2m-H_m$, where $H_m$ is the sum of $m$ independent
positive gaps of masses $2^{-a}$. Then
$$
 \|A_m-c\rho\,p_m\|_1\to0,\qquad
 \sqrt m\,\sup_{t\le\gamma m}|A_m(t)-c\rho\,p_m(t)|\to0           \tag{2}
$$
for each fixed $0<\gamma<2-\log_2 3$. The supremum is over
integers. The first limit uses all offsets.

## What it says

Only one odd count at one time is needed per depth. In (1) the
word conditions are a fixed suffix, a count of ones and one
congruence. A lower bound attaining $c$ along any unbounded
sequence of depths would settle both escape and additional cycles.

## What it does not give

The local limit identifies the constant in terms of $\rho$.
It leaves the sharp lower bound open. Absolute summability in
the proof gives no rate for the mass with late arrival times.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
bounds a count of first visits from below.
[[theory/models_computation/tao_power_rate/L13783_one_more_parity_bit/_index|L13783]]
expresses the exceptional density by a signed parity sum. Here
the summable source in that proof gives a local limit for
first arrivals and a positive sum for the complementary density.

**The search behind this comparison.** Searches in the ledger,
theory, research and library covered balanced parity words,
first visits at a fixed clock and local limits for arrival times.
The comparison is confined to this corpus.

## Standing

Proved, tier 0, recorded by Plasma AI. The source and the
density formula are from the proof of
[[theory/models_computation/tao_power_rate/L13783_one_more_parity_bit/_index|L13783]].
The implication from density one to convergence uses
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]].

## How to verify

Check the terms at times zero and one in the first differences
of the arrival measures. Check the bound for the late source
terms before applying the local limit theorem. For the word
form, check the suffix, the contribution of the powers of two
and the uniform bound on the reciprocal weights.

## Roadmap

- [x] Isolate a single time and a single odd count.
- [x] Give the test on words with bounded positive weights.
- [ ] Independent adversarial verification for tier 1.
- [ ] Prove the lower bound $c-o(1)$ on an unbounded sequence.
