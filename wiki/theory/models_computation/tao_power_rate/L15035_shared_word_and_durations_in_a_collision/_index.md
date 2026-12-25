---
name: theory/models_computation/tao_power_rate/L15035_shared_word_and_durations_in_a_collision
desc: |
  Two colliding gap words have a common initial word with
  tilted gaps. Both durations can be retained.
tags: []
sources: []
id: L15035
statement: |
  Use the gaps and Y_n in L15034. Write C_n for agreement
  of two independent offsets modulo 3^n, s,t for durations,
  Q(g)=3 P(g)^2. Then 3^n P(C_n)=Dn+c+O_A(n^(-A)) for
  every A>0 and 3^n P(C_n,s=t)=D sqrt(n/(2 pi))+b+O(n^-1/2)
  with D equal to C of L13779(a). Given C_n, the joint law of
  the longest common prefix and (s,t) has total variation
  error O(n^-1/2) from the following law. Choose j uniformly
  in 1,...,n.
  Use n-j independent Q gaps for the common prefix. To its
  sum add two independent sums of j fair gaps for s and t.
  Conditioning both laws further on s=t gives error
  O(log(2n)/sqrt(n)). [map: fair Syracuse offset]
status: proved
tier: 0
depends_on: [L13779, L14506, L15034]
created: 2026-12-24T19:06:43Z
updated: 2026-12-24T19:06:43Z
---

# theory/models_computation/tao_power_rate/L15035_shared_word_and_durations_in_a_collision

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15035_shared_word_and_durations_in_a_collision/_proof|_proof]]: Convolve a signed error with two fair sums. Removing a
common gap contributes its tilted probability.

***

**The common word has a different gap law from either
of the two remaining words.**

## Statement

Use $P(g)=2^{-g}$ and $Q(g)=3\cdot4^{-g}$ for $g\ge1$.
Take two independent $P$ words of length $n$. Given a
collision $C_n$ as in the statement, the fraction remaining
after the longest common prefix tends to the uniform law on
$[0,1]$. Under further conditioning on equal durations the
limiting distribution function is $\sqrt x$ there.

## Standing

[[../library/freund_2026_ordinary_collatz_trajectories/clock|Freund, CLOCK]] gives both
expansions and the limiting fractions. The joint estimate
keeps every symbol of the prefix. L13779 gives positivity
of $D$ and the slope for unrestricted collisions. L15034
controls distinct first gaps. L14506 permits retention of
duration in the trit estimate.

## How to verify

Use `ph_collision_clocks` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`.
The sampling rule describes the reported prefix and totals.
It does not sample two full words subject to the congruence.
