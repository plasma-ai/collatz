---
name: theory/g2_divergence/L14328_tail_oscillation_of_the_minus_inverse_price
desc: |
  For the minus inverse price, the terms with representative one
  determine both extreme limits of the scaled tail. They differ
  by a factor of three halves. The remaining sum has a finite
  moment of order log_3 2. This concerns the minus sign alone.
tags: []
sources: []
id: L14328
statement: |
  Append independent gaps g_i on the right with Pr(g_i=k)=2/3^k
  for integers k>=1. Put G_i=sum_(j=1)^i g_j. For n>=0 let A_n
  be the unique odd integer in (0,2*3^n) congruent to
  -sum_(i=1)^n 3^(i-1) 2^(-G_i) modulo 3^n, so A_0=1.
  Put s=log_2 3, C=3^s/2, alpha=1/s, delta=1/(1+s),
  lambda=2/3, D=C/(C-1), W=sum_(n>=0) C^n/A_n and
  R=sum_(n>=0 with A_n>1) C^n/A_n. Then E[R^alpha]<infinity.
  For m>=0 let K_m=lambda^(-m) Pr(A_m=1). There is a finite
  K>=1 with 0<=K-K_m=O((lambda C^alpha)^(-m)).
  As real z tends to infinity the liminf and limsup of
  z^delta Pr(W>z) are lambda K D^delta and K D^delta respectively.
  [map: inverse gaps for the odd part of 3x-1]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T00:37:18Z
updated: 2026-12-23T01:03:31Z
---

# theory/g2_divergence/L14328_tail_oscillation_of_the_minus_inverse_price

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14328_tail_oscillation_of_the_minus_inverse_price/_proof|_proof]]: Decode each depth separately. Cut one step before the binary
length of the source and bound runs of odd steps through first
arrival at one. Use the nested representatives for the limits.

***

**Deleting the terms at one leaves a finite moment above the
cutoff for the minus inverse price. The scaled tail of the full
sum oscillates by a factor of three halves.**

## Statement

Append independent gaps on the right, with $\Pr(g_i=k)=2/3^k$
for integers $k\ge1$. Write $G_i=g_1+\cdots+g_i$. For $n\ge0$ let
$A_n$ be the unique positive odd integer below $2\cdot3^n$ with
$$
 A_n\equiv-\sum_{i=1}^n3^{i-1}2^{-G_i}\pmod{3^n},
$$
using modular inverses. In particular $A_0=1$. Put
$$
 s=\log_2 3,\quad C=3^s/2,\quad \alpha=1/s,\quad
 \delta=1/(1+s),\quad \lambda=2/3,\quad D=C/(C-1).
$$
Use the same infinite gap sequence for all the terms of
$$
 W=\sum_{n\ge0}\frac{C^n}{A_n},\qquad
 R=\sum_{\substack{n\ge0\\A_n>1}}\frac{C^n}{A_n}.
$$
Then $\mathbb E R^\alpha<\infty$. For $m\ge0$ write
$K_m=\lambda^{-m}\Pr(A_m=1)$. There is a finite $K\ge1$ with
$$
 0\le K-K_m\ll(\lambda C^\alpha)^{-m},\qquad
 \lambda C^\alpha>1 .
$$
For real thresholds $z$,
$$
 \liminf_{z\to\infty} z^\delta\Pr(W>z)=\lambda K D^\delta,
 \qquad
 \limsup_{z\to\infty} z^\delta\Pr(W>z)=K D^\delta .
$$

## What it says

The representatives stay at one through a last depth $M$ and
then leave it forever, almost surely. Their contribution through
that depth is $1+C+\cdots+C^M$. Each positive odd source that
reaches one under the odd part of $3x-1$ adds $3^{-e}$ to $K$,
where $e$ counts even shortcut departures before its first visit.
For example, $3\to4\to2\to1$ adds $3^{-2}$ to the contribution
of the source $1$. Counting only initial strings of unit gaps
would miss part of the constant.

## What it does not give

The bounds do not describe the transition immediately above each
geometric sum. They give no higher moment for the positive sign
and require no assumption that every orbit of the minus map
reaches one.

## What was on file and what is new

[[theory/g2_divergence/L14107_moments_of_inverse_prices/_index|L14107]]
gives the minus moment cutoff at $\delta$. The proof there uses
unit gaps for divergence. Here the full first-visit sum gives
the two tail constants, and deleting the terms at one gives a
finite moment at the larger order $\alpha$.

The first-visit tree in
[[theory/models_computation/tao_power_rate/L14157_two_largest_syracuse_atoms/_proof|L14157, Section 1, equation (3)]]
weights a path with $e$ even departures by $2^{-e}$ for gaps of
law $2^{-g}$. Here the weight is $3^{-e}$.
[[theory/models_computation/tao_power_rate/L14046_power_sums_of_ternary_offsets/_index|L14046]]
controls entropy rates for the offset at a single depth. The
tail here uses the nesting across depths.

**The search behind "new".** The search on 2026-12-23 covered
the ledger, theory, research and library pages for inverse prices,
minus tails, first-visit trees, gap potentials, $2/3^g$, $3^s/2$
and $W_-^p$. The comparison concerns the results above. There
was no outside literature search or priority assessment.

## Standing

Recorded at tier 0. The statement and argument come from working
notes on the minus inverse price. Two Astra readers independent
of the writer and the card author checked the argument separately.
One reconstructed the first-arrival estimate and both limits.
The other tested the cut inside a gap, the exceptional step at
four and the strict inequalities at the jump levels. The card
author derived all the estimates here. No step relies on a
report alone. No independent verification record is filed.

**Dependency roles.** The proof is self-contained. The three
claims above serve only for comparison.

## How to verify

In the [proof](_proof.md), check the direction of gap decoding at
a fixed depth, the sum of the prefix weights at fixed odd count
and the bound on runs before first arrival. For the tail, keep
the original order of the gaps across depths and check strict
exceedance at both sequences of thresholds. All inequalities
are derived directly.

## Roadmap

The moment of the remaining sum and the two tail limits require
no further mathematical input.
