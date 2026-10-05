---
name: research/g2_divergence/cyc/theorem_ba_repaired_pin_l235/doors/attack_theorem_ba_repair
desc: |
  Recorded attack angle on L235's load-bearing repair: refute the
  strong best-approximation step (Theorem BA), or show the weak
  q <= q_n form suffices after all. The gap is real -- the chaining
  applies the inequality at k_b anywhere in [q_n, q_{n+1}) -- and
  the strong form is exactly what closes it. Dormant.
tags: []
sources: []
status: dormant
created: 2026-07-23T22:30:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/cyc/theorem_ba_repaired_pin_l235/doors/attack_theorem_ba_repair

[[research/g2_divergence/cyc/theorem_ba_repaired_pin_l235/doors/_index|..]]

***

**The angle.** The single most attackable joint of L235 is the
best-approximation strength repair: the chaining (_proof.md sec 6,
step 5) applies ||k_b delta|| >= |q_{n(b)} delta - p_{n(b)}| for k_b
ANYWHERE in [q_{n(b)}, q_{n(b)+1}), while the classical weak
inequality covers only k_b <= q_{n(b)}. An attack here has two prongs:
(i) find a hole in the self-contained proof of Theorem BA (_proof.md
sec 3) -- the opposite-signs case analysis on the unimodular
decomposition (a, b) is where any error would live; or (ii) show the
strong form is NOT actually needed, i.e. that some k_b in the open
range (q_n, q_{n+1}) could evade the chain -- it cannot, precisely
because Theorem BA holds, which is what makes the repair load-bearing
rather than cosmetic.

**Status: dormant.** The proof of Theorem BA on the claim page is the
classical argument (Khinchin, Continued Fractions,
[[../library/khinchin_continued_fractions/theorem_17|Thm 17]]) re-derived
in full; `evidence/main.py` runs an exact battery of the inequality on
sqrt(2) (decided by integer squaring, no enclosures) and an
enclosure-certified battery on delta itself. Nothing is wrong; the
angle is recorded because any future audit of L235 should start here.
Range caution from the card: Theorem BA is stated for 1 <= q < q_{n+1},
while the printed Theorem 17 (page 26) asserts best approximation of
the second kind -- strict inequality for 0 < d <= q_n, with the trivial
exception alpha = a_0 + 1/2 -- and the extension to q < q_{n+1} is not
in its statement; the page's own proof carries the claim, so no
standing change is implied.
