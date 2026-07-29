---
name: spine_potential/L528_g2_prime_top_density_kill/routes/occupancy_capacity_squeeze/evidence
desc: |
  Machine evidence for the local-null obstruction on the return-affine
  sub-lead: an exact check that the single Syracuse return word (1,1,3)
  at conductor 5 supplies a positive-density injective family of
  first-return targets in every dyadic block, so no local j^-2 shave
  exists.
tags: []
sources: []
created: 2026-07-29T17:20:00Z
updated: 2026-07-29T17:20:00Z
---

# spine_potential/L528_g2_prime_top_density_kill/routes/occupancy_capacity_squeeze/evidence

[[spine_potential/L528_g2_prime_top_density_kill/routes/occupancy_capacity_squeeze/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/routes/occupancy_capacity_squeeze/evidence/main.py|main.py]]:
stdlib only, exact integer arithmetic, no floating point; asserts every
displayed identity per sampled member and exits nonzero on any failure.

***

**The family (the local-null obstruction, exact).** For starts e with

    e ≡ 55 (mod 64),   ceil((32·2^j − 19)/27) ≤ e < 2^{j+1},

the first three Syracuse exponents are exactly (1, 1, 3): the successive
odd values are y1 = (3e+1)/2, y2 = (9e+5)/4 > 2^{j+1} (the orbit leaves
the block), and y3 = (27e+19)/32 ∈ B_j = [2^j, 2^{j+1}) (the first
return). The return identity is 2^5 y3 = 3^3 e + 19: S-unit conductor
|2^5 − 3^3| = 5 (nontrivial), carry +19 (the +1-map's positive carry),
and the return map is injective. One eligible start per 64 integers over
an interval of length (22/27)·2^j + O(1) gives

    N_j = (11/432) · 2^{j−1} + O(1)

distinct first-return targets — a positive fraction of the odd capacity
2^{j−1} from ONE fixed word at ONE fixed nontrivial conductor.

**What the script checks.** For every j in 8..80: the exact count of the
eligible class in the block, the count-formula error 432·N_j − 11·2^{j−1}
(bounded — maximum |error| 368 over the committed range, against modulus
432), and, on three representative members per block, the exponent word
(1,1,3), the leave/return block memberships, and the return identity
32·y3 = 27·e + 19, all as exact integer assertions.

**What it obstructs, and what it does not.** It kills the local reading
of the return-affine repulsion sub-lead: local first-return compatibility
alone — even discarding every conductor-1 edge — cannot force any j^{−2}
capacity shave, since this single family already fills at capacity order.
It does not touch the route's whole-tail bar: a surviving repulsion
statement must consume correlations along one orbit, the H2/CT tail
constraints, or growing-conductor family structure absent from a fixed
return word.
