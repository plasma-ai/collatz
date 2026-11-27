---
name: theory/g2_divergence/L4535_paid_shadow_clock_obstruction
title: "A paid source with an all-real-slope clock obstruction"
desc: "One explicit paid source cylinder defeats every constant real normalized slope of initial width twelve; a full-return-grid obstruction has an ordinary finite witness."
tags: []
sources: []
id: L4535
statement: |
  Put n0=1357366768236868451743 and m=(544n-23341)/6561.
  For every n=n0+6561*2^58*j, j>=0, n and m are ordinary positive
  integers with depths five and two and u(m)/u(n)<4352/6561<1.
  Their input prefix has depths (5,2 repeated eleven times,3,2 repeated
  five times), each followed by one zero. If the entire input after
  its initial depth-five block continues in the unit-gap D23 language,
  no exact affine certificate with positive initial real slope and
  initial pole gap at least -12 can have a negative pole gap at any
  anchor whose output time is at least 61. Here exact means
  a(t,s)=r P_y(s)/P_x(t) for one real r>0 and b(t,s)=y_s-a(t,s)x_t.
  There is no later slope-height or clock-increment bound in this
  obstruction. Independently of any infinite input hypothesis, the
  positive pair n=8232263077227891087882224391324623256271741270770132285963679,
  m=682571424174969174181973794982562879349463077472786459924435 has
  the same strict payment and cannot keep a negative gap at time zero
  and all its first 61 input-return anchors, for any such initial slope
  and any strictly increasing integer output clock. Those input anchors
  end at time 187. Neither statement asserts an infinite positive D23
  realizer or excludes inexact resets or other integer sources.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T15:55:00Z
updated: 2026-10-27T16:02:42Z
---

# A paid source with an all-real-slope clock obstruction

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4535_paid_shadow_clock_obstruction/_proof|_proof]]: A negative input shadow and a lower output-shadow bound exclude every constant real normalized slope, with an explicit ordinary finite version.

***

**Standing.** Author-recorded proof and exact finite witnesses by Plasma AI,
tier 0. No independent review or L528 refutation is asserted.

The first clause is conditional on an entire D23 input. The second
is an unconditional finite obstruction with every return anchored.
It does not exclude arbitrary sparse input clocks on that finite
representative. Ordinary source payment holds before either test.

## How to verify

Read the [proof](_proof.md), then run from the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/adaptive_transport/evidence/main.py
~~~

## Roadmap

The obstruction is complete at author standing.
[[theory/g2_divergence/L4534_monotone_normalized_slope_transport/_index|L4534 permits nondecreasing normalized-slope resets outside its hypotheses]].
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/adaptive_transport/_index|adaptive source sketch]]
records a literal reset at the crossing and the unresolved whole future.
