---
name: research/g2_divergence/c2/quantified_anchor_barrier_l57/doors/rescaling_rescue
desc: |
  Walled door: rescale (dilate) a pullback model to cheat the
  anchor threshold below the floor. Refuted by dilation rigidity
  (_proof.md Lemma 8) for every threshold A < 2: the cap axiom at
  sub-2 scales is violated by the odd preimage of the minimal
  class-1 element. Status: walled.
tags: []
sources: []
status: walled
created: 2026-07-23T20:35:00Z
updated: 2026-10-07T21:03:27Z
---

# research/g2_divergence/c2/quantified_anchor_barrier_l57/doors/rescaling_rescue

[[research/g2_divergence/c2/quantified_anchor_barrier_l57/doors/_index|..]]

***

The attack: the floor (Lemma 3) pins the smallest class-1 element
of a pullback at size >= 3^k - 1 (attained by the Theorem 2
witness), but the axioms are counting statements --
so dilate the data, u_a(x) = f_a(lambda x), and the anchor appears
at threshold m_1/lambda, seemingly as small as desired (the posed
form: rescaled to size exactly 1, matching the true tree's
(vii''_{k,1})).

This cannot work, because the cap axiom pins the absolute scale:
at any threshold A < 2, an anchoring dilation forces lambda >
m_1/2, and then at x = max(1, m_1/lambda) < 2 the model must count
at least two elements (the minimal class-1 element w and its odd
preimage (2w - 1)/3, which exists because w == -1 mod 3^k forces
w == 2 mod 3, the eps = +1 availability residue) against a cap of
x < 2. This is _proof.md Lemma 8; it is witness-independent (no growth
information about the tree is consumed), so no choice of pullback
escapes it. The attack's own "certified sublinear" premise also
misread the L15 exponent table (lower bounds) as upper bounds, but
the refutation does not need that repair.

What the wall does NOT cover -- dilations into the band A in [2, 3^k - 1) with
lambda <= m_1/2 -- is exactly Front 2 of the open
[[research/g2_divergence/c2/quantified_anchor_barrier_l57/doors/below_floor_boundary/_index|below_floor_boundary
door]] (the surviving open boundary this attack points at).
