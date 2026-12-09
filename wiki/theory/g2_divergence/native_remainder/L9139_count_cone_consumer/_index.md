---
name: theory/g2_divergence/native_remainder/L9139_count_cone_consumer
title: L9139 A future count cone forces divergent bounded-depth returns
desc: A two-sided cone for the literal seven-step odd-count deficit controls growth and the complete future discounted depth.
tags: []
sources: []
id: L9139
statement: |
  Let Z(t)=S^t(Z(0)) be the shifted shortcut orbit of one positive
  ordinary original, so Z(0)>=2, and let O(t) count its ones before t.
  Put K_i=5i-O(7i) and kappa=5-7log_3(2). Suppose b,c>=0,
  0<=gamma<kappa and a cofinal set I of nonnegative integers satisfy
  -b<=K_{i+k}-K_i<=gamma*k+c for every i in I and every k>=0.
  Then Z(t) tends to infinity, and at each i in I the complete envelope
  D(7i)=sup_{r>=0}(3v2(Z(7i+r))-2r) is at most
  D_*=ceil(36+(21/2)(gamma+b+c)). Consequently the orbit has cofinal
  pd times, defined by D(t)=3v2(Z(t)), of depth at most floor((D_*+3)/3).
status: proved
tier: 0
depends_on: [L9134]
created: 2026-10-28T06:43:00Z
updated: 2026-12-09T08:08:24Z
---

# L9139 A future count cone forces divergent bounded-depth returns

[[theory/g2_divergence/native_remainder/_index|..]]

[[theory/g2_divergence/native_remainder/L9139_count_cone_consumer/_proof|_proof]]: Products give growth, and a long one-run would force a drop incompatible with the two sides of the future cone.

***

This is a conditional theorem about one literal positive orbit. The
[[theory/g2_divergence/native_remainder/L9139_count_cone_consumer/_proof|proof]]
allows unbounded count drift and controls every native time, not merely
selected returns. The open
[[theory/g2_divergence/native_remainder/L9136_original_height_zero_budget/_index|original-height zero budget]]
would supply such a cone for the binary temporal remainder, with slope
$1/3$, but no supplier is proved.

**Standing.** Author-recorded, tier 0, without independent review or formal
verification. The theorem is a consumer, not a solution of L528 or of its
arbitrary-H2 extraction problem. Positive forcing is essential to growth:
the $3x-1$ shifted cycle passes the count cone and remains periodic.

## Roadmap

The stated conditional two-sided count-cone consumer is closed at author standing (tier 0; no independent review or Lean formalization). Proving [[theory/g2_divergence/native_remainder/L9136_original_height_zero_budget/_index|the open original-height zero budget L9136]] and resolving arbitrary-H2 extraction remain open.
