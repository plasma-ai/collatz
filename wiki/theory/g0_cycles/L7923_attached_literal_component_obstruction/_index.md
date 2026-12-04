---
name: theory/g0_cycles/L7923_attached_literal_component_obstruction
desc: "Literal block repairs attached to an exchanged source stay in its functional component and cannot produce a half-period cycle."
tags: []
sources: []
id: L7923
statement: |
  Let a directed graph have phases modulo t, t>=2, every edge advancing
  its phase by one and every vertex having outdegree at most one. Suppose
  a weak component K contains a simple directed cycle of length 2t.
  Start with a tuple of one vertex per phase, all in K. Replace proper
  blocks by vertices on paths of literal graph edges attached to retained
  vertices, requiring each inserted vertex to be connected by such a path
  to a retained vertex. No finite sequence of these replacements can
  yield a closed directed walk of length t. Moreover, replacing just one
  coordinate by a vertex outside K makes both incident edges fail whenever
  its two neighbors remain in K. This applies to the phase graph on
  positive integers (i,R), with edge to
  (i+1,(3R+d*low(R))/2^alpha_i) when the endpoint is a positive integer,
  where low(R)=2^nu_2(R), for a primitive ordinary positive 3x+d source
  of odd-value period 2t and total 2a, positive odd d, normalized as in
  L2100. Its exchanged P,Q rows form the
  simple 2t-cycle, and their coordinatewise maximum lies in K. The
  conclusion permits all new predecessor vertices and arbitrary bounds;
  it does not constrain replacements detached from every old vertex.
status: proved
tier: 0
depends_on: [L2100]
created: 2026-10-28T04:40:00Z
updated: 2026-10-28T04:45:39Z
---

# theory/g0_cycles/L7923_attached_literal_component_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7923_attached_literal_component_obstruction/_proof|_proof]]: A component containing a directed cycle is its basin; attachment preserves that component even when new predecessor vertices are admitted.

***

The [proof](_proof.md) excludes an attached repair mechanism. It does
not exclude a shorter cycle in another component or establish nonexistence
of the source. Unlike a restriction to source support, the conclusion
includes arbitrary new literal predecessor trees.

**Dependency roles.** [[theory/g0_cycles/L2100_coupled_height_decomposition/_index|L2100 supplies the exchanged normalized source coordinates]].
The deterministic graph argument is elementary and independent of the
multiplier or forcing. For comparison,
[[theory/g0_cycles/L7910_normalized_source_flow_obstruction/_index|L7910 excludes integral normalized flow supported only on the source cycle]].

**Standing.** Complete author-recorded argument, tier 0. This is a
restricted obstruction to one repair mechanism, not the rectification
supplier or a solution of L526. No independent review is asserted.

**How to verify.** Read the proof. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/branch_rectification/evidence/_index|branch evidence]]
checks ordinary changed-forcing examples and complete failures of a
specific detached-and-greedy repair. Those computations calibrate the
mechanism; the general graph proof does not depend on them.

## Roadmap

The restricted obstruction is proved. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/branch_rectification/component_repairs|ordinary-orbit construction]]
allows detached coordinates and preserves their new orbit. It passes
three inhabited changed-forcing controls, while its unit-source
reachability implication remains open.
