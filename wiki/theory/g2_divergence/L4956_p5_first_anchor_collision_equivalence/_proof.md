---
name: theory/g2_divergence/L4956_p5_first_anchor_collision_equivalence/_proof
title: "Proof: a first-anchor collision criterion equivalent to P5 exclusion"
desc: |
  L4956: complete author-recorded argument with its scope and controls.
tags: []
sources: []
created: 2026-10-27T09:40:00Z
updated: 2026-10-27T09:40:00Z
---

# Proof: a first-anchor collision criterion equivalent to P5 exclusion

***

Use the conventions of [[theory/g2_divergence/L4956_p5_first_anchor_collision_equivalence/_index|the statement]].

If every P5 prefix is finite, then for each fixed source only finitely
many bands have a nonempty P_b^{z_0}. Each F_b is finite, so the entire
labelled pair family for that source is finite. Its C2 is eventually
constant, hence o(B^2).

Conversely, the positive P5 block ratios lie strictly between one and two.
An infinite prefix visits every sufficiently large band. Its first anchor
in that band has an infinite P5 future and therefore belongs to F_b.
Thus S_B=R_B^{z_0}(0)>=B-O(1). The exact inequality
C2^{z_0}(B)>=S_B(S_B-1) contradicts o(B^2). The cardinal assertion
follows immediately from the singleton definition.

The source and the first-in-band test are part of the predicate. Its past
point need not satisfy L4250's full K_b window; this is a different
consumer. Selecting first visits on an arbitrary H2 orbit can miss its
shallow-pd visits, so this equivalence does not transfer to L528. A signed
positive cycle contributes only one first anchor in its band; it is not
excluded by the combinatorial argument. ∎
