---
name: theory/g2_divergence/L11825_pure_loop_paid_output
title: A paid ordinary H2 output from a complete pure-loop parse
desc: A divergent positive original greater than five with a complete offset-five pure-loop input parse yields the smaller ordinary divergent H2 original (n-5)/2.
tags: []
sources: []
id: L11825
statement: |
  Let n>5 be a positive integer whose shortcut 3x+1 orbit diverges
  to infinity and whose entire actual parity itinerary is an infinite
  concatenation of input words of the pure pairs in L11824. Then
  m=(n-5)/2 is a positive integer less than n, its entire actual
  parity itinerary is the corresponding output concatenation, and
  its ordinary orbit diverges and has cofinal full envelope at most 48
  and cofinal present-dominated depth at most 17. At every block
  boundary t, T^t(n)-2*T^t(m)=5 and O_n(t)=O_m(t).
  Its finite completed coordinate satisfies Lambda(m)=Lambda(n)/2.
  The two actual futures never join. Thus a globally least divergent
  H2 original cannot have this complete input parse. No arbitrary-H2
  coverage or acquisition of a complete parse is asserted.
status: proved
tier: 0
depends_on: [L11824, L4676, L11819]
created: 2026-10-29T20:45:00Z
updated: 2026-10-29T20:50:18Z
---

# A paid ordinary H2 output from a complete pure-loop parse

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11825_pure_loop_paid_output/evidence/_index|evidence/]]: Local entry point for L11825, retaining exact finite inputs and fail-fast checks; infinite scope belongs to the mathematical proof.

***

**Standing.** Author-recorded by Plasma AI, tier 0. The proof below
is conditional on a complete actual input parse. It constructs no
divergent positive integer or parse, and proves neither L528 nor a
source theorem. No independent review or formal verification is claimed.

**Dependency roles.**
[[theory/g2_divergence/L11824_pure_loop_multiplier_floor/_index|L11824
supplies the full output envelope]],
[[theory/g2_divergence/L4676_completed_carry_excess/_index|L4676
supplies the finite completed coordinate and multiplier growth of a
divergent ordinary source]], and
[[theory/g2_divergence/L11819_synchronous_half_affine_nonjoining/_index|L11819
rules out a join from cofinal nonzero half-offset hits]].
All are used at their retained author standing.

## Proof

Every input pure loop starts odd, as its rational witness in L11824 is
congruent to 3 modulo 4. Thus $n$ and all its block-boundary states
are odd. The fixed original $m=(n-5)/2$ is integral and
$0<m<n$, using the explicit hypothesis $n>5$.

Assume inductively that the output at one boundary equals
$(x-5)/2$. The pure-loop affine identity gives the next output
endpoint $(x'-5)/2$, which is integral because the next input block
starts odd. The first-wrong-parity argument forces every intermediate
output branch to be literal: a first parity error introduces a power
of two into the denominator that no later branch can clear.
Both positive-three branches preserve positivity.
Induction therefore constructs one unpaused complete ordinary orbit of
this same $m$, with the asserted boundary relation and count equality.

The input boundary states tend to infinity, hence so do the output
boundary states. A positive integer orbit with unbounded states has
no repeated value: repetition would force a bounded periodic future.
Only finitely many distinct positive integers lie below any fixed
bound, so the entire output orbit tends to infinity.

Apply L4676 first to the input. Its finite positive completion
$\Lambda(n)$ gives an all-clock floor

$$
P_n(t)=(T^t(n)+1)/L_n(t)\ge1/\Lambda(n)>0.
$$

L11824 now gives the full output envelope and H2, with no return-gap
bound. No completion of $m$ was assumed while selecting or constructing
it. Only now does L4676 apply to the proved divergent ordinary output.

At a boundary $t$, the common multiplier and the offset-five relation
give

$$
L_m(t)-L_n(t)/2=-2/P_n(t).
$$

Since $P_n(t)\to\infty$, passage along the unbounded boundary clocks
gives $\Lambda(m)=\Lambda(n)/2$. Finally L11819 with $c=5$
excludes any actual join.

If $n$ were globally least among divergent H2 originals, the obtained
integer $m<n$ would contradict that leastness. Minimumhood in only
one grand orbit would not suffice: this is the nonjoining alternative.

## Roadmap

The conditional construction is complete at author standing. The
[[research/g2_completed_coordinate_selection/_index|whole-L528 sketch]]
still needs complete-language acquisition, or an adequate extension
that pays the unchanged original and proves the same output's full H2,
from every hypothetical least divergent H2 source.

Its first tests fail at exact boundaries: $n=27$ admits the initial
110 pair but then has output 13 with run length 1; the original
$59718906902231428199135911$ already has initial output run 1.
Neither run length has a pure loop. The two long ordinary fixtures
in the evidence also fail at their next boundary. All four fixtures
converge, so these failures do not refute minimum-conditioned coverage.

## How to verify

Read the proof and its dependencies. The
[[theory/g2_divergence/L11825_pure_loop_paid_output/evidence/_index|exact
finite evidence]] checks literal finite loops, their complete remaining
cycles, original prices, and complete-parse failures. No finite test is
treated as a divergent-source completion.
