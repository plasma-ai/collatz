---
name: research/g2_divergence/b1/kl_ladder_rung3_l148/doors/deeper_residue
desc: |
  DORMANT (graduated to L149). Push the class modulus one 3-adic
  level deeper: track roots mod 81 with min-over-lifts at mod 243.
  J = 1 suffices (the window is saturated at k = 3; the lift budget
  lives in residue depth, not window depth). Built and certified as
  the k = 4 rung, theta_4 = 41/64. The k >= 5 tail is fenced:
  increments decay x0.366 per rung while class counts triple and
  constants collapse -- net certified value plausibly negative by
  k = 6-7.
tags: []
sources: []
status: dormant
created: 2026-07-23T21:00:00Z
updated: 2026-10-07T21:02:08Z
---

# research/g2_divergence/b1/kl_ladder_rung3_l148/doors/deeper_residue

[[research/g2_divergence/b1/kl_ladder_rung3_l148/doors/_index|..]]

***

**Status: dormant (graduated).**

**The move.** The single lossy step of the k = 3 system is
min-over-lifts at Lemma D3(iv): the child's mod-27 class needs
z mod 81. Tracking roots mod 81 (54 fertile classes) makes the
child's mod-27 residue exact and pushes the min one level up, to
the three mod-243 lifts. The J-saturation observation of this
rung's headroom decomposition says the window direction is nearly
exhausted at k = 3 (deeper blocks gain ~4e-4), so the lift budget
lives entirely in residue depth: k = 4 at J = 1 is the right next
system. That system is built and certified as the ladder's fourth
rung, L149 (theta_4 = 41/64 = 0.640625): this door's content
graduated there and iterating it further is L149's business, not
this claim's.

**The k >= 5 fence (why this door stays dormant rather than open).** Certified
rung increments decay geometrically (x0.366 per rung: 0.16016 at k = 3, 0.05859
at k = 4, projecting ~0.021 at k = 5), the class count triples per level
(54 -> 162 fertile classes at k = 5, with min-over-lifts tables at mod 729), and
the certified constant collapses (~3.1e-5 at k = 3, ~1.1e-12 at k = 4). Summing
the geometric tail caps the certified route near 0.67 -- short of the
untruncated gamma_k ladder, whose printed entries in
[[../library/krasikov_lagarias_2003_bounds_difference_inequalities/table_2|Krasikov-Lagarias Table 2]]
already reach 0.6891080 at k = 4 and rise to 0.8417560 at k = 11 (numerical
entries, not certificates) -- and the constant degradation makes a rung's net
certified value plausibly negative around k = 6-7: past there a rung's floor is
weaker in every finite range that matters than its predecessor's. Reopen only
with a format that stops paying the truncation tax per level (see
[[research/g2_divergence/b1/kl_ladder_rung3_l148/doors/untruncated_advance/_index|untruncated_advance]]
-- the two doors compound: an untruncated format at k = 4, with float supremum
~0.689109 (L149), would already clear the certified route's projected cap near
0.67).
