---
name: theory/models_computation/tao_power_rate/L1180_shadow_return_counterexample
title: "L1180: deep shadow returns with small ordinary cores"
desc: "An explicit small-core family has deep maximal returns inside a preceding shadow and long local segments with bounded white cost."
tags: []
sources: []
id: "L1180"
statement: "For epsilon=2^(-7) and every even n>=64, put ell=n/2-3, q=3^(n-4), Q=floor(q/2^ell), choose the least 1<=m<=4 with v=Q-m odd and prime to three, and put u=q-2^ell v. Then 2^ell<=u<5*2^ell<2^(n/2), and the actual paired field at frequency 4u modulo 3^n has an old top at column 1, height 3 and a maximal black apex at column 3, height 3+ell, inside the old shadow. Its vertical triangle depth lies in (ell-7,ell-6). The pair word 3;3,5,3,5,... has exactly one subsequent white mark below that top, ell/8+O(1) marked points, stays in the shadow and has a central-height positive completion. Under iid geometric letters, a macroscopic segment below this top has at most one white mark with probability at least 1/512-C exp(-cn), for constants C,c>0. For even n>=128 this state can also follow a previously spent height 2n in conductor 2n at probability of order n^(-1/2). Thus a uniform positive local white fraction and a uniform exponential probability price for this local shadow excursion are false; no whole-chain mixing statement is refuted."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-25T02:00:00Z"
updated: 2026-10-25T02:14:24Z
---

# L1180: deep shadow returns with small ordinary cores

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L1180_shadow_return_counterexample/_proof|_proof]]: Exact quotient division produces deep compatible apices, and a drift supermartingale gives a positive local probability.

[[theory/models_computation/tao_power_rate/L1180_shadow_return_counterexample/evidence/_index|evidence/]]: Integer modular checks of 228 small-core shadow returns and their central completions.

***

## Statement and conventions

The exact family and conclusions are stated in the frontmatter. Use the
[[theory/models_computation/tao_power_rate/notation|paired marked-point convention]]:
the color at (j,l) is determined by the distance to an integer of
xi 2^(1-l)/3^(n-2j+2), and only a pair sum equal to three is marked.
Relative to an old ordinary core u, its shadow consists of later conductors
K with 3^K>=2u. The vertical depth of a triangle with odd core v is
log_2(3^K/|v|)-7, distinct from the valuation of an interior point.

The [proof](_proof.md) gives the construction, a deterministic central-fiber
word, a positive-probability iid event and the long-prefix embedding.
This is a counterexample to a local renewal step, not to exponential mixing.
The [[research/models_computation/tao_power_rate/quotient_core_bounds|actual quotient-core continuation]]
retains a different family whose uniform decay remains open.

## Standing and verification

**Proved, author-recorded (tier 0).** The infinite family and probability
bounds follow from the displayed algebra and elementary exponential moments.
No independent review or Lean verification is retained. The
[[theory/models_computation/tao_power_rate/L1180_shadow_return_counterexample/evidence/_index|finite modular checks]]
are implementation checks, not an asymptotic premise.

Negation preserves the colors. All states use one primitive ordinary integer
frequency and finite positive composition words. No individual integer orbit
is constrained. Base-five negative-drift conclusions are not imported.

## Roadmap

The local counterexample is complete. A replacement must retain the growing
core and remaining conductor across the whole chain, or bound actual complex
phases. No global budget or density conclusion is established here.
