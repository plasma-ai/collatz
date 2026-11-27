---
name: theory/g0_cycles/shifted_gcd/L11920_conditional_zero_path_escape
title: "L11920: A conditional same-radius escape criterion"
desc: "Exact step and packing constants turn a stated radius-linear escape bound into exclusion in the explicitly qualified period and minimum-height range."
tags: []
sources: []
id: L11920
statement: "There is no primitive ordinary actual-K A/B cycle with every phase divisible by five, least period m with log2(m)>3125 and minimum height hmin<353+15 log2(m), if every original-K radius-j zero-source path with pairwise distinct sources has at most 6000(j+1)+600000 consecutive zero phases for every j>=0. The hypotheses include the escape estimate and the stated period/minimum-height range; neither the escape estimate nor those range bounds is proved by this claim."
status: proved
tier: 0
depends_on: ["L11906"]
created: 2026-10-29T15:40:00Z
updated: 2026-10-29T16:10:22Z
---

# L11920: A conditional same-radius escape criterion

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L11920_conditional_zero_path_escape/_proof|_proof]]: Exact step and packing constants turn a stated radius-linear escape bound into exclusion in the explicitly qualified period and minimum-height range.

***

Use the exact a,b,C,K and full contexts of
[[theory/g0_cycles/shifted_gcd/L11906_adjacent_source_coordinates/_index|L11906]],
with original physical coordinate Z=5z and offset K=5C.

Suppose a hypothetical ordinary cycle has least period m and heights
h_min=log2(min Z_i), h_max=log2(max Z_i), with

    x=log2(m)>3125,   h_min<353+15*x.              (1)

Suppose also that for every j>=0 every radius-j original-K zero-source
path with pairwise distinct sources, following one ordinary source and all
prescribed future inputs, has at most

    6000*(j+1)+600000                             (2)

consecutive zero phases. Then no such cycle exists.

Neither (1) nor (2) is supplied here. In reduced coordinates, original-K
zero qualification means 5*z_i<M_i, not merely z_i<M_i. A bound on all
reduced-C zero paths is a stronger sufficient assumption. This conditional
consumer keeps the ordinary q=1 closing case.


## Roadmap and standing

The [complete proof](_proof.md) is author-recorded, tier 0. The statement is
closed at that standing; it does not exclude the ordinary common-coast cycle
class. The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/source_lifetime|source-lifetime argument]] states the
remaining source-conditioned selection problem.

From the repository root, run:

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/evidence/main.py
```

The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/same_radius_switching/evidence/_index|evidence page]] states its exact finite
coverage, inputs and limitations. Passing it grants no independent tier.
