---
name: theory/models_computation/annular_gluing/L5735_greedy_reverse_dominance/_refutation
title: "Greedy dominance in a strict reverse-ballot tree \u2014 refutation"
desc: "A smallest-cost and smallest-height inverse selector loses a literal strict-ballot continuation at anchor 137."
tags: []
sources: []
created: 2026-10-27T16:00:00Z
updated: 2026-10-27T16:00:00Z
---

# Greedy dominance in a strict reverse-ballot tree — refutation

Take \(z=137\). The greedy path and an alternative share the reverse
prefix \([1,2,2,1,1,1,3,1]\), reaching
\(x=83,B=12,j=8,c=32\).

The greedy path is
\[
[1,2,2,1,1,1,3,1,1,2,2,4,2,3,2,2],
\]
reaching \(x=3265,B=30,j=16,c=4\).
Every choice minimizes cumulative valuation and height among literal
children at least 33 that are not divisible by 3.
The only possible next letter is 2, reaching 4353, a multiple of 3.
It has no literal predecessor, so this route cannot reach depth eighteen.

The alternative path is
\[
[1,2,2,1,1,1,3,1,3,3,2,1,2,2,3,1,2],
\]
reaching \(x=2201,B=31,j=17,c=13\).
A further letter 3 reaches \(x=5869,B=34,j=18,c=2\),
a valid odd integer not divisible by 3.
Every prefix is strictly ballot and remains at least 33.
The checker validates every division and every greedy choice,
including the terminal obstruction.

Thus the greedy selector loses an existing continuation.
The claim concerns the raw reverse forest; a source-aware relation
with additional invariants requires its own statement and test.
