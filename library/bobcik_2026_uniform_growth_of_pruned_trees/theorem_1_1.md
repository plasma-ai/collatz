---
name: bobcik_2026_uniform_growth_of_pruned_trees/theorem_1_1
title: "Uniform pruned growth"
desc: |
  The minimum and maximum have the same exponential rate.
tags: []
sources: []
created: 2026-12-24T17:23:56Z
updated: 2026-12-24T17:23:56Z
---

# Uniform pruned growth

[[bobcik_2026_uniform_growth_of_pruned_trees/_index|Source digest]]

***

**Read status: claims checked.** Theorem 1.1, p. 2.

For $T(2x)=x$, $T(2x+1)=3x+2$ on the integers, count the
starts $x$ prime to three with $T^k x=a$. As $k$ grows the
$k$th root of this number tends uniformly to $4/3$ for all
signed $a$ prime to three. Earlier visits are allowed. This
is Applegate and Lagarias's Conjecture C. It leaves open
uniform two-sided comparison with $(4/3)^k$ by constant factors.

Sections 2–3 reduce the proof to two estimates for prescribed
numbers of gaps. Section 6 uses the
[[bobcik_2026_uniform_growth_of_pruned_trees/theorem_5_1|entropy of a starting unit]] for the upper
estimate. Sections 7–8 pass from most roots to every root by
a [[bobcik_2026_uniform_growth_of_pruned_trees/uniform_trits|random choice of lists]].
Section 9, p. 19, connects the count to the formal statement.
The [[../wiki/theory/models_computation/tao_power_rate/L14047_uniform_growth_of_inverse_levels/_index|weighted growth theorem]]
at weight one and the [[../wiki/theory/models_computation/tao_power_rate/L15022_pruning_at_exact_depth/_index|finite pruning bound]]
give this rate as well.
