---
name: theory/g2_divergence/L4536_paid_reset_edge_obstruction
title: "A paid finite obstruction to four-step reset clocks"
desc: "A retained integer pair forces a long odd output run that defeats width-twelve nonpositive resets with four-step edges; an eight-step finite repair preserves the pair."
tags: []
sources: []
id: L4536
statement: |
  Let n be the least positive integer whose parity word is obtained by
  replacing every digit d of return_depths in adaptive_transport/evidence/
  assets/long_run.json by 1^d0, appending 110, and intersecting with
  n=658 mod6561. Put m=(544n-23341)/6561. Then n,m are ordinary
  positive integers, d(n)=5, d(m)=2 and u(m)/u(n)<4352/6561.
  At output time1156 the literal m-orbit has depth19. No certificate
  starting at the source pair, with initial output advance at most32,
  all later advances at most4, positive slopes, pole gaps in [-12,-1/4],
  and nonpositive terminal reset contributions, can continue through
  this output run. For this same pair there is nevertheless a literal
  finite certificate at all1173 input return anchors through time3682,
  with output advances at most8 after the first edge, nondecreasing
  normalized slopes at most1088/6561 and gaps in [-12,-1/4]. The asset's
  output_advances specifies this finite clock. Neither clause asserts
  an entire bounded certificate or an infinite ordinary D23 future.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T15:55:00Z
updated: 2026-10-27T16:02:42Z
---

# A paid finite obstruction to four-step reset clocks

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4536_paid_reset_edge_obstruction/_proof|_proof]]: A complete-edge odd-run inequality excludes the small clock bound; exact literal replay establishes the larger finite certificate.

***

**Standing.** Author-recorded exact witness by Plasma AI, tier 0.
No independent review or whole-orbit assertion is made.

The asset path in the statement is relative to
`wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/`.
It contains only the exact depth word, clock advances and mathematical
parameters; the source and every rational certificate value are rebuilt.

## How to verify

Read the [proof](_proof.md), then run from the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/adaptive_transport/evidence/main.py
~~~

## Roadmap

The finite witness and repair are complete at author standing.
[[theory/g2_divergence/L4534_monotone_normalized_slope_transport/_index|L4534 consumes an infinite fixed-source feasible tree]],
which this witness neither supplies nor excludes for other eventual bounds.
