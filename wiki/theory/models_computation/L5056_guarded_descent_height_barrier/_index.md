---
name: theory/models_computation/L5056_guarded_descent_height_barrier
desc: A weighted inverse-division budget bounds the minimum height of every guarded descent path without a word-length cutoff.
tags: []
sources: []
id: L5056
statement: |
  Let S and its integer-guarded inverse branches be as in L5053.
  For odd n>0 put h=v_2(n+1), k=v_3(n), and
  Y=(3/2)^h(n+1)-1. Every finite undirected S-path from n
  to an m with 0<=m<n, with maximum vertex M, satisfies
  M>=min(Y,kn/6). In particular, if
  k>=ceil(6(3^h-1)/(2^h-1)), then M>=Y.
  For each h>=1 there are positive case-A indices n with this
  valuation condition and Y=2 mod 4 whose minimum descent
  height is exactly Y. Hence their minimum height divided by n
  is unbounded. If n=-1 mod 2^H and n=0 mod 3^H, then
  M>=Hn/6; for H>=5 also M>=4n.
status: proved
tier: 0
depends_on: [L5053, L5054]
created: 2026-10-26T09:13:12Z
updated: 2026-10-26T09:13:12Z
---

# theory/models_computation/L5056_guarded_descent_height_barrier

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5056_guarded_descent_height_barrier/_proof|_proof]]: The budget (c+2/3)/a limits inverse divisions inside a height window and yields sharp peaks on explicit CRT families.

***

The [proof](_proof.md) uses a positive affine budget that loses an explicit
weight at every inverse division by 3. Its estimate allows arbitrarily
many inverse letters, including arbitrary insertions of $P$.

**Dependency roles.**
[[theory/models_computation/L5053_guarded_descent_valuation_barrier/_index|L5053]]
supplies nonnegative affine constants up to the valuation threshold and
the path normal form.
[[theory/models_computation/L5054_odd_run_reflection/_index|L5054]] supplies
the certificate attaining the peak in case A.

**Area frame.** The [[theory/models_computation/_index|models and computation
chapter]] studies exact arithmetic barriers. This theorem is a lower
height bound, not an upper bound guaranteeing capture by a smaller orbit.
The [[research/basin_section_rigidity/stateful_descent/capture|capture
analysis]] retains that distinction and a false proposed linear threshold.

## Standing and evidence

Author-recorded proof, tier 0. The
[[research/basin_section_rigidity/stateful_descent/evidence/_index|finite
evidence]] exhausts exact connected sublevel components, checks closure
under all edges, and replays the attaining paths and counterexamples.
Cap exhaustion is failure, never a negative-search certificate.

## Roadmap

The stated lower bounds have no remaining author proof gap. The optimal
valuation threshold and a universal upper capture bound remain open.
