---
name: theory/g0_cycles/L2917_local_maximum_carry_graph
desc: "A clocked integral carry graph covers every positive cycle; a reset inside each decisive context resolves its normalized aliases."
tags: []
sources: []
id: L2917
statement: |
  Put b=2^H, H>=0, I=[3b,6b), and V=I intersect 3Z. For U in V
  write U=2^a v with v odd, q=v2(v-1), s=v2((v-1)/2^q+1),
  t=((v-1)/2^q+1)/2^s. Reset U to
  Y=(U-2^a+2^(a+q))/2^epsilon, where epsilon is 1 precisely
  when the numerator is at least 6b, otherwise 0. Apply exactly
  s rows F(u)=3u/2 for u<4b, F(u)=3u/4 otherwise, requiring
  integrality. This defines an edge precisely when 3^s t<6b.
  Its endpoint is the unique dyadic multiple of 3^s t in I.
  Under x=2v/3-1, the graph represents the map between consecutive
  odd states x=1 modulo four in ordinary 3x+1 dynamics. Every
  positive cycle appears for sufficiently large H;
  every graph cycle reconstructs a positive cycle. For a primitive
  source with K odd states and n descent states, the N=K+n expanded
  positions have multiplicity at most M_H=(H+2)^2+H+1 at any
  integer value. If p_H(L) counts complete length-L contexts,
  retaining each reset's (a,q,epsilon), then p_H(L)<N and
  3^floor(L/2)>3b are incompatible. Such long contexts necessarily
  contain a reset, which forces distinct terminal values for two
  occurrences at different phases, despite possible short aliases.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-27T03:36:28Z
---

# theory/g0_cycles/L2917_local_maximum_carry_graph

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2917_local_maximum_carry_graph/_proof|_proof]]: Exact physical conjugacy, clocked normalization, alias witnesses, and reset-anchored complete-context spacing.

[[theory/g0_cycles/L2917_local_maximum_carry_graph/evidence/_index|evidence/]]: Every source through height twelve, exact physical clocks and reset fibers, the ordinary alias path, and signed or changed-multiplier controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives
the complete ordinary correspondence and resolves collisions in long
contexts without assuming that expanded vertices are distinct. The
[evidence](evidence/_index.md) checks every source at H=0,...,12,
an actual alias path and the ordinary comparison-map controls.

A descent state is an odd x=1 modulo four, immediately before a
division with exponent at least two. Consecutive descent states are
permitted, and the fixed state one is included. Their coordinate is v=3(x+1)/2. Thus this representation
covers arbitrary old suffixes, beyond the restricted
[[theory/g0_cycles/L2915_integral_rotation_carry_expansion/_index|W
return expansion]]. It introduces scale labels and possible aliases.
Its exact clocks make every context long enough for the spacing
contradiction contain a reset; primitive closure then removes the
alias loss from that consumer.

Uniform absence of graph cycles other than the vertex representing
one is equivalent to L526. This is a representation and conditional
spacing consumer, not an exclusion. No strictly weaker keystone
classification is claimed.

## Roadmap

A sufficient complete-context estimate and a useful bound on the
normalization height are missing. The polynomial maximum bound for
increasing old suffixes cannot be applied to this unrestricted graph.
The [[theory/g0_cycles/L2923_bounded_clock_rational_height/_index|closed
bounded-clock rational family]] also prevents deriving a polynomial
height bound from small total reset and positive clock quotients alone.
The [[research/g0_cycles/dyadic_hole_lifting/reset_height/_index|ordinary
run-divisibility repair]] excludes its two-run words but leaves full
switching and the complete-language comparison open.
The [[theory/g0_cycles/L2924_bounded_run_rational_height/_index|bounded-run
rational obstruction]] retains all real quotient guards, while
[[research/g0_cycles/dyadic_hole_lifting/reset_height/bounded_runs/_index|the
grouped-block divisor and its guarded switching test]] isolate the
remaining order-sensitive integer gap.

The source-dependent
[[theory/g0_cycles/L2433_reset_avoiding_cut/_index|reset-avoiding cut]]
removes every reset wrap when the cycle defect is below log2 and
preserves all incident integral equations. Its height comparison
retains the clock range R as a factor 2^R. It supplies neither the
missing complete-context estimate nor a uniform bound on that range.
