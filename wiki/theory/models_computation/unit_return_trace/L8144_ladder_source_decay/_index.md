---
name: theory/models_computation/unit_return_trace/L8144_ladder_source_decay
title: "Finite-source decay on the height and depth ladder"
desc: "Set s=log_2(3), rho=(6/3^s)(3076/3075)^(-s), B_j=256*2^j-1 and k_j=128+512j. For every positive odd integer y>=1025 not divisible by three, H_(k_j,B_j)(y)/rho^(k_j) tends to zero, where H sums the actual density weights of complete length-k_j paths from positive odd sources at most B_j ending at y."
id: "L8144"
statement: "Set s=log_2(3), rho=(6/3^s)(3076/3075)^(-s), B_j=256*2^j-1 and k_j=128+512j. For every positive odd integer y>=1025 not divisible by three, H_(k_j,B_j)(y)/rho^(k_j) tends to zero, where H sums the actual density weights of complete length-k_j paths from positive odd sources at most B_j ending at y."
status: "open"
depends_on: ["L8137"]
created: "2026-10-28T00:06:08Z"
updated: 2026-10-28T00:12:00Z
---

# Finite-source decay on the height and depth ladder

[[theory/models_computation/unit_return_trace/_index|..]]

***

Set s=log_2(3), rho=(6/3^s)(3076/3075)^(-s), B_j=256*2^j-1 and k_j=128+512j. For every positive odd integer y>=1025 not divisible by three, H_(k_j,B_j)(y)/rho^(k_j) tends to zero, where H sums the actual density weights of complete length-k_j paths from positive odd sources at most B_j ending at y.

[[theory/models_computation/unit_return_trace/L8137_source_height_remainder/_index|L8137 proves the complementary source tail contracts geometrically]]. Therefore this assertion implies [[theory/models_computation/unit_return_trace/L8138_integer_light_subsequence/_index|the light-subsequence criterion]] and hence L526. Neither a converse nor a strictly weaker keystone relation is established.

At j=0,2,4,6 the finite-source coefficient is exactly zero for targets
19,25,31,1025,1027,3077. The largest actual odd path heights are respectively
4373,83501,425645,9038141. These finite rows do not imply the limit.
The source cutoff is not a bound on the intermediate path height.
[[research/models_computation/unit_return_trace/height_depth/source_height|The exact composition law retains a positive upper-return term]]. [[theory/models_computation/unit_return_trace/L8140_repeated_word_height/_index|Literal repeated words impose a strong source-height cost outside the true fixed-point exception]], but no such estimate has been proved for changing-word returns. [[theory/models_computation/unit_return_trace/L8143_heavy_proper_descents/_index|A uniform weight penalty on proper excursions is false]].

## Evidence and standing

Open; no tier is asserted.

[[research/models_computation/unit_return_trace/height_depth/evidence/_index|The executable evidence states the finite scope, exact witnesses, and replay command]].

## Roadmap

The stated assertion remains open. [[research/models_computation/unit_return_trace/height_depth/_index|The height and depth sketch records what remains needed for cycle exclusion]].
